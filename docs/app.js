(() => {
  const STORAGE_KEY = "iml302_exam_bank_v1";

  const state = {
    data: null,
    mode: "chapter", // "chapter" | "all" | "mixer"
    activeChapter: 1,
    activeTab: "secA", // "secA" | "secB" | "summary"
    instantMode: true,
    focusMode: true,
    focusIndexA: 0,
    quizFinished: false,
    shuffledOrders: {}, // { chKey: [id...] }
    mixerConfig: {
      chapters: [1, 2, 3, 4, 5, 6, 7],
      mcqCount: 20,
      secBCount: 4,
      pool: "all",
    },
    mixerPaper: null, // { sectionA: [...], sectionB: [...] }
    allMcqsPaper: null, // { sectionA: [...], sectionB: [...] }
    revealedB: {}, // { key: boolean }
    examSubmittedA: {}, // { scopeKey: boolean }
    timer: { seconds: 0, running: false, intervalId: null },
    progress: loadProgress(),
  };

  function loadProgress() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        return {
          mcqAnswers: parsed.mcqAnswers || {},
          mcqFlags: parsed.mcqFlags || {},
          secBNotes: parsed.secBNotes || {},
          secBScores: parsed.secBScores || {},
          secBFlags: parsed.secBFlags || {},
          theme: parsed.theme || "light",
        };
      }
    } catch (_) {
      // Ignore storage errors
    }
    return {
      mcqAnswers: {},
      mcqFlags: {},
      secBNotes: {},
      secBScores: {},
      secBFlags: {},
      theme: "light",
    };
  }

  function saveProgress() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state.progress));
    } catch (_) {
      // Ignore quota errors
    }
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function formatLatexInline(expr) {
    let s = escapeHtml(expr.trim());
    s = s.replace(/\\text\{([^}]*)\}/g, "$1");
    s = s.replace(/\\mathbf\{([^}]*)\}/g, "<strong>$1</strong>");
    s = s.replace(/\\times/g, "×");
    s = s.replace(/\\%/g, "%");
    // Render \frac{num}{den}
    s = s.replace(/\\frac\{([^}]*)\}\{([^}]*)\}/g, (_, num, den) => {
      return `<span class="frac"><span class="num">${num}</span><span class="den">${den}</span></span>`;
    });
    return s;
  }

  function formatInlineMarkdown(raw) {
    // Tokenize math spans and inline code spans before escaping or parsing emphasis
    const tokens = [];
    let withTokens = String(raw).replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g, (m, d, i) => {
      const inner = d || i;
      if (
        inner.includes("\\frac") ||
        inner.includes("\\text") ||
        inner.includes("\\mathbf") ||
        inner.includes("\\times") ||
        inner.includes("\\%") ||
        /\d+\/\d+/.test(inner)
      ) {
        const idx = tokens.length;
        tokens.push(formatLatexInline(inner));
        return `@@TOK_${idx}@@`;
      }
      return m;
    });

    withTokens = withTokens.replace(/`([^`]+)`/g, (_, codeText) => {
      const idx = tokens.length;
      tokens.push(`<code>${escapeHtml(codeText)}</code>`);
      return `@@TOK_${idx}@@`;
    });

    let html = escapeHtml(withTokens);
    html = html.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
    html = html.replace(/\*([^*\n]+?)\*/g, "<em>$1</em>");
    html = html.replace(/@@TOK_(\d+)@@/g, (_, idx) => tokens[Number(idx)] || "");
    return html;
  }

  function formatBlockMarkdown(raw) {
    const lines = String(raw || "").split(/\r?\n/);
    const out = [];
    let inList = false;

    for (const rawLine of lines) {
      const trimmed = rawLine.trim();
      if (!trimmed || /^---+$/.test(trimmed)) {
        if (inList) {
          out.push("</ul>");
          inList = false;
        }
        continue;
      }

      const bulletMatch = trimmed.match(/^(?:[-*]|\d+\.)\s+(.*)$/);
      if (bulletMatch) {
        if (!inList) {
          out.push("<ul>");
          inList = true;
        }
        out.push(`<li>${formatInlineMarkdown(bulletMatch[1])}</li>`);
      } else {
        if (inList) {
          out.push("</ul>");
          inList = false;
        }
        out.push(`<p>${formatInlineMarkdown(trimmed)}</p>`);
      }
    }

    if (inList) out.push("</ul>");
    return out.join("");
  }

  function mcqKey(chNum, qNum) {
    return `c${chNum}_a${qNum}`;
  }

  function secBKey(chNum, qNum) {
    return `c${chNum}_b${qNum}`;
  }

  function getActivePaper() {
    if (state.mode === "mixer") {
      return state.mixerPaper;
    }
    if (state.mode === "all") {
      return state.allMcqsPaper;
    }
    return state.data.chapters.find((c) => c.chapter === state.activeChapter);
  }

  function getScopeKey() {
    if (state.mode === "mixer") return "mixer";
    if (state.mode === "all") return "all_mcqs";
    return `ch_${state.activeChapter}`;
  }

  function applyTheme(theme) {
    state.progress.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    saveProgress();
  }

  function buildAllMcqsPaper() {
    const allA = [];
    const allB = [];
    const topics = [];
    for (const ch of state.data.chapters) {
      for (const q of ch.sectionA) {
        allA.push({ ...q, _ch: ch.chapter, _displayNum: allA.length + 1 });
        const t = `Ch ${ch.chapter}: ${q.topic}`;
        if (!topics.includes(t)) topics.push(t);
      }
      for (const q of ch.sectionB) {
        allB.push({ ...q, _ch: ch.chapter, _displayNum: allB.length + 1 });
      }
    }
    const secBMarks = allB.reduce((sum, q) => sum + q.marks, 0);
    state.allMcqsPaper = {
      chapter: 0,
      title: "All Chapters Mega Quiz (Chapters 1–7)",
      shortTitle: "All 385 MCQs",
      clo: "CLO1, CLO2 & CLO3",
      sourceFile: "All Chapters 1–7 Exhaustive Exam Papers",
      stats: {
        mcqCount: allA.length,
        secBCount: allB.length,
        secAMarks: allA.length,
        secBMarks,
        totalMarks: allA.length + secBMarks,
      },
      topics,
      sectionA: allA,
      sectionB: allB,
    };
  }

  function initData(data) {
    state.data = data;
    applyTheme(state.progress.theme || "light");
    buildAllMcqsPaper();
    buildMixerChapters();
    buildMixerPaper(false);
    renderSidebar();
    renderAll();
    bindEvents();
  }

  function buildMixerChapters() {
    const host = document.getElementById("mixerChapters");
    host.innerHTML = state.data.chapters
      .map(
        (ch) => `
      <label class="ch-check">
        <input type="checkbox" class="mixer-ch-chk" value="${ch.chapter}" ${
          state.mixerConfig.chapters.includes(ch.chapter) ? "checked" : ""
        } />
        <span>Ch ${ch.chapter}</span>
      </label>`
      )
      .join("");
  }

  function shuffleArray(arr) {
    const copy = arr.slice();
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  function buildMixerPaper(resetSubmitted = true) {
    const selected = state.mixerConfig.chapters;
    const pool = state.mixerConfig.pool;
    let mcqPool = [];
    let secBPool = [];

    for (const ch of state.data.chapters) {
      if (!selected.includes(ch.chapter)) continue;
      for (const q of ch.sectionA) {
        const key = mcqKey(ch.chapter, q.number);
        const userAns = state.progress.mcqAnswers[key];
        const flagged = !!state.progress.mcqFlags[key];
        const keep =
          pool === "all" ||
          (pool === "unanswered" && !userAns) ||
          (pool === "missed" && userAns && userAns !== q.answer) ||
          (pool === "flagged" && flagged);
        if (keep) {
          mcqPool.push({ ...q, _ch: ch.chapter, _key: key });
        }
      }
      for (const q of ch.sectionB) {
        const key = secBKey(ch.chapter, q.number);
        const score = state.progress.secBScores[key];
        const flagged = !!state.progress.secBFlags[key];
        const keep =
          pool === "all" ||
          (pool === "unanswered" && score === undefined) ||
          (pool === "missed" && score !== undefined && score < 7) ||
          (pool === "flagged" && flagged);
        if (keep) {
          secBPool.push({ ...q, _ch: ch.chapter, _key: key });
        }
      }
    }

    mcqPool = shuffleArray(mcqPool).slice(0, state.mixerConfig.mcqCount);
    secBPool = shuffleArray(secBPool).slice(0, state.mixerConfig.secBCount);

    const topics = [];
    for (const q of mcqPool) {
      const t = `Ch ${q._ch}: ${q.topic}`;
      if (!topics.includes(t)) topics.push(t);
    }

    const secAMarks = mcqPool.length;
    const secBMarks = secBPool.reduce((sum, q) => sum + q.marks, 0);

    state.mixerPaper = {
      chapter: 0,
      title: "Custom Mixed Mock Paper",
      shortTitle: "Mock Mixer",
      clo: selected.length ? `Ch ${selected.join(", ")}` : "None",
      sourceFile: "Generated across selected chapters",
      stats: {
        mcqCount: mcqPool.length,
        secBCount: secBPool.length,
        secAMarks,
        secBMarks,
        totalMarks: secAMarks + secBMarks,
      },
      topics,
      sectionA: mcqPool.map((q, idx) => ({ ...q, _displayNum: idx + 1 })),
      sectionB: secBPool.map((q, idx) => ({ ...q, _displayNum: idx + 1 })),
    };

    if (resetSubmitted) {
      state.examSubmittedA.mixer = false;
      state.focusIndexA = 0;
    }
  }

  function computeChapterStats(ch) {
    let mcqCorrect = 0;
    let mcqAnswered = 0;
    let flagged = 0;

    for (const q of ch.sectionA) {
      const k = mcqKey(ch.chapter, q.number);
      const ans = state.progress.mcqAnswers[k];
      if (ans) {
        mcqAnswered += 1;
        if (ans === q.answer) mcqCorrect += 1;
      }
      if (state.progress.mcqFlags[k]) flagged += 1;
    }

    let secBScore = 0;
    let secBGraded = 0;
    for (const q of ch.sectionB) {
      const k = secBKey(ch.chapter, q.number);
      const sc = state.progress.secBScores[k];
      if (typeof sc === "number") {
        secBGraded += 1;
        secBScore += sc;
      }
      if (state.progress.secBFlags[k]) flagged += 1;
    }

    const totalEarned = mcqCorrect + secBScore;
    const totalPossible = ch.stats.totalMarks;
    const pct = totalPossible ? Math.round((totalEarned / totalPossible) * 100) : 0;

    return {
      mcqCorrect,
      mcqAnswered,
      secBScore,
      secBGraded,
      flagged,
      totalEarned,
      totalPossible,
      pct,
    };
  }

  function renderSidebar() {
    const nav = document.getElementById("chapterNav");
    let globalEarned = 0;
    let globalTotal = state.data.summary.totalMarks;

    nav.innerHTML = state.data.chapters
      .map((ch) => {
        const st = computeChapterStats(ch);
        globalEarned += st.totalEarned;
        const isActive = state.mode === "chapter" && state.activeChapter === ch.chapter;
        return `
          <button class="chapter-item ${isActive ? "active" : ""}" data-ch="${ch.chapter}" type="button">
            <div class="chapter-item-top">
              <span>Chapter ${ch.chapter} · ${ch.clo}</span>
              <span>${st.pct}%</span>
            </div>
            <div class="chapter-item-title">${escapeHtml(ch.shortTitle)}</div>
            <div class="chapter-item-meta">
              <span>${ch.stats.mcqCount} MCQ · ${ch.stats.secBCount} Sec B</span>
              <span>${st.totalEarned}/${ch.stats.totalMarks}m</span>
            </div>
            <div class="mini-track">
              <div class="mini-fill" style="width:${st.pct}%"></div>
            </div>
          </button>`;
      })
      .join("");

    const overallPct = globalTotal ? Math.round((globalEarned / globalTotal) * 100) : 0;
    document.getElementById("overallPercent").textContent = `${overallPct}%`;
    document.getElementById("overallBar").style.width = `${overallPct}%`;
    document.getElementById("overallMeta").textContent = `${globalEarned} / ${globalTotal.toLocaleString()} marks mastered`;
  }

  function renderHeaderAndScoreboard() {
    const paper = getActivePaper();
    const isMixer = state.mode === "mixer";
    const isAll = state.mode === "all";

    document.getElementById("mixerPanel").classList.toggle("hidden", !isMixer);
    document.getElementById("heroChapterPill").textContent = isMixer
      ? "Mock Mixer"
      : isAll
      ? "All Chapters (1–7)"
      : `Chapter ${paper.chapter}`;
    document.getElementById("heroCloPill").textContent = paper.clo;
    document.getElementById("heroMarksPill").textContent = `${paper.stats.totalMarks} Marks`;
    document.getElementById("heroTitle").textContent = paper.title;
    document.getElementById("mobileSubtitle").textContent = isMixer
      ? "Custom Mock"
      : isAll
      ? "All 385 MCQs"
      : `Chapter ${paper.chapter}`;
    document.getElementById("tabCountA").textContent = paper.stats.mcqCount;
    document.getElementById("tabCountB").textContent = paper.stats.secBCount;
    document.getElementById("sourceFileName").textContent = paper.sourceFile;

    let mcqCorrect = 0;
    let mcqAnswered = 0;
    let secBScore = 0;
    let secBGraded = 0;
    let flagged = 0;
    const scopeKey = getScopeKey();
    const showGradedA = state.instantMode || !!state.examSubmittedA[scopeKey];

    for (const q of paper.sectionA) {
      const chNum = q._ch || paper.chapter;
      const k = mcqKey(chNum, q.number);
      const ans = state.progress.mcqAnswers[k];
      if (ans) {
        mcqAnswered += 1;
        if (ans === q.answer) mcqCorrect += 1;
      }
      if (state.progress.mcqFlags[k]) flagged += 1;
    }

    for (const q of paper.sectionB) {
      const chNum = q._ch || paper.chapter;
      const k = secBKey(chNum, q.number);
      const sc = state.progress.secBScores[k];
      if (typeof sc === "number") {
        secBGraded += 1;
        secBScore += sc;
      }
      if (state.progress.secBFlags[k]) flagged += 1;
    }

    document.getElementById("statSecA").textContent = showGradedA
      ? `${mcqCorrect} / ${paper.stats.secAMarks}`
      : `? / ${paper.stats.secAMarks}`;
    document.getElementById("statSecASub").textContent = `${mcqAnswered} / ${paper.stats.mcqCount} answered`;
    document.getElementById("statSecB").textContent = `${secBScore} / ${paper.stats.secBMarks}`;
    document.getElementById("statSecBSub").textContent = `${secBGraded} / ${paper.stats.secBCount} self-graded`;

    const earned = (showGradedA ? mcqCorrect : 0) + secBScore;
    const totalPct = paper.stats.totalMarks ? Math.round((earned / paper.stats.totalMarks) * 100) : 0;
    document.getElementById("statTotal").textContent = `${earned} / ${paper.stats.totalMarks}`;
    document.getElementById("statTotalPct").textContent = `${totalPct}% mastery`;
    document.getElementById("statFlagged").textContent = String(flagged);

    // Populate topic filter
    const topicSelect = document.getElementById("topicFilterA");
    const prevTopic = topicSelect.value;
    topicSelect.innerHTML =
      `<option value="all">All Topics (${paper.topics.length})</option>` +
      paper.topics.map((t) => `<option value="${escapeHtml(t)}">${escapeHtml(t)}</option>`).join("");
    if (paper.topics.includes(prevTopic)) {
      topicSelect.value = prevTopic;
    } else {
      topicSelect.value = "all";
    }

    document.getElementById("submitAllABtn").classList.toggle("hidden", state.instantMode);
    document.getElementById("submitAllABtn").textContent = state.examSubmittedA[scopeKey]
      ? "✓ Graded (Re-grade)"
      : "Grade Section A";
  }

  function getOrderedMcqs(paper) {
    const scopeKey = getScopeKey();
    const order = state.shuffledOrders[scopeKey];
    let list = paper.sectionA.slice();
    if (order && order.length === list.length) {
      const map = new Map(list.map((q) => [`${q._ch || paper.chapter}:${q.number}`, q]));
      list = order.map((id) => map.get(id)).filter(Boolean);
    }
    return list;
  }

  function getFilteredMcqs(paper) {
    const topicVal = document.getElementById("topicFilterA").value;
    const statusVal = document.getElementById("statusFilterA").value;
    const query = document.getElementById("searchA").value.trim().toLowerCase();
    const multiChapter = state.mode === "mixer" || state.mode === "all";

    return getOrderedMcqs(paper).filter((q) => {
      const chNum = q._ch || paper.chapter;
      const k = mcqKey(chNum, q.number);
      const ans = state.progress.mcqAnswers[k];
      const flagged = !!state.progress.mcqFlags[k];
      const topicLabel = multiChapter ? `Ch ${chNum}: ${q.topic}` : q.topic;

      if (topicVal !== "all" && topicLabel !== topicVal) return false;
      if (statusVal === "unanswered" && ans) return false;
      if (statusVal === "correct" && ans !== q.answer) return false;
      if (statusVal === "wrong" && (!ans || ans === q.answer)) return false;
      if (statusVal === "flagged" && !flagged) return false;

      if (query) {
        const hay = `${q.question} ${Object.values(q.options).join(" ")} ${topicLabel}`.toLowerCase();
        if (!hay.includes(query)) return false;
      }
      return true;
    });
  }

  function renderQuizCompleteCard(paper, list) {
    const completeEl = document.getElementById("quizCompleteCard");
    let answered = 0;
    let correct = 0;
    let wrong = 0;
    for (const q of list) {
      const chNum = q._ch || paper.chapter;
      const ans = state.progress.mcqAnswers[mcqKey(chNum, q.number)];
      if (ans) {
        answered += 1;
        if (ans === q.answer) correct += 1;
        else wrong += 1;
      }
    }
    const pct = list.length ? Math.round((correct / list.length) * 100) : 0;
    const nextCh = state.mode === "chapter" && state.activeChapter < 7 ? state.activeChapter + 1 : null;

    completeEl.innerHTML = `
      <h3>Quiz Complete!</h3>
      <p class="muted">${escapeHtml(paper.title)} · ${answered} of ${list.length} answered</p>
      <div class="quiz-score-big">${correct} / ${list.length} (${pct}%)</div>
      <p class="muted">${correct} correct · ${wrong} not correct</p>
      <div class="quiz-complete-actions">
        ${wrong > 0 ? `<button id="retryWrongQuizBtn" class="btn btn-primary" type="button">Practice ${wrong} Wrong Question${wrong > 1 ? "s" : ""} Only</button>` : ""}
        <button id="restartQuizBtn" class="btn btn-secondary" type="button">Restart Quiz</button>
        ${nextCh ? `<button id="nextChapterQuizBtn" class="btn btn-secondary" data-next="${nextCh}" type="button">Go to Chapter ${nextCh} →</button>` : ""}
        <button id="reviewAllQuizBtn" class="btn btn-ghost" type="button">Back to Questions</button>
      </div>
    `;
  }

  function renderSectionA() {
    const paper = getActivePaper();
    const host = document.getElementById("mcqList");
    const focusNav = document.getElementById("focusNavA");
    const completeEl = document.getElementById("quizCompleteCard");
    const list = getFilteredMcqs(paper);
    const scopeKey = getScopeKey();
    const revealGrades = state.instantMode || !!state.examSubmittedA[scopeKey];
    const multiChapter = state.mode === "mixer" || state.mode === "all";

    if (!list.length) {
      focusNav.classList.add("hidden");
      completeEl.classList.add("hidden");
      host.innerHTML = `<div class="empty-state">No MCQs match your current filter. Try resetting filters or switching chapters.</div>`;
      return;
    }

    if (state.focusMode && state.quizFinished) {
      focusNav.classList.add("hidden");
      host.innerHTML = "";
      completeEl.classList.remove("hidden");
      renderQuizCompleteCard(paper, list);
      return;
    }
    completeEl.classList.add("hidden");

    let visibleList = list;
    if (state.focusMode) {
      if (state.focusIndexA >= list.length) state.focusIndexA = list.length - 1;
      if (state.focusIndexA < 0) state.focusIndexA = 0;
      visibleList = [list[state.focusIndexA]];
      focusNav.classList.remove("hidden");

      const answeredInList = list.filter((q) => !!state.progress.mcqAnswers[mcqKey(q._ch || paper.chapter, q.number)]).length;
      const pct = Math.round(((state.focusIndexA + 1) / list.length) * 100);
      document.getElementById("focusCounterA").textContent = `Question ${state.focusIndexA + 1} of ${list.length} (${answeredInList} answered)`;
      document.getElementById("quizProgressBar").style.width = `${pct}%`;
      document.getElementById("prevMcqBtn").disabled = state.focusIndexA === 0;
      document.getElementById("nextMcqBtn").textContent = state.focusIndexA === list.length - 1 ? "Finish Quiz →" : "Next Question →";
    } else {
      focusNav.classList.add("hidden");
    }

    host.innerHTML = visibleList
      .map((q) => {
        const chNum = q._ch || paper.chapter;
        const k = mcqKey(chNum, q.number);
        const userAns = state.progress.mcqAnswers[k];
        const flagged = !!state.progress.mcqFlags[k];
        const isGraded = revealGrades && !!userAns;
        const isCorrect = isGraded && userAns === q.answer;
        const isWrong = isGraded && userAns !== q.answer;
        const displayTitle = multiChapter
          ? `Q${q._displayNum} (Ch ${chNum} · #${q.number})`
          : `Question ${q.number}`;

        const optionsHtml = ["A", "B", "C", "D"]
          .map((letter) => {
            let cls = "opt-btn";
            if (isGraded) {
              if (letter === q.answer) cls += " correct";
              else if (letter === userAns) cls += " wrong";
            } else if (userAns === letter) {
              cls += " selected";
            }
            return `
              <button class="${cls}" data-k="${k}" data-ch="${chNum}" data-q="${q.number}" data-opt="${letter}" type="button">
                <span class="opt-key">${letter}</span>
                <span>${formatInlineMarkdown(q.options[letter])}</span>
              </button>`;
          })
          .join("");

        let feedbackHtml = "";
        if (isGraded) {
          const explText = q.explanation ? formatInlineMarkdown(q.explanation) : formatInlineMarkdown(q.options[q.answer]);
          if (isCorrect) {
            feedbackHtml = `
              <div class="feedback-banner correct">
                <div class="feedback-verdict">✓ Correct! (${q.answer})</div>
                <div class="feedback-expl"><strong>Explanation:</strong> ${explText}</div>
              </div>`;
          } else {
            const wrongReason = q.wrongExplanations && q.wrongExplanations[userAns]
              ? `<div class="feedback-wrong-reason"><strong>Why ${userAns} is wrong:</strong> ${formatInlineMarkdown(q.wrongExplanations[userAns])}</div>`
              : "";
            feedbackHtml = `
              <div class="feedback-banner wrong">
                <div class="feedback-verdict">✗ Not Correct — You selected ${userAns}.</div>
                ${wrongReason}
                <div class="feedback-correct-line">Correct Answer: <strong>${q.answer})</strong> ${formatInlineMarkdown(q.options[q.answer])}</div>
                <div class="feedback-expl"><strong>Why ${q.answer} is correct:</strong> ${explText}</div>
              </div>`;
          }
        }

        const quizFooterHtml = state.focusMode
          ? `<div class="quiz-card-footer">
              <span class="quiz-hint">Shortcuts: A–D or 1–4 to answer · Enter / → for next</span>
              <button class="btn btn-sm btn-primary card-next-btn" type="button">
                ${state.focusIndexA === list.length - 1 ? "Finish &amp; See Results →" : "Next Question →"}
              </button>
            </div>`
          : "";

        return `
          <article class="q-card ${isCorrect ? "is-correct" : ""} ${isWrong ? "is-wrong" : ""}">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">${displayTitle}</span>
                <span class="q-topic">${escapeHtml(q.topic)}</span>
                <span class="q-topic">1 Mark</span>
              </div>
              <div class="q-actions">
                ${userAns ? `<button class="flag-btn clear-mcq-btn" data-k="${k}" type="button">Retry</button>` : ""}
                <button class="flag-btn toggle-flag-a ${flagged ? "flagged" : ""}" data-k="${k}" type="button">
                  ${flagged ? "★ Flagged" : "☆ Flag"}
                </button>
              </div>
            </div>
            <div class="q-stem">${formatBlockMarkdown(q.question)}</div>
            <div class="options-grid">${optionsHtml}</div>
            ${feedbackHtml}
            ${quizFooterHtml}
          </article>`;
      })
      .join("");
  }

  function renderSectionB() {
    const paper = getActivePaper();
    const host = document.getElementById("secBList");
    const statusVal = document.getElementById("statusFilterB").value;
    const query = document.getElementById("searchB").value.trim().toLowerCase();

    const list = paper.sectionB.filter((q) => {
      const chNum = q._ch || paper.chapter;
      const k = secBKey(chNum, q.number);
      const score = state.progress.secBScores[k];
      const flagged = !!state.progress.secBFlags[k];

      if (statusVal === "ungraded" && typeof score === "number") return false;
      if (statusVal === "graded" && typeof score !== "number") return false;
      if (statusVal === "flagged" && !flagged) return false;
      if (query) {
        const hay = `${q.title} ${q.body} ${q.modelAnswer}`.toLowerCase();
        if (!hay.includes(query)) return false;
      }
      return true;
    });

    if (!list.length) {
      host.innerHTML = `<div class="empty-state">No Structured Questions match your current filter.</div>`;
      return;
    }

    host.innerHTML = list
      .map((q) => {
        const chNum = q._ch || paper.chapter;
        const k = secBKey(chNum, q.number);
        const note = state.progress.secBNotes[k] || "";
        const score = state.progress.secBScores[k];
        const flagged = !!state.progress.secBFlags[k];
        const revealed = !!state.revealedB[k];
        const displayHeader = state.mode === "mixer"
          ? `Question ${q._displayNum} (Ch ${chNum} · #${q.number}): ${q.title}`
          : `Question ${q.number}: ${q.title}`;

        const scorePills = Array.from({ length: q.marks + 1 }, (_, n) => {
          const active = score === n ? "active" : "";
          return `<button class="grade-pill ${active}" data-k="${k}" data-score="${n}" type="button">${n}</button>`;
        }).join("");

        return `
          <article class="q-card">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">${escapeHtml(displayHeader)}</span>
                <span class="q-topic">${q.marks} Marks</span>
                ${typeof score === "number" ? `<span class="pill pill-accent">Self-Score: ${score}/${q.marks}</span>` : ""}
              </div>
              <div class="q-actions">
                <button class="flag-btn toggle-flag-b ${flagged ? "flagged" : ""}" data-k="${k}" type="button">
                  ${flagged ? "★ Flagged" : "☆ Flag"}
                </button>
              </div>
            </div>

            <div class="secb-body">${formatBlockMarkdown(q.body)}</div>

            <textarea
              class="scratchpad"
              data-k="${k}"
              placeholder="Draft your structured points or outline here (auto-saved in browser)..."
            >${escapeHtml(note)}</textarea>

            <div class="secb-controls">
              <button class="btn btn-sm ${revealed ? "btn-secondary" : "btn-primary"} toggle-ans-b" data-k="${k}" type="button">
                ${revealed ? "Hide Model Answer" : "Reveal Model Answer & Marking Guide"}
              </button>

              <div class="grade-pills" aria-label="Self-score">
                <span class="grade-label">Self-Grade:</span>
                ${scorePills}
              </div>
            </div>

            ${
              revealed
                ? `<div class="model-answer">
                    <div class="model-answer-title">Model Answer &amp; Marking Guide</div>
                    ${formatBlockMarkdown(q.modelAnswer)}
                  </div>`
                : ""
            }
          </article>`;
      })
      .join("");
  }

  function renderSummary() {
    const paper = getActivePaper();
    const host = document.getElementById("topicBreakdownList");
    const multiChapter = state.mode === "mixer" || state.mode === "all";

    const groups = new Map();
    for (const q of paper.sectionA) {
      const chNum = q._ch || paper.chapter;
      const label = multiChapter ? `Ch ${chNum}: ${q.topic}` : q.topic;
      if (!groups.has(label)) groups.set(label, { total: 0, answered: 0, correct: 0 });
      const g = groups.get(label);
      g.total += 1;
      const ans = state.progress.mcqAnswers[mcqKey(chNum, q.number)];
      if (ans) {
        g.answered += 1;
        if (ans === q.answer) g.correct += 1;
      }
    }

    if (!groups.size) {
      host.innerHTML = `<div class="empty-state">No Section A topics in the active paper.</div>`;
      return;
    }

    host.innerHTML = Array.from(groups.entries())
      .map(([topic, g]) => {
        const pct = g.total ? Math.round((g.correct / g.total) * 100) : 0;
        return `
          <div class="topic-row">
            <div class="topic-row-head">
              <span>${escapeHtml(topic)}</span>
              <span>${g.correct}/${g.total} correct (${g.answered} answered · ${pct}%)</span>
            </div>
            <div class="mini-track">
              <div class="mini-fill" style="width:${pct}%"></div>
            </div>
          </div>`;
      })
      .join("");
  }

  function renderAll() {
    renderHeaderAndScoreboard();
    document.getElementById("panelSecA").classList.toggle("hidden", state.activeTab !== "secA");
    document.getElementById("panelSecB").classList.toggle("hidden", state.activeTab !== "secB");
    document.getElementById("panelSummary").classList.toggle("hidden", state.activeTab !== "summary");

    if (state.activeTab === "secA") renderSectionA();
    else if (state.activeTab === "secB") renderSectionB();
    else renderSummary();

    renderSidebar();
  }

  function setActiveTab(tabName) {
    state.activeTab = tabName;
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      const active = btn.dataset.tab === tabName;
      btn.classList.toggle("active", active);
      btn.setAttribute("aria-selected", String(active));
    });
    renderAll();
  }

  function toggleSidebar(open) {
    const sb = document.getElementById("sidebar");
    const bd = document.getElementById("sidebarBackdrop");
    sb.classList.toggle("open", open);
    bd.classList.toggle("hidden", !open);
  }

  function updateTimerUI() {
    const m = String(Math.floor(state.timer.seconds / 60)).padStart(2, "0");
    const s = String(state.timer.seconds % 60).padStart(2, "0");
    document.getElementById("timerDisplay").textContent = `${m}:${s}`;
    document.getElementById("timerToggleBtn").textContent = state.timer.running ? "Pause" : "Start";
  }

  function bindEvents() {
    // Sidebar navigation
    document.getElementById("chapterNav").addEventListener("click", (e) => {
      const btn = e.target.closest(".chapter-item");
      if (!btn) return;
      state.mode = "chapter";
      state.activeChapter = Number(btn.dataset.ch);
      state.focusIndexA = 0;
      state.quizFinished = false;
      document.querySelectorAll(".mode-btn").forEach((b) => b.classList.toggle("active", b.dataset.mode === "chapter"));
      toggleSidebar(false);
      renderAll();
    });

    // Mode switch
    document.querySelectorAll(".mode-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.mode = btn.dataset.mode;
        state.focusIndexA = 0;
        state.quizFinished = false;
        document.querySelectorAll(".mode-btn").forEach((b) => {
          const active = b === btn;
          b.classList.toggle("active", active);
          b.setAttribute("aria-selected", String(active));
        });
        if (state.mode === "mixer" && !state.mixerPaper) buildMixerPaper();
        toggleSidebar(false);
        renderAll();
      });
    });

    // Tabs
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => setActiveTab(btn.dataset.tab));
    });

    // Mobile drawer
    document.getElementById("menuToggleBtn").addEventListener("click", () => toggleSidebar(true));
    document.getElementById("sidebarBackdrop").addEventListener("click", () => toggleSidebar(false));

    // Theme & Print & Reset
    const toggleTheme = () => applyTheme(state.progress.theme === "dark" ? "light" : "dark");
    document.getElementById("themeToggleBtn").addEventListener("click", toggleTheme);
    document.getElementById("themeToggleMobile").addEventListener("click", toggleTheme);
    document.getElementById("printBtn").addEventListener("click", () => window.print());

    document.getElementById("resetProgressBtn").addEventListener("click", () => {
      if (!confirm("Reset ALL saved MCQ answers, Section B scores, flags, and notes across Chapters 1–7?")) return;
      state.progress = {
        mcqAnswers: {},
        mcqFlags: {},
        secBNotes: {},
        secBScores: {},
        secBFlags: {},
        theme: state.progress.theme,
      };
      state.revealedB = {};
      state.examSubmittedA = {};
      saveProgress();
      renderAll();
    });

    // Timer
    document.getElementById("timerToggleBtn").addEventListener("click", () => {
      if (state.timer.running) {
        clearInterval(state.timer.intervalId);
        state.timer.running = false;
      } else {
        state.timer.running = true;
        state.timer.intervalId = setInterval(() => {
          state.timer.seconds += 1;
          updateTimerUI();
        }, 1000);
      }
      updateTimerUI();
    });

    document.getElementById("timerResetBtn").addEventListener("click", () => {
      clearInterval(state.timer.intervalId);
      state.timer.running = false;
      state.timer.seconds = 0;
      updateTimerUI();
    });

    // Mixer
    document.getElementById("generateMockBtn").addEventListener("click", () => {
      const checked = Array.from(document.querySelectorAll(".mixer-ch-chk:checked")).map((c) => Number(c.value));
      state.mixerConfig.chapters = checked;
      state.mixerConfig.mcqCount = Number(document.getElementById("mixerMcqCount").value);
      state.mixerConfig.secBCount = Number(document.getElementById("mixerSecBCount").value);
      state.mixerConfig.pool = document.getElementById("mixerSourceFilter").value;
      buildMixerPaper(true);
      state.focusIndexA = 0;
      state.quizFinished = false;
      renderAll();
    });

    // Section A toolbar
    document.getElementById("topicFilterA").addEventListener("change", () => {
      state.focusIndexA = 0;
      state.quizFinished = false;
      renderSectionA();
    });
    document.getElementById("statusFilterA").addEventListener("change", () => {
      state.focusIndexA = 0;
      state.quizFinished = false;
      renderSectionA();
    });
    document.getElementById("searchA").addEventListener("input", () => {
      state.focusIndexA = 0;
      state.quizFinished = false;
      renderSectionA();
    });

    document.getElementById("instantModeChk").addEventListener("change", (e) => {
      state.instantMode = e.target.checked;
      renderAll();
    });

    document.getElementById("focusModeChk").addEventListener("change", (e) => {
      state.focusMode = e.target.checked;
      state.focusIndexA = 0;
      state.quizFinished = false;
      renderSectionA();
    });

    const advanceQuiz = () => {
      const list = getFilteredMcqs(getActivePaper());
      if (state.focusIndexA >= list.length - 1) {
        state.quizFinished = true;
      } else {
        state.focusIndexA += 1;
      }
      renderSectionA();
    };

    document.getElementById("prevMcqBtn").addEventListener("click", () => {
      if (state.focusIndexA > 0) {
        state.focusIndexA -= 1;
        state.quizFinished = false;
        renderSectionA();
      }
    });

    document.getElementById("nextMcqBtn").addEventListener("click", advanceQuiz);

    document.getElementById("shuffleABtn").addEventListener("click", () => {
      const paper = getActivePaper();
      const scopeKey = getScopeKey();
      const ids = paper.sectionA.map((q) => `${q._ch || paper.chapter}:${q.number}`);
      state.shuffledOrders[scopeKey] = shuffleArray(ids);
      state.focusIndexA = 0;
      state.quizFinished = false;
      renderSectionA();
    });

    document.getElementById("submitAllABtn").addEventListener("click", () => {
      state.examSubmittedA[getScopeKey()] = true;
      renderAll();
    });

    document.getElementById("resetChapterABtn").addEventListener("click", () => {
      const paper = getActivePaper();
      for (const q of paper.sectionA) {
        delete state.progress.mcqAnswers[mcqKey(q._ch || paper.chapter, q.number)];
      }
      state.examSubmittedA[getScopeKey()] = false;
      state.focusIndexA = 0;
      state.quizFinished = false;
      saveProgress();
      renderAll();
    });

    // Section A card delegation
    document.getElementById("mcqList").addEventListener("click", (e) => {
      const nextBtn = e.target.closest(".card-next-btn");
      if (nextBtn) {
        advanceQuiz();
        return;
      }
      const optBtn = e.target.closest(".opt-btn");
      if (optBtn) {
        state.progress.mcqAnswers[optBtn.dataset.k] = optBtn.dataset.opt;
        saveProgress();
        renderAll();
        return;
      }
      const clearBtn = e.target.closest(".clear-mcq-btn");
      if (clearBtn) {
        delete state.progress.mcqAnswers[clearBtn.dataset.k];
        saveProgress();
        renderAll();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-a");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.mcqFlags[k] = !state.progress.mcqFlags[k];
        saveProgress();
        renderAll();
      }
    });

    // Quiz Complete Card delegation
    document.getElementById("quizCompleteCard").addEventListener("click", (e) => {
      if (e.target.closest("#retryWrongQuizBtn")) {
        document.getElementById("statusFilterA").value = "wrong";
        state.focusIndexA = 0;
        state.quizFinished = false;
        renderSectionA();
      } else if (e.target.closest("#restartQuizBtn")) {
        const paper = getActivePaper();
        for (const q of paper.sectionA) {
          delete state.progress.mcqAnswers[mcqKey(q._ch || paper.chapter, q.number)];
        }
        document.getElementById("statusFilterA").value = "all";
        state.focusIndexA = 0;
        state.quizFinished = false;
        saveProgress();
        renderAll();
      } else if (e.target.closest("#nextChapterQuizBtn")) {
        const nextCh = Number(e.target.closest("#nextChapterQuizBtn").dataset.next);
        state.mode = "chapter";
        state.activeChapter = nextCh;
        state.focusIndexA = 0;
        state.quizFinished = false;
        document.getElementById("statusFilterA").value = "all";
        renderAll();
      } else if (e.target.closest("#reviewAllQuizBtn")) {
        state.quizFinished = false;
        renderSectionA();
      }
    });

    // Section B toolbar & delegation
    document.getElementById("statusFilterB").addEventListener("change", renderSectionB);
    document.getElementById("searchB").addEventListener("input", renderSectionB);

    document.getElementById("revealAllBBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      for (const q of paper.sectionB) {
        state.revealedB[secBKey(q._ch || paper.chapter, q.number)] = true;
      }
      renderSectionB();
    });

    document.getElementById("hideAllBBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      for (const q of paper.sectionB) {
        state.revealedB[secBKey(q._ch || paper.chapter, q.number)] = false;
      }
      renderSectionB();
    });

    document.getElementById("resetChapterBBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      for (const q of paper.sectionB) {
        const k = secBKey(q._ch || paper.chapter, q.number);
        delete state.progress.secBScores[k];
        delete state.progress.secBNotes[k];
      }
      saveProgress();
      renderAll();
    });

    const secBList = document.getElementById("secBList");
    secBList.addEventListener("click", (e) => {
      const ansBtn = e.target.closest(".toggle-ans-b");
      if (ansBtn) {
        const k = ansBtn.dataset.k;
        state.revealedB[k] = !state.revealedB[k];
        renderSectionB();
        return;
      }
      const gradeBtn = e.target.closest(".grade-pill");
      if (gradeBtn) {
        state.progress.secBScores[gradeBtn.dataset.k] = Number(gradeBtn.dataset.score);
        saveProgress();
        renderAll();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-b");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.secBFlags[k] = !state.progress.secBFlags[k];
        saveProgress();
        renderAll();
      }
    });

    secBList.addEventListener("input", (e) => {
      const ta = e.target.closest(".scratchpad");
      if (ta) {
        state.progress.secBNotes[ta.dataset.k] = ta.value;
        saveProgress();
      }
    });

    // Summary quick drills
    document.getElementById("drillWrongBtn").addEventListener("click", () => {
      document.getElementById("statusFilterA").value = "wrong";
      state.focusIndexA = 0;
      state.quizFinished = false;
      setActiveTab("secA");
    });
    document.getElementById("drillFlaggedBtn").addEventListener("click", () => {
      document.getElementById("statusFilterA").value = "flagged";
      state.focusIndexA = 0;
      state.quizFinished = false;
      setActiveTab("secA");
    });
    document.getElementById("jumpUngradedBBtn").addEventListener("click", () => {
      document.getElementById("statusFilterB").value = "ungraded";
      setActiveTab("secB");
    });

    // Keyboard shortcuts in Quiz Mode
    document.addEventListener("keydown", (e) => {
      if (e.target.tagName === "TEXTAREA" || e.target.tagName === "INPUT" || e.target.tagName === "SELECT") {
        return;
      }
      if (state.activeTab === "secA" && state.focusMode && !state.quizFinished) {
        const keyMap = { "1": "A", "2": "B", "3": "C", "4": "D", "a": "A", "b": "B", "c": "C", "d": "D" };
        const letter = keyMap[e.key.toLowerCase()];
        if (letter) {
          const list = getFilteredMcqs(getActivePaper());
          const q = list[state.focusIndexA];
          if (q) {
            const chNum = q._ch || getActivePaper().chapter;
            state.progress.mcqAnswers[mcqKey(chNum, q.number)] = letter;
            saveProgress();
            renderAll();
          }
        } else if (e.key === "ArrowRight" || e.key === "Enter") {
          const list = getFilteredMcqs(getActivePaper());
          if (state.focusIndexA >= list.length - 1) {
            state.quizFinished = true;
          } else {
            state.focusIndexA += 1;
          }
          renderSectionA();
        } else if (e.key === "ArrowLeft") {
          state.focusIndexA = Math.max(0, state.focusIndexA - 1);
          renderSectionA();
        }
      }
    });
  }

  // Boot
  if (window.IML302_EXAMS) {
    initData(window.IML302_EXAMS);
  } else {
    fetch("data/exams.json")
      .then((res) => res.json())
      .then((data) => initData(data))
      .catch((err) => {
        document.getElementById("mcqList").innerHTML = `<div class="empty-state">Failed to load exam data: ${escapeHtml(err.message)}</div>`;
      });
  }
})();
