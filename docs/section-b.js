(() => {
  const Core = window.IML302Core;

  const state = {
    ch: null,
    index: 0,
    finished: false,
    listMode: false,
    snapshotNumbers: [],
    revealed: {},
    keywordChecked: {},
    timer: { seconds: 0, running: false, intervalId: null },
    progress: Core.loadProgress(),
  };

  function secBKey(qNum) {
    return Core.secBKey(state.ch.chapter, qNum);
  }

  function saveSecBPosition() {
    if (!state.ch) return;
    state.progress.positions[`secb_${state.ch.chapter}`] = {
      index: state.index,
      finished: state.finished,
      listMode: state.listMode,
      status: document.getElementById("statusFilter").value,
      search: document.getElementById("searchInput").value,
    };
    Core.saveProgress(state.progress);
  }

  function restoreSecBPosition() {
    const saved = state.progress.positions && state.progress.positions[`secb_${state.ch.chapter}`];
    if (!saved || typeof saved !== "object") return;
    if (typeof saved.listMode === "boolean") {
      state.listMode = saved.listMode;
      document.getElementById("listModeChk").checked = saved.listMode;
    }
    if (saved.status) {
      const sel = document.getElementById("statusFilter");
      if (Array.from(sel.options).some((o) => o.value === saved.status)) {
        sel.value = saved.status;
      }
    }
    if (typeof saved.search === "string") {
      document.getElementById("searchInput").value = saved.search;
    }
    if (typeof saved.index === "number" && saved.index >= 0) {
      state.index = saved.index;
    }
    state.finished = !!saved.finished;
  }

  function rebuildSnapshot() {
    const statusVal = document.getElementById("statusFilter").value;
    const query = document.getElementById("searchInput").value.trim().toLowerCase();

    const filtered = state.ch.sectionB.filter((q) => {
      const k = secBKey(q.number);
      const score = state.progress.secBScores[k];
      const flagged = !!state.progress.secBFlags[k];
      const mastered = Core.isSecBMastered(score, q.marks);

      if (statusVal === "ungraded" && typeof score === "number") return false;
      if (statusVal === "weak" && (typeof score !== "number" || mastered)) return false;
      if (statusVal === "mastered" && !mastered) return false;
      if (statusVal === "flagged" && !flagged) return false;

      if (query) {
        const hay = `${q.title} ${q.body} ${q.modelAnswer}`.toLowerCase();
        if (!hay.includes(query)) return false;
      }
      return true;
    });

    state.snapshotNumbers = filtered.map((q) => q.number);
  }

  function getActiveQuestions() {
    const map = new Map(state.ch.sectionB.map((q) => [q.number, q]));
    return state.snapshotNumbers.map((n) => map.get(n)).filter(Boolean);
  }

  function computeRubricTotal(q, checks) {
    let total = 0;
    (q.rubric || []).forEach((part, i) => {
      if (checks[i]) total += Number(part.marks || 0);
    });
    return Math.min(q.marks, Math.round(total));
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
        if (Core.isSecBMastered(sc, q.marks)) mastered += 1;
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
        if (!Core.isSecBMastered(sc, q.marks)) weak += 1;
      }
    }

    const pct = possible ? Math.round((earned / possible) * 100) : 0;
    const nextCh = state.ch.chapter < 7 ? state.ch.chapter + 1 : null;

    card.innerHTML = `
      <h3><span class="mif-trophy"></span> Chapter ${state.ch.chapter} Section B Practice Complete!</h3>
      <p class="muted">${Core.escapeHtml(state.ch.title)} · ${graded} of ${list.length} self-graded</p>
      <div class="quiz-score-big">${earned} / ${possible} (${pct}%)</div>
      <p class="muted">${weak} question${weak === 1 ? "" : "s"} scored below 70%</p>
      <div class="quiz-complete-actions">
        ${weak > 0 ? `<button id="retryWeakBBtn" class="btn btn-primary" type="button"><span class="mif-loop2"></span> Review ${weak} Weak Question${weak > 1 ? "s" : ""} (&lt;70%)</button>` : ""}
        <a class="btn btn-secondary" href="chapter-${state.ch.chapter}.html"><span class="mif-question"></span> Chapter ${state.ch.chapter} MCQ Quiz</a>
        ${nextCh ? `<a class="btn btn-secondary" href="section-b-${nextCh}.html">Next: Chapter ${nextCh} Section B <span class="mif-chevron-right"></span></a>` : ""}
        <a class="btn btn-ghost" href="index.html"><span class="mif-home"></span> All Chapters Hub</a>
      </div>
    `;
  }

  function renderKeywordPanel(q, note) {
    const k = secBKey(q.number);
    if (!state.keywordChecked[k]) return "";
    const analysis = Core.analyzeDraftKeywords(note, q.rubric, q.modelAnswer);
    if (!analysis.concepts.length) {
      return `<div class="keyword-check-panel">No distinct keywords found to match.</div>`;
    }
    return `
      <div class="keyword-check-panel">
        <strong>Key Concept Check (${analysis.matched.length}/${analysis.concepts.length} covered in your draft):</strong>
        <div class="kw-chips">
          ${analysis.matched.map((c) => `<span class="kw-chip hit"><span class="mif-checkmark"></span> ${Core.escapeHtml(c)}</span>`).join("")}
          ${analysis.missing.map((c) => `<span class="kw-chip miss"><span class="mif-cross"></span> ${Core.escapeHtml(c)}</span>`).join("")}
        </div>
      </div>
    `;
  }

  function renderQuestions() {
    const list = getActiveQuestions();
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
      saveSecBPosition();
      return;
    }

    if (!state.listMode && state.finished) {
      nav.classList.add("hidden");
      host.innerHTML = "";
      completeEl.classList.remove("hidden");
      renderCompleteCard(list);
      saveSecBPosition();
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
      document.getElementById("nextBtn").innerHTML = state.index === list.length - 1
        ? `Finish Section B <span class="mif-chevron-right"></span>`
        : `Next Question <span class="mif-chevron-right"></span>`;
    } else {
      nav.classList.add("hidden");
    }

    saveSecBPosition();

    const activeSpeakId = Core.tts.getActiveId();

    host.innerHTML = visible
      .map((q) => {
        const k = secBKey(q.number);
        const note = state.progress.secBNotes[k] || "";
        const score = state.progress.secBScores[k];
        const flagged = !!state.progress.secBFlags[k];
        const revealed = !!state.revealed[k];
        const checks = state.progress.secBRubric[k] || [];
        const isManual = !!state.progress.secBManual[k];
        const rubricTotal = computeRubricTotal(q, checks);
        const wordCount = note.trim() ? note.trim().split(/\s+/).length : 0;
        const targetMin = q.marks * 15;
        const targetMax = q.marks * 25;
        const speakQId = `secb_${k}`;
        const speakAId = `secb_ans_${k}`;
        const isSpeakingQ = activeSpeakId === speakQId;
        const isSpeakingA = activeSpeakId === speakAId;

        const scorePills = Array.from({ length: q.marks + 1 }, (_, n) => {
          const active = score === n ? "active" : "";
          return `<button class="grade-pill ${active}" data-k="${k}" data-score="${n}" aria-pressed="${score === n ? "true" : "false"}" type="button">${n}</button>`;
        }).join("");

        const rubricHtml = (q.rubric || [])
          .map((item, idx) => {
            const checked = !!checks[idx];
            return `
              <label class="rubric-check ${checked ? "checked" : ""}">
                <input type="checkbox" class="rubric-cb" data-k="${k}" data-idx="${idx}" data-marks="${item.marks}" ${checked ? "checked" : ""} />
                <span>${Core.formatInlineMarkdown(item.label)}</span>
              </label>`;
          })
          .join("");

        const footerHtml = !state.listMode
          ? `<div class="quiz-card-footer">
              <span class="quiz-hint">Draft your points above, check key concepts or reveal the guide, then score yourself.</span>
              <button class="btn btn-sm btn-primary card-next-btn" type="button">
                ${state.index === list.length - 1 ? `Finish &amp; See Summary <span class="mif-chevron-right"></span>` : `Next Question <span class="mif-chevron-right"></span>`}
              </button>
            </div>`
          : "";

        return `
          <article class="q-card">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">Question ${q.number}: ${Core.escapeHtml(q.title)}</span>
                <span class="q-topic">${q.marks} Marks</span>
                ${typeof score === "number" ? `<span class="pill pill-accent">Self-Score: ${score}/${q.marks}</span>` : ""}
              </div>
              <div class="q-actions">
                <button class="flag-btn speak-btn speak-secb-q ${isSpeakingQ ? "speaking" : ""}" data-speak-id="${speakQId}" data-q="${q.number}" type="button" title="Read question aloud">
                  <span class="${isSpeakingQ ? "mif-stop" : "mif-volume-high"}"></span> ${isSpeakingQ ? "Stop" : "Read"}
                </button>
                <button class="flag-btn toggle-flag-btn ${flagged ? "flagged" : ""}" data-k="${k}" aria-pressed="${flagged ? "true" : "false"}" type="button">
                  <span class="${flagged ? "mif-star-full" : "mif-star-empty"}"></span> ${flagged ? "Flagged" : "Flag"}
                </button>
              </div>
            </div>

            <div class="secb-body">${Core.formatBlockMarkdown(q.body)}</div>

            <div class="scratchpad-wrap">
              <textarea
                class="scratchpad"
                data-k="${k}"
                placeholder="Write your structured answer points here (auto-saved)..."
              >${Core.escapeHtml(note)}</textarea>
              <div class="scratchpad-meta" data-meta="${k}" data-min="${targetMin}" data-max="${targetMax}">${wordCount} word${wordCount === 1 ? "" : "s"} drafted · target ~${targetMin}–${targetMax} words</div>
            </div>

            <div class="secb-controls">
              <div class="toolbar-group">
                <button class="btn btn-sm ${revealed ? "btn-secondary" : "btn-primary"} toggle-ans-btn" data-k="${k}" type="button">
                  <span class="mif-eye"></span> ${revealed ? "Hide Model Answer &amp; Rubric" : "Reveal Model Answer &amp; Self-Mark"}
                </button>
                <button class="btn btn-sm btn-secondary toggle-kw-btn" data-k="${k}" type="button">
                  <span class="mif-spell-check"></span> ${state.keywordChecked[k] ? "Hide Key Points Check" : "Check Key Points"}
                </button>
              </div>

              <div class="grade-pills" aria-label="Self-score">
                <span class="grade-label">Score:</span>
                ${scorePills}
              </div>
            </div>

            ${renderKeywordPanel(q, note)}

            ${
              revealed
                ? `<div class="model-answer">
                    <div class="rubric-box">
                      <div class="rubric-sync-row">
                        <span class="model-answer-title" style="margin-bottom:0">Interactive Marking Checklist (Rubric total: ${rubricTotal}/${q.marks})</span>
                        ${
                          isManual
                            ? `<button class="btn btn-sm btn-ghost sync-rubric-btn" data-k="${k}" type="button">Manual score active · Sync to ${rubricTotal}/${q.marks}</button>`
                            : ""
                        }
                      </div>
                      <div class="rubric-grid">${rubricHtml}</div>
                    </div>
                    <div class="rubric-sync-row">
                      <div class="model-answer-title" style="margin-bottom:0">Model Answer &amp; Marking Guide</div>
                      <button class="flag-btn speak-btn speak-expl-btn speak-secb-ans ${isSpeakingA ? "speaking" : ""}" data-speak-id="${speakAId}" data-q="${q.number}" type="button">
                        <span class="${isSpeakingA ? "mif-stop" : "mif-volume-medium"}"></span> ${isSpeakingA ? "Stop" : "Listen"}
                      </button>
                    </div>
                    ${Core.formatBlockMarkdown(q.modelAnswer)}
                  </div>`
                : ""
            }
            ${footerHtml}
          </article>`;
      })
      .join("");
  }

  function updateTimerUI() {
    document.getElementById("timerDisplay").textContent = Core.formatSeconds(state.timer.seconds);
    document.getElementById("timerToggleBtn").innerHTML = state.timer.running
      ? `<span class="mif-pause"></span> Pause`
      : `<span class="mif-play"></span> Start`;
  }

  function speakSecBQuestion(q) {
    if (!q) return;
    const k = secBKey(q.number);
    Core.tts.toggle(`secb_${k}`, Core.buildSecBSpeechText(q, `Question ${q.number}: ${q.title}`), state.progress.tts);
  }

  function speakSecBAnswer(q) {
    if (!q) return;
    const k = secBKey(q.number);
    Core.tts.toggle(`secb_ans_${k}`, `Model answer for ${q.title}. ${q.modelAnswer}`, state.progress.tts);
  }

  function syncSpeakButtons(activeId) {
    document.querySelectorAll(".speak-btn").forEach((btn) => {
      const isMe = activeId && btn.dataset.speakId === activeId;
      btn.classList.toggle("speaking", !!isMe);
      const isAns = btn.classList.contains("speak-expl-btn");
      btn.innerHTML = isMe
        ? `<span class="mif-stop"></span> Stop`
        : `<span class="${isAns ? "mif-volume-medium" : "mif-volume-high"}"></span> ${isAns ? "Listen" : "Read"}`;
    });
  }

  function maybeAutoRead() {
    Core.tts.stop();
    if (!state.progress.tts.autoRead || state.listMode || state.finished) return;
    const q = getActiveQuestions()[state.index];
    if (q) speakSecBQuestion(q);
  }

  function advance() {
    const list = getActiveQuestions();
    if (state.index >= list.length - 1) {
      state.finished = true;
    } else {
      state.index += 1;
    }
    renderQuestions();
    maybeAutoRead();
  }

  function init(chData) {
    state.ch = chData;
    Core.applyTheme(state.progress, state.progress.theme || "light");
    Core.registerServiceWorker();
    Core.tts.subscribe(syncSpeakButtons);

    const autoChk = document.getElementById("autoReadChk");
    const rateSel = document.getElementById("ttsRateSelect");
    if (autoChk) {
      autoChk.checked = !!state.progress.tts.autoRead;
      autoChk.disabled = !Core.tts.isSupported();
      autoChk.addEventListener("change", (e) => {
        state.progress.tts.autoRead = e.target.checked;
        Core.saveProgress(state.progress);
        if (e.target.checked) maybeAutoRead();
        else Core.tts.stop();
      });
    }
    if (rateSel) {
      rateSel.value = String(state.progress.tts.rate || 1);
      rateSel.disabled = !Core.tts.isSupported();
      rateSel.addEventListener("change", (e) => {
        state.progress.tts.rate = Number(e.target.value) || 1.0;
        Core.saveProgress(state.progress);
      });
    }

    restoreSecBPosition();
    rebuildSnapshot();
    renderQuestions();

    document.getElementById("themeToggleBtn").addEventListener("click", () => {
      Core.applyTheme(state.progress, state.progress.theme === "dark" ? "light" : "dark");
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

    const onFilterChange = () => {
      state.index = 0;
      state.finished = false;
      rebuildSnapshot();
      renderQuestions();
    };

    document.getElementById("statusFilter").addEventListener("change", onFilterChange);
    document.getElementById("searchInput").addEventListener("input", onFilterChange);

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
        delete state.progress.secBManual[k];
      }
      state.revealed = {};
      state.keywordChecked = {};
      state.index = 0;
      state.finished = false;
      Core.saveProgress(state.progress);
      rebuildSnapshot();
      renderQuestions();
    });

    document.getElementById("prevBtn").addEventListener("click", () => {
      if (state.index > 0) {
        state.index -= 1;
        state.finished = false;
        renderQuestions();
        maybeAutoRead();
      }
    });

    document.getElementById("nextBtn").addEventListener("click", advance);

    const host = document.getElementById("secBList");
    host.addEventListener("click", (e) => {
      const sqBtn = e.target.closest(".speak-secb-q");
      if (sqBtn) {
        const q = state.ch.sectionB.find((item) => item.number === Number(sqBtn.dataset.q));
        speakSecBQuestion(q);
        return;
      }
      const saBtn = e.target.closest(".speak-secb-ans");
      if (saBtn) {
        const q = state.ch.sectionB.find((item) => item.number === Number(saBtn.dataset.q));
        speakSecBAnswer(q);
        return;
      }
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
      const kwBtn = e.target.closest(".toggle-kw-btn");
      if (kwBtn) {
        const k = kwBtn.dataset.k;
        state.keywordChecked[k] = !state.keywordChecked[k];
        renderQuestions();
        return;
      }
      const syncBtn = e.target.closest(".sync-rubric-btn");
      if (syncBtn) {
        const k = syncBtn.dataset.k;
        const q = state.ch.sectionB.find((item) => secBKey(item.number) === k);
        if (q) {
          const checks = state.progress.secBRubric[k] || [];
          state.progress.secBScores[k] = computeRubricTotal(q, checks);
          delete state.progress.secBManual[k];
          Core.saveProgress(state.progress);
          renderQuestions();
        }
        return;
      }
      const gradeBtn = e.target.closest(".grade-pill");
      if (gradeBtn) {
        const k = gradeBtn.dataset.k;
        state.progress.secBScores[k] = Number(gradeBtn.dataset.score);
        state.progress.secBManual[k] = true;
        Core.saveProgress(state.progress);
        renderQuestions();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-btn");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.secBFlags[k] = !state.progress.secBFlags[k];
        Core.saveProgress(state.progress);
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
      delete state.progress.secBManual[k];
      state.progress.secBScores[k] = computeRubricTotal(q, checks);
      Core.saveProgress(state.progress);
      renderQuestions();
    });

    host.addEventListener("input", (e) => {
      const ta = e.target.closest(".scratchpad");
      if (ta) {
        const k = ta.dataset.k;
        state.progress.secBNotes[k] = ta.value;
        Core.saveProgress(state.progress);
        const words = ta.value.trim() ? ta.value.trim().split(/\s+/).length : 0;
        const metaEl = host.querySelector(`.scratchpad-meta[data-meta="${k}"]`);
        if (metaEl) {
          metaEl.textContent = `${words} word${words === 1 ? "" : "s"} drafted · target ~${metaEl.dataset.min}–${metaEl.dataset.max} words`;
        }
      }
    });

    document.getElementById("secBCompleteCard").addEventListener("click", (e) => {
      if (e.target.closest("#retryWeakBBtn")) {
        document.getElementById("statusFilter").value = "weak";
        state.index = 0;
        state.finished = false;
        rebuildSnapshot();
        renderQuestions();
      }
    });
  }

  if (window.IML302_SECTION_B) {
    init(window.IML302_SECTION_B);
  }
})();
