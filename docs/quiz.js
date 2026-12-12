(() => {
  const STORAGE_KEY = "iml302_exam_bank_v1";

  const state = {
    ch: null,
    index: 0,
    finished: false,
    listMode: false,
    order: null,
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
    s = s.replace(/\\frac\{([^}]*)\}\{([^}]*)\}/g, (_, num, den) => {
      return `<span class="frac"><span class="num">${num}</span><span class="den">${den}</span></span>`;
    });
    return s;
  }

  function formatInlineMarkdown(raw) {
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

  function mcqKey(qNum) {
    return `c${state.ch.chapter}_a${qNum}`;
  }

  function applyTheme(theme) {
    state.progress.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    saveProgress();
  }

  function shuffleArray(arr) {
    const copy = arr.slice();
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  function getOrderedMcqs() {
    let list = state.ch.sectionA.slice();
    if (state.order && state.order.length === list.length) {
      const map = new Map(list.map((q) => [q.number, q]));
      list = state.order.map((n) => map.get(n)).filter(Boolean);
    }
    return list;
  }

  function getFilteredMcqs() {
    const topicVal = document.getElementById("topicFilter").value;
    const statusVal = document.getElementById("statusFilter").value;
    const query = document.getElementById("searchInput").value.trim().toLowerCase();

    return getOrderedMcqs().filter((q) => {
      const k = mcqKey(q.number);
      const ans = state.progress.mcqAnswers[k];
      const flagged = !!state.progress.mcqFlags[k];

      if (topicVal !== "all" && q.topic !== topicVal) return false;
      if (statusVal === "unanswered" && ans) return false;
      if (statusVal === "correct" && ans !== q.answer) return false;
      if (statusVal === "wrong" && (!ans || ans === q.answer)) return false;
      if (statusVal === "flagged" && !flagged) return false;

      if (query) {
        const hay = `${q.question} ${Object.values(q.options).join(" ")} ${q.topic}`.toLowerCase();
        if (!hay.includes(query)) return false;
      }
      return true;
    });
  }

  function renderStats() {
    let answered = 0;
    let correct = 0;
    let wrong = 0;
    let flagged = 0;

    for (const q of state.ch.sectionA) {
      const k = mcqKey(q.number);
      const ans = state.progress.mcqAnswers[k];
      if (ans) {
        answered += 1;
        if (ans === q.answer) correct += 1;
        else wrong += 1;
      }
      if (state.progress.mcqFlags[k]) flagged += 1;
    }

    const total = state.ch.sectionA.length;
    const pct = total ? Math.round((correct / total) * 100) : 0;

    document.getElementById("statScore").textContent = `${correct} / ${total}`;
    document.getElementById("statAnswered").textContent = `${answered} / ${total} answered`;
    document.getElementById("statAccuracy").textContent = answered ? `${Math.round((correct / answered) * 100)}%` : "0%";
    document.getElementById("statWrong").textContent = String(wrong);
    document.getElementById("statMastery").textContent = `${pct}%`;
    document.getElementById("statFlagged").textContent = String(flagged);
  }

  function renderQuizComplete(list) {
    const card = document.getElementById("quizCompleteCard");
    let answered = 0;
    let correct = 0;
    let wrong = 0;

    for (const q of list) {
      const ans = state.progress.mcqAnswers[mcqKey(q.number)];
      if (ans) {
        answered += 1;
        if (ans === q.answer) correct += 1;
        else wrong += 1;
      }
    }

    const pct = list.length ? Math.round((correct / list.length) * 100) : 0;
    const nextCh = state.ch.chapter < 7 ? state.ch.chapter + 1 : null;

    card.innerHTML = `
      <h3>Chapter ${state.ch.chapter} Quiz Complete!</h3>
      <p class="muted">${escapeHtml(state.ch.title)} · ${answered} of ${list.length} answered</p>
      <div class="quiz-score-big">${correct} / ${list.length} (${pct}%)</div>
      <p class="muted">${correct} correct · ${wrong} not correct</p>
      <div class="quiz-complete-actions">
        ${wrong > 0 ? `<button id="retryWrongBtn" class="btn btn-primary" type="button">Practice ${wrong} Wrong Question${wrong > 1 ? "s" : ""} Only</button>` : ""}
        <button id="restartQuizBtn" class="btn btn-secondary" type="button">Restart Chapter ${state.ch.chapter}</button>
        ${nextCh ? `<a class="btn btn-secondary" href="chapter-${nextCh}.html">Next: Chapter ${nextCh} Quiz →</a>` : ""}
        <a class="btn btn-ghost" href="index.html">All Chapters Hub</a>
      </div>
    `;
  }

  function renderQuestions() {
    const list = getFilteredMcqs();
    const host = document.getElementById("mcqList");
    const nav = document.getElementById("focusNav");
    const completeEl = document.getElementById("quizCompleteCard");

    renderStats();

    if (!list.length) {
      nav.classList.add("hidden");
      completeEl.classList.add("hidden");
      host.innerHTML = `<div class="empty-state">No questions match your current filter. Try resetting filters or restarting the quiz.</div>`;
      return;
    }

    if (!state.listMode && state.finished) {
      nav.classList.add("hidden");
      host.innerHTML = "";
      completeEl.classList.remove("hidden");
      renderQuizComplete(list);
      return;
    }
    completeEl.classList.add("hidden");

    let visible = list;
    if (!state.listMode) {
      if (state.index >= list.length) state.index = list.length - 1;
      if (state.index < 0) state.index = 0;
      visible = [list[state.index]];
      nav.classList.remove("hidden");

      const answeredInList = list.filter((q) => !!state.progress.mcqAnswers[mcqKey(q.number)]).length;
      const pct = Math.round(((state.index + 1) / list.length) * 100);
      document.getElementById("focusCounter").textContent = `Question ${state.index + 1} of ${list.length} (${answeredInList} answered)`;
      document.getElementById("quizProgressBar").style.width = `${pct}%`;
      document.getElementById("prevBtn").disabled = state.index === 0;
      document.getElementById("nextBtn").textContent = state.index === list.length - 1 ? "Finish Quiz →" : "Next Question →";
    } else {
      nav.classList.add("hidden");
    }

    host.innerHTML = visible
      .map((q) => {
        const k = mcqKey(q.number);
        const userAns = state.progress.mcqAnswers[k];
        const flagged = !!state.progress.mcqFlags[k];
        const isGraded = !!userAns;
        const isCorrect = isGraded && userAns === q.answer;
        const isWrong = isGraded && userAns !== q.answer;

        const optionsHtml = ["A", "B", "C", "D"]
          .map((letter) => {
            let cls = "opt-btn";
            if (isGraded) {
              if (letter === q.answer) cls += " correct";
              else if (letter === userAns) cls += " wrong";
            }
            return `
              <button class="${cls}" data-k="${k}" data-opt="${letter}" type="button">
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

        const footerHtml = !state.listMode
          ? `<div class="quiz-card-footer">
              <span class="quiz-hint">Shortcuts: A–D or 1–4 to answer · Enter / → for next</span>
              <button class="btn btn-sm btn-primary card-next-btn" type="button">
                ${state.index === list.length - 1 ? "Finish &amp; See Results →" : "Next Question →"}
              </button>
            </div>`
          : "";

        return `
          <article class="q-card ${isCorrect ? "is-correct" : ""} ${isWrong ? "is-wrong" : ""}">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">Question ${q.number}</span>
                <span class="q-topic">${escapeHtml(q.topic)}</span>
                <span class="q-topic">1 Mark</span>
              </div>
              <div class="q-actions">
                ${userAns ? `<button class="flag-btn clear-mcq-btn" data-k="${k}" type="button">Retry</button>` : ""}
                <button class="flag-btn toggle-flag-btn ${flagged ? "flagged" : ""}" data-k="${k}" type="button">
                  ${flagged ? "★ Flagged" : "☆ Flag"}
                </button>
              </div>
            </div>
            <div class="q-stem">${formatBlockMarkdown(q.question)}</div>
            <div class="options-grid">${optionsHtml}</div>
            ${feedbackHtml}
            ${footerHtml}
          </article>`;
      })
      .join("");
  }

  function updateTimerUI() {
    const m = String(Math.floor(state.timer.seconds / 60)).padStart(2, "0");
    const s = String(state.timer.seconds % 60).padStart(2, "0");
    document.getElementById("timerDisplay").textContent = `${m}:${s}`;
    document.getElementById("timerToggleBtn").textContent = state.timer.running ? "Pause" : "Start";
  }

  function advanceQuiz() {
    const list = getFilteredMcqs();
    if (state.index >= list.length - 1) {
      state.finished = true;
    } else {
      state.index += 1;
    }
    renderQuestions();
  }

  function init(chData) {
    state.ch = chData;
    applyTheme(state.progress.theme || "light");

    const topicSel = document.getElementById("topicFilter");
    topicSel.innerHTML =
      `<option value="all">All Topics (${chData.topics.length})</option>` +
      chData.topics.map((t) => `<option value="${escapeHtml(t)}">${escapeHtml(t)}</option>`).join("");

    renderQuestions();

    document.getElementById("themeToggleBtn").addEventListener("click", () => {
      applyTheme(state.progress.theme === "dark" ? "light" : "dark");
    });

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

    document.getElementById("topicFilter").addEventListener("change", () => {
      state.index = 0;
      state.finished = false;
      renderQuestions();
    });

    document.getElementById("statusFilter").addEventListener("change", () => {
      state.index = 0;
      state.finished = false;
      renderQuestions();
    });

    document.getElementById("searchInput").addEventListener("input", () => {
      state.index = 0;
      state.finished = false;
      renderQuestions();
    });

    document.getElementById("listModeChk").addEventListener("change", (e) => {
      state.listMode = e.target.checked;
      state.finished = false;
      renderQuestions();
    });

    document.getElementById("shuffleBtn").addEventListener("click", () => {
      state.order = shuffleArray(state.ch.sectionA.map((q) => q.number));
      state.index = 0;
      state.finished = false;
      renderQuestions();
    });

    document.getElementById("resetBtn").addEventListener("click", () => {
      if (!confirm(`Reset all saved answers for Chapter ${state.ch.chapter}?`)) return;
      for (const q of state.ch.sectionA) {
        delete state.progress.mcqAnswers[mcqKey(q.number)];
      }
      state.index = 0;
      state.finished = false;
      saveProgress();
      renderQuestions();
    });

    document.getElementById("prevBtn").addEventListener("click", () => {
      if (state.index > 0) {
        state.index -= 1;
        state.finished = false;
        renderQuestions();
      }
    });

    document.getElementById("nextBtn").addEventListener("click", advanceQuiz);

    document.getElementById("mcqList").addEventListener("click", (e) => {
      if (e.target.closest(".card-next-btn")) {
        advanceQuiz();
        return;
      }
      const optBtn = e.target.closest(".opt-btn");
      if (optBtn) {
        state.progress.mcqAnswers[optBtn.dataset.k] = optBtn.dataset.opt;
        saveProgress();
        renderQuestions();
        return;
      }
      const clearBtn = e.target.closest(".clear-mcq-btn");
      if (clearBtn) {
        delete state.progress.mcqAnswers[clearBtn.dataset.k];
        saveProgress();
        renderQuestions();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-btn");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.mcqFlags[k] = !state.progress.mcqFlags[k];
        saveProgress();
        renderQuestions();
      }
    });

    document.getElementById("quizCompleteCard").addEventListener("click", (e) => {
      if (e.target.closest("#retryWrongBtn")) {
        document.getElementById("statusFilter").value = "wrong";
        state.index = 0;
        state.finished = false;
        renderQuestions();
      } else if (e.target.closest("#restartQuizBtn")) {
        for (const q of state.ch.sectionA) {
          delete state.progress.mcqAnswers[mcqKey(q.number)];
        }
        document.getElementById("statusFilter").value = "all";
        state.index = 0;
        state.finished = false;
        saveProgress();
        renderQuestions();
      }
    });

    document.addEventListener("keydown", (e) => {
      if (e.target.tagName === "TEXTAREA" || e.target.tagName === "INPUT" || e.target.tagName === "SELECT") {
        return;
      }
      if (!state.listMode && !state.finished) {
        const keyMap = { "1": "A", "2": "B", "3": "C", "4": "D", "a": "A", "b": "B", "c": "C", "d": "D" };
        const letter = keyMap[e.key.toLowerCase()];
        if (letter) {
          const list = getFilteredMcqs();
          const q = list[state.index];
          if (q) {
            state.progress.mcqAnswers[mcqKey(q.number)] = letter;
            saveProgress();
            renderQuestions();
          }
        } else if (e.key === "ArrowRight" || e.key === "Enter") {
          advanceQuiz();
        } else if (e.key === "ArrowLeft" && state.index > 0) {
          state.index -= 1;
          renderQuestions();
        }
      }
    });
  }

  const chAttr = document.body.dataset.chapter;
  if (window.IML302_CHAPTER) {
    init(window.IML302_CHAPTER);
  } else if (chAttr) {
    fetch(`data/chapter-${chAttr}.json`)
      .then((res) => res.json())
      .then((data) => init(data))
      .catch((err) => {
        document.getElementById("mcqList").innerHTML = `<div class="empty-state">Failed to load chapter quiz: ${escapeHtml(err.message)}</div>`;
      });
  }
})();
