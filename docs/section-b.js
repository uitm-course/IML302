(() => {
  const STORAGE_KEY = "iml302_exam_bank_v1";

  const state = {
    ch: null,
    index: 0,
    finished: false,
    listMode: false,
    revealed: {},
    timer: { seconds: 0, running: false, intervalId: null },
    progress: loadProgress(),
  };

  function loadProgress() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const p = JSON.parse(raw);
        return {
          mcqAnswers: p.mcqAnswers || {},
          mcqFlags: p.mcqFlags || {},
          secBNotes: p.secBNotes || {},
          secBScores: p.secBScores || {},
          secBFlags: p.secBFlags || {},
          secBRubric: p.secBRubric || {},
          theme: p.theme || "light",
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
      secBRubric: {},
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
    let listDepth = 0;

    for (const rawLine of lines) {
      const trimmed = rawLine.trim();
      if (!trimmed || /^---+$/.test(trimmed)) {
        while (listDepth > 0) {
          out.push("</ul>");
          listDepth -= 1;
        }
        continue;
      }

      const indentMatch = rawLine.match(/^(\s*)(?:[-*]|\d+\.)\s+(.*)$/);
      if (indentMatch) {
        const depth = indentMatch[1].length >= 2 ? 2 : 1;
        while (listDepth < depth) {
          out.push("<ul>");
          listDepth += 1;
        }
        while (listDepth > depth) {
          out.push("</ul>");
          listDepth -= 1;
        }
        out.push(`<li>${formatInlineMarkdown(indentMatch[2].trim())}</li>`);
      } else {
        while (listDepth > 0) {
          out.push("</ul>");
          listDepth -= 1;
        }
        out.push(`<p>${formatInlineMarkdown(trimmed)}</p>`);
      }
    }

    while (listDepth > 0) {
      out.push("</ul>");
      listDepth -= 1;
    }
    return out.join("");
  }

  function secBKey(qNum) {
    return `c${state.ch.chapter}_b${qNum}`;
  }

  function applyTheme(theme) {
    state.progress.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    saveProgress();
  }

  function getFilteredQuestions() {
    const statusVal = document.getElementById("statusFilter").value;
    const query = document.getElementById("searchInput").value.trim().toLowerCase();

    return state.ch.sectionB.filter((q) => {
      const k = secBKey(q.number);
      const score = state.progress.secBScores[k];
      const flagged = !!state.progress.secBFlags[k];

      if (statusVal === "ungraded" && typeof score === "number") return false;
      if (statusVal === "weak" && (typeof score !== "number" || score >= 7)) return false;
      if (statusVal === "mastered" && (typeof score !== "number" || score < 7)) return false;
      if (statusVal === "flagged" && !flagged) return false;

      if (query) {
        const hay = `${q.title} ${q.body} ${q.modelAnswer}`.toLowerCase();
        if (!hay.includes(query)) return false;
      }
      return true;
    });
  }

  function renderStats() {
    let graded = 0;
    let totalScore = 0;
    let mastered = 0;
    let weak = 0;
    let flagged = 0;

    for (const q of state.ch.sectionB) {
      const k = secBKey(q.number);
      const sc = state.progress.secBScores[k];
      if (typeof sc === "number") {
        graded += 1;
        totalScore += sc;
        if (sc >= 7) mastered += 1;
        else weak += 1;
      }
      if (state.progress.secBFlags[k]) flagged += 1;
    }

    const totalQ = state.ch.sectionB.length;
    const totalMarks = state.ch.stats.secBMarks;
    const pct = totalMarks ? Math.round((totalScore / totalMarks) * 100) : 0;

    document.getElementById("statScore").textContent = `${totalScore} / ${totalMarks}`;
    document.getElementById("statGraded").textContent = `${graded} / ${totalQ} graded`;
    document.getElementById("statMastered").textContent = `${mastered} / ${totalQ}`;
    document.getElementById("statWeak").textContent = String(weak);
    document.getElementById("statPct").textContent = `${pct}%`;
    document.getElementById("statFlagged").textContent = String(flagged);
  }

  function renderCompleteCard(list) {
    const card = document.getElementById("secBCompleteCard");
    let graded = 0;
    let earned = 0;
    let weak = 0;
    const possible = list.reduce((s, q) => s + q.marks, 0);

    for (const q of list) {
      const sc = state.progress.secBScores[secBKey(q.number)];
      if (typeof sc === "number") {
        graded += 1;
        earned += sc;
        if (sc < 7) weak += 1;
      }
    }

    const pct = possible ? Math.round((earned / possible) * 100) : 0;
    const nextCh = state.ch.chapter < 7 ? state.ch.chapter + 1 : null;

    card.innerHTML = `
      <h3>Chapter ${state.ch.chapter} Section B Practice Complete!</h3>
      <p class="muted">${escapeHtml(state.ch.title)} · ${graded} of ${list.length} self-graded</p>
      <div class="quiz-score-big">${earned} / ${possible} (${pct}%)</div>
      <p class="muted">${weak} question${weak === 1 ? "" : "s"} scored below 7/10</p>
      <div class="quiz-complete-actions">
        ${weak > 0 ? `<button id="retryWeakBBtn" class="btn btn-primary" type="button">Review ${weak} Weak Question${weak > 1 ? "s" : ""} (&lt;7/10)</button>` : ""}
        <a class="btn btn-secondary" href="chapter-${state.ch.chapter}.html">Chapter ${state.ch.chapter} MCQ Quiz</a>
        ${nextCh ? `<a class="btn btn-secondary" href="section-b-${nextCh}.html">Next: Chapter ${nextCh} Section B →</a>` : ""}
        <a class="btn btn-ghost" href="index.html">All Chapters Hub</a>
      </div>
    `;
  }

  function renderQuestions() {
    const list = getFilteredQuestions();
    const host = document.getElementById("secBList");
    const nav = document.getElementById("focusNav");
    const completeEl = document.getElementById("secBCompleteCard");

    renderStats();
    document.getElementById("revealAllBtn").classList.toggle("hidden", !state.listMode);
    document.getElementById("hideAllBtn").classList.toggle("hidden", !state.listMode);

    if (!list.length) {
      nav.classList.add("hidden");
      completeEl.classList.add("hidden");
      host.innerHTML = `<div class="empty-state">No Section B questions match your current filter.</div>`;
      return;
    }

    if (!state.listMode && state.finished) {
      nav.classList.add("hidden");
      host.innerHTML = "";
      completeEl.classList.remove("hidden");
      renderCompleteCard(list);
      return;
    }
    completeEl.classList.add("hidden");

    let visible = list;
    if (!state.listMode) {
      if (state.index >= list.length) state.index = list.length - 1;
      if (state.index < 0) state.index = 0;
      visible = [list[state.index]];
      nav.classList.remove("hidden");

      const gradedInList = list.filter((q) => typeof state.progress.secBScores[secBKey(q.number)] === "number").length;
      const pct = Math.round(((state.index + 1) / list.length) * 100);
      document.getElementById("focusCounter").textContent = `Question ${state.index + 1} of ${list.length} (${gradedInList} self-graded)`;
      document.getElementById("quizProgressBar").style.width = `${pct}%`;
      document.getElementById("prevBtn").disabled = state.index === 0;
      document.getElementById("nextBtn").textContent = state.index === list.length - 1 ? "Finish Section B →" : "Next Question →";
    } else {
      nav.classList.add("hidden");
    }

    host.innerHTML = visible
      .map((q) => {
        const k = secBKey(q.number);
        const note = state.progress.secBNotes[k] || "";
        const score = state.progress.secBScores[k];
        const flagged = !!state.progress.secBFlags[k];
        const revealed = !!state.revealed[k];
        const checks = state.progress.secBRubric[k] || [];
        const wordCount = note.trim() ? note.trim().split(/\s+/).length : 0;

        const scorePills = Array.from({ length: q.marks + 1 }, (_, n) => {
          const active = score === n ? "active" : "";
          return `<button class="grade-pill ${active}" data-k="${k}" data-score="${n}" type="button">${n}</button>`;
        }).join("");

        const rubricHtml = (q.rubric || [])
          .map((item, idx) => {
            const checked = !!checks[idx];
            return `
              <label class="rubric-check ${checked ? "checked" : ""}">
                <input type="checkbox" class="rubric-cb" data-k="${k}" data-idx="${idx}" data-marks="${item.marks}" ${checked ? "checked" : ""} />
                <span>${formatInlineMarkdown(item.label)}</span>
              </label>`;
          })
          .join("");

        const footerHtml = !state.listMode
          ? `<div class="quiz-card-footer">
              <span class="quiz-hint">Draft your points above, reveal the guide, tick off points you covered, then move on.</span>
              <button class="btn btn-sm btn-primary card-next-btn" type="button">
                ${state.index === list.length - 1 ? "Finish &amp; See Summary →" : "Next Question →"}
              </button>
            </div>`
          : "";

        return `
          <article class="q-card">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">Question ${q.number}: ${escapeHtml(q.title)}</span>
                <span class="q-topic">${q.marks} Marks</span>
                ${typeof score === "number" ? `<span class="pill pill-accent">Self-Score: ${score}/${q.marks}</span>` : ""}
              </div>
              <div class="q-actions">
                <button class="flag-btn toggle-flag-btn ${flagged ? "flagged" : ""}" data-k="${k}" type="button">
                  ${flagged ? "★ Flagged" : "☆ Flag"}
                </button>
              </div>
            </div>

            <div class="secb-body">${formatBlockMarkdown(q.body)}</div>

            <div class="scratchpad-wrap">
              <textarea
                class="scratchpad"
                data-k="${k}"
                placeholder="Write your structured answer points here (auto-saved)..."
              >${escapeHtml(note)}</textarea>
              <div class="scratchpad-meta" data-meta="${k}">${wordCount} word${wordCount === 1 ? "" : "s"} drafted</div>
            </div>

            <div class="secb-controls">
              <button class="btn btn-sm ${revealed ? "btn-secondary" : "btn-primary"} toggle-ans-btn" data-k="${k}" type="button">
                ${revealed ? "Hide Model Answer &amp; Rubric" : "Reveal Model Answer &amp; Self-Mark"}
              </button>

              <div class="grade-pills" aria-label="Self-score">
                <span class="grade-label">Score:</span>
                ${scorePills}
              </div>
            </div>

            ${
              revealed
                ? `<div class="model-answer">
                    <div class="rubric-box">
                      <div class="model-answer-title">Interactive Marking Checklist (auto-totals score)</div>
                      <div class="rubric-grid">${rubricHtml}</div>
                    </div>
                    <div class="model-answer-title">Model Answer &amp; Marking Guide</div>
                    ${formatBlockMarkdown(q.modelAnswer)}
                  </div>`
                : ""
            }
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

  function advance() {
    const list = getFilteredQuestions();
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

    document.getElementById("revealAllBtn").addEventListener("click", () => {
      for (const q of state.ch.sectionB) state.revealed[secBKey(q.number)] = true;
      renderQuestions();
    });

    document.getElementById("hideAllBtn").addEventListener("click", () => {
      for (const q of state.ch.sectionB) state.revealed[secBKey(q.number)] = false;
      renderQuestions();
    });

    document.getElementById("resetBtn").addEventListener("click", () => {
      if (!confirm(`Reset all Section B notes and self-scores for Chapter ${state.ch.chapter}?`)) return;
      for (const q of state.ch.sectionB) {
        const k = secBKey(q.number);
        delete state.progress.secBNotes[k];
        delete state.progress.secBScores[k];
        delete state.progress.secBRubric[k];
      }
      state.revealed = {};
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

    document.getElementById("nextBtn").addEventListener("click", advance);

    const host = document.getElementById("secBList");
    host.addEventListener("click", (e) => {
      if (e.target.closest(".card-next-btn")) {
        advance();
        return;
      }
      const ansBtn = e.target.closest(".toggle-ans-btn");
      if (ansBtn) {
        const k = ansBtn.dataset.k;
        state.revealed[k] = !state.revealed[k];
        renderQuestions();
        return;
      }
      const gradeBtn = e.target.closest(".grade-pill");
      if (gradeBtn) {
        state.progress.secBScores[gradeBtn.dataset.k] = Number(gradeBtn.dataset.score);
        saveProgress();
        renderQuestions();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-btn");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.secBFlags[k] = !state.progress.secBFlags[k];
        saveProgress();
        renderQuestions();
      }
    });

    host.addEventListener("change", (e) => {
      const cb = e.target.closest(".rubric-cb");
      if (!cb) return;
      const k = cb.dataset.k;
      const idx = Number(cb.dataset.idx);
      const q = state.ch.sectionB.find((item) => secBKey(item.number) === k);
      if (!q) return;
      const checks = state.progress.secBRubric[k] ? state.progress.secBRubric[k].slice() : [];
      checks[idx] = cb.checked;
      state.progress.secBRubric[k] = checks;

      let total = 0;
      (q.rubric || []).forEach((part, i) => {
        if (checks[i]) total += Number(part.marks || 0);
      });
      state.progress.secBScores[k] = Math.min(q.marks, Math.round(total));
      saveProgress();
      renderQuestions();
    });

    host.addEventListener("input", (e) => {
      const ta = e.target.closest(".scratchpad");
      if (ta) {
        const k = ta.dataset.k;
        state.progress.secBNotes[k] = ta.value;
        saveProgress();
        const words = ta.value.trim() ? ta.value.trim().split(/\s+/).length : 0;
        const metaEl = host.querySelector(`.scratchpad-meta[data-meta="${k}"]`);
        if (metaEl) metaEl.textContent = `${words} word${words === 1 ? "" : "s"} drafted`;
      }
    });

    document.getElementById("secBCompleteCard").addEventListener("click", (e) => {
      if (e.target.closest("#retryWeakBBtn")) {
        document.getElementById("statusFilter").value = "weak";
        state.index = 0;
        state.finished = false;
        renderQuestions();
      }
    });
  }

  const chAttr = document.body.dataset.chapter;
  if (window.IML302_SECTION_B) {
    init(window.IML302_SECTION_B);
  } else if (chAttr) {
    fetch(`data/section-b-${chAttr}.json`)
      .then((r) => r.json())
      .then(init)
      .catch((err) => {
        document.getElementById("secBList").innerHTML = `<div class="empty-state">Failed to load Section B data: ${escapeHtml(err.message)}</div>`;
      });
  }
})();
