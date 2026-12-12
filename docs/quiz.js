(() => {
  const Core = window.IML302Core;

  const state = {
    ch: null,
    index: 0,
    finished: false,
    listMode: false,
    order: null,
    optionSalt: 0,
    snapshotNumbers: [],
    drill: null, // { label, numbers, answers: {}, optionSalt }
    timer: { seconds: 0, running: false, intervalId: null },
    progress: Core.loadProgress(),
  };

  function mcqKey(qNum) {
    return Core.mcqKey(state.ch.chapter, qNum);
  }

  function saveQuizPosition() {
    if (!state.ch || state.drill) return;
    state.progress.positions[`ch_${state.ch.chapter}`] = {
      index: state.index,
      finished: state.finished,
      listMode: state.listMode,
      order: state.order,
      optionSalt: state.optionSalt,
      topic: document.getElementById("topicFilter").value,
      status: document.getElementById("statusFilter").value,
      search: document.getElementById("searchInput").value,
    };
    Core.saveProgress(state.progress);
  }

  function restoreQuizPosition() {
    const saved = state.progress.positions && state.progress.positions[`ch_${state.ch.chapter}`];
    if (!saved || typeof saved !== "object") return;
    if (Array.isArray(saved.order) && saved.order.length === state.ch.sectionA.length) {
      state.order = saved.order;
    }
    if (typeof saved.optionSalt === "number") state.optionSalt = saved.optionSalt;
    if (typeof saved.listMode === "boolean") {
      state.listMode = saved.listMode;
      document.getElementById("listModeChk").checked = saved.listMode;
    }
    if (saved.topic && state.ch.topics.includes(saved.topic)) {
      document.getElementById("topicFilter").value = saved.topic;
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

  function getOrderedMcqs() {
    let list = state.ch.sectionA.slice();
    if (state.order && state.order.length === list.length) {
      const map = new Map(list.map((q) => [q.number, q]));
      list = state.order.map((n) => map.get(n)).filter(Boolean);
    }
    return list;
  }

  function rebuildSnapshot() {
    if (state.drill) {
      state.snapshotNumbers = state.drill.numbers.slice();
      return;
    }
    const topicVal = document.getElementById("topicFilter").value;
    const statusVal = document.getElementById("statusFilter").value;
    const query = document.getElementById("searchInput").value.trim().toLowerCase();

    const filtered = getOrderedMcqs().filter((q) => {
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

    state.snapshotNumbers = filtered.map((q) => q.number);
  }

  function getActiveMcqs() {
    const map = new Map(state.ch.sectionA.map((q) => [q.number, q]));
    return state.snapshotNumbers.map((n) => map.get(n)).filter(Boolean);
  }

  function getAnswerFor(k) {
    return state.drill ? state.drill.answers[k] : state.progress.mcqAnswers[k];
  }

  function setAnswerFor(q, canonLetter) {
    const k = mcqKey(q.number);
    const isCorrect = canonLetter === q.answer;
    if (state.drill) {
      state.drill.answers[k] = canonLetter;
    }
    if (state.progress.mcqFirstCorrect[k] === undefined) {
      state.progress.mcqFirstCorrect[k] = isCorrect;
    }
    state.progress.mcqAnswers[k] = canonLetter;
    Core.recordSrsResult(state.progress, k, isCorrect);
    Core.saveProgress(state.progress);
  }

  function clearAnswerFor(k) {
    if (state.drill) {
      delete state.drill.answers[k];
    } else {
      delete state.progress.mcqAnswers[k];
      Core.saveProgress(state.progress);
    }
  }

  function renderDrillBanner() {
    const banner = document.getElementById("drillBanner");
    if (!banner) return;
    if (!state.drill) {
      banner.classList.add("hidden");
      banner.innerHTML = "";
      return;
    }
    banner.classList.remove("hidden");
    banner.innerHTML = `
      <div>
        <strong>${Core.escapeHtml(state.drill.label)}</strong> · ${state.drill.numbers.length} question${state.drill.numbers.length === 1 ? "" : "s"} (fresh attempt)
      </div>
      <button id="exitDrillBtn" class="btn btn-sm btn-secondary" type="button">Exit Drill</button>
    `;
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
    const wrongNumbers = [];

    for (const q of list) {
      const ans = getAnswerFor(mcqKey(q.number));
      if (ans) {
        answered += 1;
        if (ans === q.answer) correct += 1;
        else {
          wrong += 1;
          wrongNumbers.push(q.number);
        }
      }
    }

    const pct = list.length ? Math.round((correct / list.length) * 100) : 0;
    const nextCh = state.ch.chapter < 7 ? state.ch.chapter + 1 : null;

    card.innerHTML = `
      <h3><span class="mif-trophy"></span> ${state.drill ? "Drill Complete!" : `Chapter ${state.ch.chapter} Quiz Complete!`}</h3>
      <p class="muted">${Core.escapeHtml(state.ch.title)} · ${answered} of ${list.length} answered</p>
      <div class="quiz-score-big">${correct} / ${list.length} (${pct}%)</div>
      <p class="muted">${correct} correct · ${wrong} not correct</p>
      <div class="quiz-complete-actions">
        ${wrong > 0 ? `<button id="retryWrongBtn" class="btn btn-primary" data-wrong="${wrongNumbers.join(",")}" type="button"><span class="mif-loop2"></span> Practice ${wrong} Wrong Question${wrong > 1 ? "s" : ""} Only</button>` : ""}
        <button id="restartQuizBtn" class="btn btn-secondary" type="button"><span class="mif-refresh"></span> ${state.drill ? "Re-run Drill" : `Restart Chapter ${state.ch.chapter}`}</button>
        ${state.drill ? `<button id="backNormalBtn" class="btn btn-ghost" type="button"><span class="mif-arrow-left"></span> Back to Chapter ${state.ch.chapter}</button>` : ""}
        ${!state.drill && nextCh ? `<a class="btn btn-secondary" href="chapter-${nextCh}.html">Next: Chapter ${nextCh} Quiz <span class="mif-chevron-right"></span></a>` : ""}
        <a class="btn btn-ghost" href="index.html"><span class="mif-home"></span> All Chapters Hub</a>
      </div>
    `;
  }

  function renderQuestions() {
    const list = getActiveMcqs();
    const host = document.getElementById("mcqList");
    const nav = document.getElementById("focusNav");
    const completeEl = document.getElementById("quizCompleteCard");

    renderStats();
    renderDrillBanner();

    if (!list.length) {
      nav.classList.add("hidden");
      completeEl.classList.add("hidden");
      host.innerHTML = `<div class="empty-state">No questions match your current filter. Try resetting filters or restarting the quiz.</div>`;
      saveQuizPosition();
      return;
    }

    if (!state.listMode && state.finished) {
      nav.classList.add("hidden");
      host.innerHTML = "";
      completeEl.classList.remove("hidden");
      renderQuizComplete(list);
      saveQuizPosition();
      return;
    }
    completeEl.classList.add("hidden");

    let visible = list;
    if (!state.listMode) {
      if (state.index >= list.length) state.index = list.length - 1;
      if (state.index < 0) state.index = 0;
      visible = [list[state.index]];
      nav.classList.remove("hidden");

      const answeredInList = list.filter((q) => !!getAnswerFor(mcqKey(q.number))).length;
      const pct = Math.round(((state.index + 1) / list.length) * 100);
      document.getElementById("focusCounter").textContent = `Question ${state.index + 1} of ${list.length} (${answeredInList} answered)`;
      document.getElementById("quizProgressBar").style.width = `${pct}%`;
      document.getElementById("prevBtn").disabled = state.index === 0;
      document.getElementById("nextBtn").innerHTML = state.index === list.length - 1
        ? `Finish Quiz <span class="mif-chevron-right"></span>`
        : `Next Question <span class="mif-chevron-right"></span>`;
    } else {
      nav.classList.add("hidden");
    }

    saveQuizPosition();

    const salt = state.drill ? state.drill.optionSalt : state.optionSalt;
    const activeSpeakId = Core.tts.getActiveId();

    host.innerHTML = visible
      .map((q) => {
        const k = mcqKey(q.number);
        const userCanon = getAnswerFor(k);
        const flagged = !!state.progress.mcqFlags[k];
        const isGraded = !!userCanon;
        const isCorrect = isGraded && userCanon === q.answer;
        const isWrong = isGraded && userCanon !== q.answer;
        const mapping = Core.getOptionMapping(k, salt);
        const userDisp = userCanon ? mapping.canonToDisplay[userCanon] : null;
        const correctDisp = mapping.canonToDisplay[q.answer];
        const speakQId = `mcq_${k}`;
        const speakEId = `expl_${k}`;
        const isSpeakingQ = activeSpeakId === speakQId;
        const isSpeakingE = activeSpeakId === speakEId;

        const optionsHtml = mapping.letters
          .map((dispLetter) => {
            const canonLetter = mapping.displayToCanon[dispLetter];
            let cls = "opt-btn";
            if (isGraded) {
              if (canonLetter === q.answer) cls += " correct";
              else if (canonLetter === userCanon) cls += " wrong";
            }
            const pressed = userCanon === canonLetter ? "true" : "false";
            const disabledAttr = isGraded ? "disabled" : "";
            return `
              <button class="${cls}" data-k="${k}" data-q="${q.number}" data-opt="${canonLetter}" data-disp="${dispLetter}" aria-pressed="${pressed}" ${disabledAttr} type="button">
                <span class="opt-key">${dispLetter}</span>
                <span>${Core.formatInlineMarkdown(q.options[canonLetter])}</span>
              </button>`;
          })
          .join("");

        let feedbackHtml = "";
        if (isGraded) {
          const explText = q.explanation
            ? Core.formatInlineMarkdown(q.explanation)
            : Core.formatInlineMarkdown(q.options[q.answer]);
          if (isCorrect) {
            feedbackHtml = `
              <div class="feedback-banner correct" aria-live="polite">
                <div class="feedback-verdict">
                  <span><span class="mif-checkmark"></span> Correct! (${correctDisp})</span>
                  <button class="flag-btn speak-btn speak-expl-btn ${isSpeakingE ? "speaking" : ""}" data-speak-id="${speakEId}" data-q="${q.number}" type="button" style="float:right;">
                    <span class="${isSpeakingE ? "mif-stop" : "mif-volume-medium"}"></span> ${isSpeakingE ? "Stop" : "Listen"}
                  </button>
                </div>
                <div class="feedback-expl"><strong>Explanation:</strong> ${explText}</div>
              </div>`;
          } else {
            const wrongReason =
              q.wrongExplanations && q.wrongExplanations[userCanon]
                ? `<div class="feedback-wrong-reason"><strong>Why ${userDisp} is wrong:</strong> ${Core.formatInlineMarkdown(q.wrongExplanations[userCanon])}</div>`
                : "";
            feedbackHtml = `
              <div class="feedback-banner wrong" aria-live="polite">
                <div class="feedback-verdict">
                  <span><span class="mif-cross"></span> Not Correct — You selected ${userDisp}.</span>
                  <button class="flag-btn speak-btn speak-expl-btn ${isSpeakingE ? "speaking" : ""}" data-speak-id="${speakEId}" data-q="${q.number}" type="button" style="float:right;">
                    <span class="${isSpeakingE ? "mif-stop" : "mif-volume-medium"}"></span> ${isSpeakingE ? "Stop" : "Listen"}
                  </button>
                </div>
                ${wrongReason}
                <div class="feedback-correct-line">Correct Answer: <strong>${correctDisp})</strong> ${Core.formatInlineMarkdown(q.options[q.answer])}</div>
                <div class="feedback-expl"><strong>Why ${correctDisp} is correct:</strong> ${explText} <a href="notes.html#ch-${state.ch.chapter}"><span class="mif-open-book"></span> Review Ch ${state.ch.chapter} notes</a></div>
              </div>`;
          }
        }

        const footerHtml = !state.listMode
          ? `<div class="quiz-card-footer">
              <span class="quiz-hint">Shortcuts: A–D / 1–4 answer · V read · F flag · R retry · Enter / → next</span>
              <button class="btn btn-sm btn-primary card-next-btn" type="button">
                ${state.index === list.length - 1 ? `Finish &amp; See Results <span class="mif-chevron-right"></span>` : `Next Question <span class="mif-chevron-right"></span>`}
              </button>
            </div>`
          : "";

        return `
          <article class="q-card ${isCorrect ? "is-correct" : ""} ${isWrong ? "is-wrong" : ""}">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">Question ${q.number}</span>
                <span class="q-topic">${Core.escapeHtml(q.topic)}</span>
                <span class="q-topic">1 Mark</span>
              </div>
              <div class="q-actions">
                <button class="flag-btn speak-btn speak-q-btn ${isSpeakingQ ? "speaking" : ""}" data-speak-id="${speakQId}" data-q="${q.number}" type="button" title="Read question aloud (V)">
                  <span class="${isSpeakingQ ? "mif-stop" : "mif-volume-high"}"></span> ${isSpeakingQ ? "Stop" : "Read"}
                </button>
                ${userCanon ? `<button class="flag-btn clear-mcq-btn" data-k="${k}" type="button"><span class="mif-loop2"></span> Retry</button>` : ""}
                <button class="flag-btn toggle-flag-btn ${flagged ? "flagged" : ""}" data-k="${k}" aria-pressed="${flagged ? "true" : "false"}" type="button">
                  <span class="${flagged ? "mif-star-full" : "mif-star-empty"}"></span> ${flagged ? "Flagged" : "Flag"}
                </button>
              </div>
            </div>
            <div class="q-stem">${Core.formatBlockMarkdown(q.question)}</div>
            <div class="options-grid">${optionsHtml}</div>
            ${feedbackHtml}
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

  function speakQuestion(q) {
    if (!q) return;
    const k = mcqKey(q.number);
    const salt = state.drill ? state.drill.optionSalt : state.optionSalt;
    const mapping = Core.getOptionMapping(k, salt);
    const text = Core.buildMcqSpeechText(q, mapping, `Question ${q.number}`);
    Core.tts.toggle(`mcq_${k}`, text, state.progress.tts);
  }

  function speakExplanation(q) {
    if (!q) return;
    const k = mcqKey(q.number);
    const userCanon = getAnswerFor(k);
    const salt = state.drill ? state.drill.optionSalt : state.optionSalt;
    const mapping = Core.getOptionMapping(k, salt);
    const correctDisp = mapping.canonToDisplay[q.answer];
    const parts = [];
    if (userCanon === q.answer) {
      parts.push(`Correct! Option ${correctDisp}.`);
    } else if (userCanon) {
      const userDisp = mapping.canonToDisplay[userCanon];
      parts.push(`Not correct. You selected ${userDisp}.`);
      if (q.wrongExplanations && q.wrongExplanations[userCanon]) {
        parts.push(q.wrongExplanations[userCanon]);
      }
      parts.push(`The correct answer is ${correctDisp}: ${q.options[q.answer]}.`);
    }
    if (q.explanation) parts.push(q.explanation);
    Core.tts.toggle(`expl_${k}`, parts.join(" "), state.progress.tts);
  }

  function syncSpeakButtons(activeId) {
    document.querySelectorAll(".speak-btn").forEach((btn) => {
      const isMe = activeId && btn.dataset.speakId === activeId;
      btn.classList.toggle("speaking", !!isMe);
      const isExpl = btn.classList.contains("speak-expl-btn");
      btn.innerHTML = isMe
        ? `<span class="mif-stop"></span> Stop`
        : `<span class="${isExpl ? "mif-volume-medium" : "mif-volume-high"}"></span> ${isExpl ? "Listen" : "Read"}`;
    });
  }

  function maybeAutoRead() {
    Core.tts.stop();
    if (!state.progress.tts.autoRead || state.listMode || state.finished) return;
    const q = getActiveMcqs()[state.index];
    if (q) speakQuestion(q);
  }

  function advanceQuiz() {
    const list = getActiveMcqs();
    if (state.index >= list.length - 1) {
      state.finished = true;
    } else {
      state.index += 1;
    }
    renderQuestions();
    maybeAutoRead();
  }

  function startDrill(label, numbers) {
    if (!numbers.length) return;
    state.drill = {
      label,
      numbers: numbers.slice(),
      answers: {},
      optionSalt: state.optionSalt + 1,
    };
    state.index = 0;
    state.finished = false;
    rebuildSnapshot();
    renderQuestions();
  }

  function exitDrill() {
    state.drill = null;
    state.index = 0;
    state.finished = false;
    rebuildSnapshot();
    renderQuestions();
  }

  function init(chData) {
    state.ch = chData;
    Core.applyTheme(state.progress, state.progress.theme || "light");
    Core.registerServiceWorker();
    Core.tts.subscribe(syncSpeakButtons);

    const autoChk = document.getElementById("autoReadChk");
    const rateSel = document.getElementById("ttsRateSelect");
    const voiceSel = document.getElementById("ttsVoiceSelect");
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
    if (voiceSel) {
      const loadVoices = () => Core.tts.populateSelect(voiceSel, state.progress.tts.voiceURI);
      loadVoices();
      if (Core.tts.isSupported() && window.speechSynthesis.onvoiceschanged !== undefined) {
        window.speechSynthesis.onvoiceschanged = loadVoices;
      }
      voiceSel.addEventListener("change", (e) => {
        state.progress.tts.voiceURI = e.target.value;
        Core.saveProgress(state.progress);
      });
    }

    const topicSel = document.getElementById("topicFilter");
    topicSel.innerHTML =
      `<option value="all">All Topics (${chData.topics.length})</option>` +
      chData.topics.map((t) => `<option value="${Core.escapeHtml(t)}">${Core.escapeHtml(t)}</option>`).join("");

    restoreQuizPosition();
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
      state.drill = null;
      state.index = 0;
      state.finished = false;
      rebuildSnapshot();
      renderQuestions();
    };

    document.getElementById("topicFilter").addEventListener("change", onFilterChange);
    document.getElementById("statusFilter").addEventListener("change", onFilterChange);
    document.getElementById("searchInput").addEventListener("input", onFilterChange);

    document.getElementById("listModeChk").addEventListener("change", (e) => {
      state.listMode = e.target.checked;
      state.finished = false;
      renderQuestions();
    });

    document.getElementById("shuffleBtn").addEventListener("click", () => {
      state.order = Core.shuffleArray(state.ch.sectionA.map((q) => q.number));
      state.optionSalt += 1;
      if (state.drill) {
        state.drill.numbers = Core.shuffleArray(state.drill.numbers);
        state.drill.optionSalt += 1;
      }
      state.index = 0;
      state.finished = false;
      rebuildSnapshot();
      renderQuestions();
    });

    document.getElementById("resetBtn").addEventListener("click", () => {
      if (!confirm(`Reset all saved answers for Chapter ${state.ch.chapter}?`)) return;
      for (const q of state.ch.sectionA) {
        delete state.progress.mcqAnswers[mcqKey(q.number)];
      }
      state.drill = null;
      state.order = null;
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

    document.getElementById("nextBtn").addEventListener("click", advanceQuiz);

    const drillBanner = document.getElementById("drillBanner");
    if (drillBanner) {
      drillBanner.addEventListener("click", (e) => {
        if (e.target.closest("#exitDrillBtn")) exitDrill();
      });
    }

    document.getElementById("mcqList").addEventListener("click", (e) => {
      const speakQBtn = e.target.closest(".speak-q-btn");
      if (speakQBtn) {
        const q = state.ch.sectionA.find((item) => item.number === Number(speakQBtn.dataset.q));
        speakQuestion(q);
        return;
      }
      const speakExplBtn = e.target.closest(".speak-expl-btn");
      if (speakExplBtn) {
        const q = state.ch.sectionA.find((item) => item.number === Number(speakExplBtn.dataset.q));
        speakExplanation(q);
        return;
      }
      if (e.target.closest(".card-next-btn")) {
        advanceQuiz();
        return;
      }
      const optBtn = e.target.closest(".opt-btn");
      if (optBtn && !optBtn.disabled) {
        const qNum = Number(optBtn.dataset.q);
        const q = state.ch.sectionA.find((item) => item.number === qNum);
        if (q) {
          setAnswerFor(q, optBtn.dataset.opt);
          renderQuestions();
        }
        return;
      }
      const clearBtn = e.target.closest(".clear-mcq-btn");
      if (clearBtn) {
        clearAnswerFor(clearBtn.dataset.k);
        renderQuestions();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-btn");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.mcqFlags[k] = !state.progress.mcqFlags[k];
        Core.saveProgress(state.progress);
        renderQuestions();
      }
    });

    document.getElementById("quizCompleteCard").addEventListener("click", (e) => {
      const retryBtn = e.target.closest("#retryWrongBtn");
      if (retryBtn) {
        const nums = retryBtn.dataset.wrong
          .split(",")
          .map((n) => Number(n))
          .filter(Boolean);
        startDrill("Wrong Questions Drill", nums);
      } else if (e.target.closest("#restartQuizBtn")) {
        if (state.drill) {
          state.drill.answers = {};
          state.drill.optionSalt += 1;
          state.index = 0;
          state.finished = false;
          renderQuestions();
        } else {
          for (const q of state.ch.sectionA) {
            delete state.progress.mcqAnswers[mcqKey(q.number)];
          }
          document.getElementById("statusFilter").value = "all";
          state.index = 0;
          state.finished = false;
          Core.saveProgress(state.progress);
          rebuildSnapshot();
          renderQuestions();
        }
      } else if (e.target.closest("#backNormalBtn")) {
        exitDrill();
      }
    });

    document.addEventListener("keydown", (e) => {
      if (Core.isShortcutBlocked(e)) return;
      if (!state.listMode && !state.finished) {
        const keyMap = { "1": "A", "2": "B", "3": "C", "4": "D", a: "A", b: "B", c: "C", d: "D" };
        const dispLetter = keyMap[e.key.toLowerCase()];
        const list = getActiveMcqs();
        const q = list[state.index];
        if (!q) return;
        const k = mcqKey(q.number);

        if (dispLetter) {
          if (getAnswerFor(k)) return; // locked until Retry
          const salt = state.drill ? state.drill.optionSalt : state.optionSalt;
          const mapping = Core.getOptionMapping(k, salt);
          setAnswerFor(q, mapping.displayToCanon[dispLetter]);
          renderQuestions();
        } else if (e.key === "ArrowRight" || e.key === "Enter") {
          advanceQuiz();
        } else if (e.key === "ArrowLeft" && state.index > 0) {
          state.index -= 1;
          renderQuestions();
          maybeAutoRead();
        } else if (e.key.toLowerCase() === "v") {
          speakQuestion(q);
        } else if (e.key.toLowerCase() === "f") {
          state.progress.mcqFlags[k] = !state.progress.mcqFlags[k];
          Core.saveProgress(state.progress);
          renderQuestions();
        } else if (e.key.toLowerCase() === "r" && getAnswerFor(k)) {
          clearAnswerFor(k);
          renderQuestions();
        }
      }
    });
  }

  if (window.IML302_CHAPTER) {
    init(window.IML302_CHAPTER);
  }
})();
