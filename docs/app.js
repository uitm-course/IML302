(() => {
  const Core = window.IML302Core;

  const state = {
    data: null,
    mode: "chapter", // "chapter" | "all" | "mixer" | "sim"
    activeChapter: 1,
    activeTab: "secA", // "secA" | "secB" | "summary"
    instantMode: true,
    focusMode: true,
    focusIndexA: 0,
    quizFinished: false,
    optionSalt: 0,
    shuffledOrders: {}, // { scopeKey: [id...] }
    snapshotIdsA: [], // frozen MCQ ids for current filter/drill
    drillSession: null, // { label, ids, answers: {}, optionSalt }
    sessionAnswers: { all: {}, mixer: {}, sim: {} }, // fresh per-mode MCQ answers
    sessionSecB: {
      all: { notes: {}, scores: {}, rubric: {}, manual: {} },
      mixer: { notes: {}, scores: {}, rubric: {}, manual: {} },
      sim: { notes: {}, scores: {}, rubric: {}, manual: {} },
    },
    mixerConfig: {
      chapters: [1, 2, 3, 4, 5, 6, 7],
      mcqCount: 20,
      secBCount: 4,
      pool: "all",
    },
    simConfig: {
      chapters: [1, 2, 3, 4, 5, 6, 7],
      format: "20_4",
      minutes: 120,
    },
    simState: {
      active: false,
      submitted: false,
      startedAt: null,
      remainingSec: 0,
      totalSec: 0,
    },
    mixerPaper: null,
    allMcqsPaper: null,
    simPaper: null,
    revealedB: {},
    keywordCheckedB: {},
    examSubmittedA: {},
    timer: { seconds: 0, running: false, intervalId: null, countdown: false },
    progress: Core.loadProgress(),
  };

  function getScopeKey() {
    if (state.mode === "mixer") return "mixer";
    if (state.mode === "all") return "all_mcqs";
    if (state.mode === "sim") return "sim";
    return `ch_${state.activeChapter}`;
  }

  function isSessionMode() {
    return state.mode === "mixer" || state.mode === "all" || state.mode === "sim";
  }

  function getActivePaper() {
    if (state.mode === "mixer") return state.mixerPaper;
    if (state.mode === "all") return state.allMcqsPaper;
    if (state.mode === "sim") return state.simPaper;
    return state.data.chapters.find((c) => c.chapter === state.activeChapter);
  }

  function getMcqId(q, paper) {
    return `${q._ch || paper.chapter}:${q.number}`;
  }

  function getMcqKey(q, paper) {
    return Core.mcqKey(q._ch || paper.chapter, q.number);
  }

  function getSecBKey(q, paper) {
    return Core.secBKey(q._ch || paper.chapter, q.number);
  }

  function getMcqAnswer(k) {
    if (state.drillSession) return state.drillSession.answers[k];
    if (isSessionMode()) return state.sessionAnswers[state.mode][k];
    return state.progress.mcqAnswers[k];
  }

  function setMcqAnswer(q, paper, canonLetter) {
    const k = getMcqKey(q, paper);
    const isCorrect = canonLetter === q.answer;
    if (state.drillSession) {
      state.drillSession.answers[k] = canonLetter;
    } else if (isSessionMode()) {
      state.sessionAnswers[state.mode][k] = canonLetter;
    }
    if (state.mode !== "sim" || state.simState.submitted) {
      if (state.progress.mcqFirstCorrect[k] === undefined) {
        state.progress.mcqFirstCorrect[k] = isCorrect;
      }
      state.progress.mcqAnswers[k] = canonLetter;
      Core.recordSrsResult(state.progress, k, isCorrect);
      Core.saveProgress(state.progress);
    }
  }

  function clearMcqAnswer(k) {
    if (state.drillSession) {
      delete state.drillSession.answers[k];
    } else if (isSessionMode()) {
      delete state.sessionAnswers[state.mode][k];
    } else {
      delete state.progress.mcqAnswers[k];
      Core.saveProgress(state.progress);
    }
  }

  function getSecBStore() {
    if (state.mode === "sim" || state.mode === "mixer") {
      return state.sessionSecB[state.mode];
    }
    return {
      notes: state.progress.secBNotes,
      scores: state.progress.secBScores,
      rubric: state.progress.secBRubric,
      manual: state.progress.secBManual,
    };
  }

  function persistSecBStore(key, note, score, rubric, isManual) {
    const store = getSecBStore();
    if (note !== undefined) store.notes[key] = note;
    if (score !== undefined) store.scores[key] = score;
    if (rubric !== undefined) store.rubric[key] = rubric;
    if (isManual !== undefined) {
      if (isManual) store.manual[key] = true;
      else delete store.manual[key];
    }
    if (state.mode !== "sim" && state.mode !== "mixer") {
      Core.saveProgress(state.progress);
    } else if (state.mode === "mixer" || state.simState.submitted) {
      if (note !== undefined) state.progress.secBNotes[key] = note;
      if (score !== undefined) state.progress.secBScores[key] = score;
      if (rubric !== undefined) state.progress.secBRubric[key] = rubric;
      if (isManual !== undefined) {
        if (isManual) state.progress.secBManual[key] = true;
        else delete state.progress.secBManual[key];
      }
      Core.saveProgress(state.progress);
    }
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

  function buildChapterCheckboxes(hostId, clsName, selected) {
    const host = document.getElementById(hostId);
    if (!host) return;
    host.innerHTML = state.data.chapters
      .map(
        (ch) => `
      <label class="ch-check">
        <input type="checkbox" class="${clsName}" value="${ch.chapter}" ${
          selected.includes(ch.chapter) ? "checked" : ""
        } />
        <span>Ch ${ch.chapter}</span>
      </label>`
      )
      .join("");
  }

  function buildMixerPaper(resetSubmitted = true, customLabel = null, topicFilterSet = null) {
    const selected = state.mixerConfig.chapters;
    const pool = state.mixerConfig.pool;
    const nowMs = Date.now();
    let mcqPool = [];
    let secBPool = [];

    for (const ch of state.data.chapters) {
      if (!selected.includes(ch.chapter)) continue;
      for (const q of ch.sectionA) {
        if (topicFilterSet && !topicFilterSet.has(`Ch ${ch.chapter}: ${q.topic}`)) continue;
        const key = Core.mcqKey(ch.chapter, q.number);
        const userAns = state.progress.mcqAnswers[key];
        const flagged = !!state.progress.mcqFlags[key];
        const keep =
          pool === "all" ||
          (pool === "unanswered" && !userAns) ||
          (pool === "missed" && userAns && userAns !== q.answer) ||
          (pool === "due" && Core.isSrsDue(state.progress, key, q.answer, nowMs)) ||
          (pool === "flagged" && flagged);
        if (keep) {
          mcqPool.push({ ...q, _ch: ch.chapter, _key: key });
        }
      }
      for (const q of ch.sectionB) {
        const key = Core.secBKey(ch.chapter, q.number);
        const score = state.progress.secBScores[key];
        const flagged = !!state.progress.secBFlags[key];
        const keep =
          pool === "all" ||
          (pool === "unanswered" && score === undefined) ||
          (pool === "missed" && typeof score === "number" && !Core.isSecBMastered(score, q.marks)) ||
          (pool === "due" && typeof score === "number" && !Core.isSecBMastered(score, q.marks)) ||
          (pool === "flagged" && flagged);
        if (keep) {
          secBPool.push({ ...q, _ch: ch.chapter, _key: key });
        }
      }
    }

    mcqPool = Core.shuffleArray(mcqPool).slice(0, state.mixerConfig.mcqCount);
    secBPool = Core.shuffleArray(secBPool).slice(0, state.mixerConfig.secBCount);

    const topics = [];
    for (const q of mcqPool) {
      const t = `Ch ${q._ch}: ${q.topic}`;
      if (!topics.includes(t)) topics.push(t);
    }

    const secAMarks = mcqPool.length;
    const secBMarks = secBPool.reduce((sum, q) => sum + q.marks, 0);

    state.mixerPaper = {
      chapter: 0,
      title: customLabel || "Custom Mixed Mock Paper",
      shortTitle: "Mock Mixer",
      clo: selected.length ? `Ch ${selected.join(", ")}` : "None",
      sourceFile: "Generated across selected chapters (fresh attempt)",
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

    delete state.shuffledOrders.mixer;
    if (resetSubmitted) {
      state.examSubmittedA.mixer = false;
      state.sessionAnswers.mixer = {};
      state.sessionSecB.mixer = { notes: {}, scores: {}, rubric: {}, manual: {} };
      state.optionSalt += 1;
      state.focusIndexA = 0;
      state.quizFinished = false;
    }
  }

  function buildSimPaper(startRunning = false) {
    const [mcqStr, secBStr] = state.simConfig.format.split("_");
    const mcqTarget = Number(mcqStr);
    const secBTarget = Number(secBStr);
    const selected = state.simConfig.chapters;

    let mcqPool = [];
    let secBPool = [];
    for (const ch of state.data.chapters) {
      if (!selected.includes(ch.chapter)) continue;
      for (const q of ch.sectionA) mcqPool.push({ ...q, _ch: ch.chapter });
      for (const q of ch.sectionB) secBPool.push({ ...q, _ch: ch.chapter });
    }

    mcqPool = Core.shuffleArray(mcqPool).slice(0, mcqTarget);
    secBPool = Core.shuffleArray(secBPool).slice(0, secBTarget);

    const topics = [];
    for (const q of mcqPool) {
      const t = `Ch ${q._ch}: ${q.topic}`;
      if (!topics.includes(t)) topics.push(t);
    }

    const secAMarks = mcqPool.length;
    const secBMarks = secBPool.reduce((sum, q) => sum + q.marks, 0);

    state.simPaper = {
      chapter: 0,
      title: `Timed Exam Simulation (${mcqPool.length} MCQ + ${secBPool.length} Sec B)`,
      shortTitle: "Exam Sim",
      clo: selected.length ? `Ch ${selected.join(", ")}` : "None",
      sourceFile: "Timed Final Test Simulation",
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

    delete state.shuffledOrders.sim;
    state.sessionAnswers.sim = {};
    state.sessionSecB.sim = { notes: {}, scores: {}, rubric: {}, manual: {} };
    state.examSubmittedA.sim = false;
    state.revealedB = {};
    state.optionSalt += 1;
    state.focusIndexA = 0;
    state.quizFinished = false;

    if (startRunning) {
      const totalSec = state.simConfig.minutes * 60;
      state.simState = {
        active: true,
        submitted: false,
        startedAt: Date.now(),
        remainingSec: totalSec,
        totalSec,
      };
      state.instantMode = false;
      document.getElementById("instantModeChk").checked = false;
      document.getElementById("instantModeChk").disabled = true;
      startCountdownTimer();
    } else {
      state.simState = { active: false, submitted: false, startedAt: null, remainingSec: 0, totalSec: 0 };
      document.getElementById("instantModeChk").disabled = false;
    }
  }

  function stopTimer() {
    if (state.timer.intervalId) {
      clearInterval(state.timer.intervalId);
      state.timer.intervalId = null;
    }
    state.timer.running = false;
  }

  function updateTimerUI() {
    const box = document.getElementById("timerBox");
    const displayVal = state.timer.countdown ? state.simState.remainingSec : state.timer.seconds;
    document.getElementById("timerDisplay").textContent = Core.formatSeconds(displayVal);
    document.getElementById("timerToggleBtn").innerHTML = state.timer.running
      ? `<span class="mif-pause"></span> Pause`
      : `<span class="mif-play"></span> Start`;
    box.classList.toggle("timer-warn", state.timer.countdown && state.simState.active && state.simState.remainingSec <= 300);
  }

  function startCountdownTimer() {
    stopTimer();
    state.timer.countdown = true;
    state.timer.running = true;
    state.timer.intervalId = setInterval(() => {
      if (state.simState.remainingSec > 0) {
        state.simState.remainingSec -= 1;
        updateTimerUI();
      }
      if (state.simState.remainingSec <= 0) {
        submitSimExam(true);
      }
    }, 1000);
    updateTimerUI();
  }

  function submitSimExam(autoExpired = false) {
    if (!state.simPaper || state.simState.submitted) return;
    stopTimer();
    state.simState.active = false;
    state.simState.submitted = true;
    state.examSubmittedA.sim = true;
    document.getElementById("instantModeChk").disabled = false;

    const paper = state.simPaper;
    let scoreA = 0;
    for (const q of paper.sectionA) {
      const k = getMcqKey(q, paper);
      const ans = state.sessionAnswers.sim[k];
      if (ans) {
        const isCorrect = ans === q.answer;
        if (isCorrect) scoreA += 1;
        if (state.progress.mcqFirstCorrect[k] === undefined) {
          state.progress.mcqFirstCorrect[k] = isCorrect;
        }
        state.progress.mcqAnswers[k] = ans;
        Core.recordSrsResult(state.progress, k, isCorrect);
      }
    }

    let scoreB = 0;
    const storeB = state.sessionSecB.sim;
    for (const q of paper.sectionB) {
      const k = getSecBKey(q, paper);
      if (typeof storeB.scores[k] === "number") {
        scoreB += storeB.scores[k];
        state.progress.secBScores[k] = storeB.scores[k];
      }
      if (storeB.notes[k]) state.progress.secBNotes[k] = storeB.notes[k];
      if (storeB.rubric[k]) state.progress.secBRubric[k] = storeB.rubric[k];
      state.revealedB[k] = true;
    }

    const elapsedSec = Math.max(1, state.simState.totalSec - state.simState.remainingSec);
    state.progress.examHistory.unshift({
      date: new Date().toISOString(),
      format: `${paper.stats.mcqCount} MCQ + ${paper.stats.secBCount} Sec B`,
      scoreA,
      totalA: paper.stats.secAMarks,
      scoreB,
      totalB: paper.stats.secBMarks,
      elapsedSec,
      autoExpired,
    });
    state.progress.examHistory = state.progress.examHistory.slice(0, 20);
    Core.saveProgress(state.progress);

    renderSimPanel();
    renderAll();
  }

  function renderSimPanel() {
    const statusEl = document.getElementById("simStatusText");
    const startBtn = document.getElementById("startSimBtn");
    const submitBtn = document.getElementById("submitSimBtn");
    if (state.simState.active) {
      statusEl.textContent = "Exam in progress — feedback locked until submit";
      startBtn.textContent = "Restart New Exam";
      submitBtn.classList.remove("hidden");
    } else if (state.simState.submitted) {
      statusEl.textContent = "Exam submitted — review explanations & reveal Section B guides";
      startBtn.textContent = "Start New Exam";
      submitBtn.classList.add("hidden");
    } else {
      statusEl.textContent = "Ready to start";
      startBtn.textContent = "Start Timed Exam";
      submitBtn.classList.add("hidden");
    }

    const histBox = document.getElementById("simHistoryBox");
    const hist = state.progress.examHistory || [];
    if (!hist.length) {
      histBox.innerHTML = "";
      return;
    }
    histBox.innerHTML = `
      <div class="section-label" style="padding:8px 0 2px;">Recent Timed Exam Attempts</div>
      ${hist
        .slice(0, 5)
        .map((h) => {
          const dt = new Date(h.date).toLocaleString();
          const totalEarned = h.scoreA + h.scoreB;
          const totalPossible = h.totalA + h.totalB;
          const pct = totalPossible ? Math.round((totalEarned / totalPossible) * 100) : 0;
          return `
            <div class="sim-history-item">
              <span><strong>${Core.escapeHtml(h.format)}</strong> · <span class="muted">${Core.escapeHtml(dt)}</span></span>
              <span>Sec A: <strong>${h.scoreA}/${h.totalA}</strong> · Sec B: <strong>${h.scoreB}/${h.totalB}</strong> · <strong>${pct}%</strong> (${Core.formatSeconds(h.elapsedSec)})</span>
            </div>`;
        })
        .join("")}
    `;
  }

  function computeChapterStats(ch) {
    let mcqCorrect = 0;
    let mcqAnswered = 0;
    let flagged = 0;

    for (const q of ch.sectionA) {
      const k = Core.mcqKey(ch.chapter, q.number);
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
      const k = Core.secBKey(ch.chapter, q.number);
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

    return { mcqCorrect, mcqAnswered, secBScore, secBGraded, flagged, totalEarned, totalPossible, pct };
  }

  function renderSidebar() {
    const nav = document.getElementById("chapterNav");
    let globalEarned = 0;
    const globalTotal = state.data.summary.totalMarks;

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
            <div class="chapter-item-title">${Core.escapeHtml(ch.shortTitle)}</div>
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

  function getOrderedMcqs(paper) {
    const scopeKey = getScopeKey();
    const order = state.shuffledOrders[scopeKey];
    let list = paper.sectionA.slice();
    if (order && order.length === list.length) {
      const map = new Map(list.map((q) => [getMcqId(q, paper), q]));
      list = order.map((id) => map.get(id)).filter(Boolean);
    }
    return list;
  }

  function rebuildSnapshotA() {
    const paper = getActivePaper();
    if (!paper) {
      state.snapshotIdsA = [];
      return;
    }
    if (state.drillSession) {
      state.snapshotIdsA = state.drillSession.ids.slice();
      return;
    }
    const topicVal = document.getElementById("topicFilterA").value;
    const statusVal = document.getElementById("statusFilterA").value;
    const query = document.getElementById("searchA").value.trim().toLowerCase();
    const multiChapter = isSessionMode();

    const filtered = getOrderedMcqs(paper).filter((q) => {
      const chNum = q._ch || paper.chapter;
      const k = Core.mcqKey(chNum, q.number);
      const ans = getMcqAnswer(k);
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

    state.snapshotIdsA = filtered.map((q) => getMcqId(q, paper));
  }

  function getActiveMcqsA() {
    const paper = getActivePaper();
    if (!paper) return [];
    const map = new Map(paper.sectionA.map((q) => [getMcqId(q, paper), q]));
    return state.snapshotIdsA.map((id) => map.get(id)).filter(Boolean);
  }

  function renderSessionBanner() {
    const banner = document.getElementById("sessionBanner");
    if (state.drillSession) {
      banner.classList.remove("hidden");
      banner.innerHTML = `
        <div><strong>${Core.escapeHtml(state.drillSession.label)}</strong> · ${state.drillSession.ids.length} question${state.drillSession.ids.length === 1 ? "" : "s"} (fresh attempt)</div>
        <button id="exitDrillSessionBtn" class="btn btn-sm btn-secondary" type="button">Exit Drill</button>
      `;
    } else if (state.mode === "mixer" || state.mode === "all") {
      banner.classList.remove("hidden");
      banner.innerHTML = `
        <div><strong>Fresh Session Mode:</strong> Answers here start clean so you can simulate a real test without old answers showing.</div>
        <button id="clearSessionBtn" class="btn btn-sm btn-secondary" type="button">Clear Session Answers</button>
      `;
    } else {
      banner.classList.add("hidden");
      banner.innerHTML = "";
    }
  }

  function renderHeaderAndScoreboard() {
    const paper = getActivePaper();
    const isMixer = state.mode === "mixer";
    const isAll = state.mode === "all";
    const isSim = state.mode === "sim";

    document.getElementById("mixerPanel").classList.toggle("hidden", !isMixer);
    document.getElementById("simPanel").classList.toggle("hidden", !isSim);

    document.getElementById("heroChapterPill").textContent = isMixer
      ? "Mock Mixer"
      : isAll
      ? "All Chapters (1–7)"
      : isSim
      ? "Timed Exam Sim"
      : `Chapter ${paper.chapter}`;
    document.getElementById("heroCloPill").textContent = paper.clo;
    document.getElementById("heroMarksPill").textContent = `${paper.stats.totalMarks} Marks`;
    document.getElementById("heroTitle").textContent = paper.title;
    document.getElementById("mobileSubtitle").textContent = isMixer
      ? "Custom Mock"
      : isAll
      ? "All 385 MCQs"
      : isSim
      ? "Exam Sim"
      : `Chapter ${paper.chapter}`;
    document.getElementById("tabCountA").textContent = paper.stats.mcqCount;
    document.getElementById("tabCountB").textContent = paper.stats.secBCount;
    document.getElementById("sourceFileName").textContent = paper.sourceFile;

    const notesLink = document.getElementById("openNotesLink");
    if (notesLink) {
      notesLink.href = state.mode === "chapter" ? `notes.html#ch-${paper.chapter}` : "notes.html";
    }

    let mcqCorrect = 0;
    let mcqAnswered = 0;
    let secBScore = 0;
    let secBGraded = 0;
    let flagged = 0;
    const scopeKey = getScopeKey();
    const showGradedA = state.instantMode || !!state.examSubmittedA[scopeKey];

    for (const q of paper.sectionA) {
      const k = getMcqKey(q, paper);
      const ans = getMcqAnswer(k);
      if (ans) {
        mcqAnswered += 1;
        if (ans === q.answer) mcqCorrect += 1;
      }
      if (state.progress.mcqFlags[k]) flagged += 1;
    }

    const secBStore = getSecBStore();
    for (const q of paper.sectionB) {
      const k = getSecBKey(q, paper);
      const sc = secBStore.scores[k];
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

    const topicSelect = document.getElementById("topicFilterA");
    const prevTopic = topicSelect.value;
    topicSelect.innerHTML =
      `<option value="all">All Topics (${paper.topics.length})</option>` +
      paper.topics.map((t) => `<option value="${Core.escapeHtml(t)}">${Core.escapeHtml(t)}</option>`).join("");
    topicSelect.value = paper.topics.includes(prevTopic) ? prevTopic : "all";

    document.getElementById("submitAllABtn").classList.toggle("hidden", state.instantMode);
    document.getElementById("submitAllABtn").innerHTML = state.examSubmittedA[scopeKey]
      ? `<span class="mif-checkmark"></span> Graded (Re-grade)`
      : `<span class="mif-checkmark"></span> Grade Section A`;
  }

  function renderQuizCompleteCard(paper, list) {
    const completeEl = document.getElementById("quizCompleteCard");
    let answered = 0;
    let correct = 0;
    let wrong = 0;
    const wrongIds = [];

    for (const q of list) {
      const k = getMcqKey(q, paper);
      const ans = getMcqAnswer(k);
      if (ans) {
        answered += 1;
        if (ans === q.answer) correct += 1;
        else {
          wrong += 1;
          wrongIds.push(getMcqId(q, paper));
        }
      }
    }

    const pct = list.length ? Math.round((correct / list.length) * 100) : 0;
    const nextCh = state.mode === "chapter" && !state.drillSession && state.activeChapter < 7 ? state.activeChapter + 1 : null;

    completeEl.innerHTML = `
      <h3><span class="mif-trophy"></span> ${state.drillSession ? "Drill Complete!" : "Quiz Complete!"}</h3>
      <p class="muted">${Core.escapeHtml(paper.title)} · ${answered} of ${list.length} answered</p>
      <div class="quiz-score-big">${correct} / ${list.length} (${pct}%)</div>
      <p class="muted">${correct} correct · ${wrong} not correct</p>
      <div class="quiz-complete-actions">
        ${wrong > 0 ? `<button id="retryWrongQuizBtn" class="btn btn-primary" data-wrong="${wrongIds.join(",")}" type="button"><span class="mif-loop2"></span> Practice ${wrong} Wrong Question${wrong > 1 ? "s" : ""} Only</button>` : ""}
        <button id="restartQuizBtn" class="btn btn-secondary" type="button"><span class="mif-refresh"></span> Restart Quiz</button>
        ${state.drillSession ? `<button id="exitDrillCardBtn" class="btn btn-ghost" type="button">Exit Drill</button>` : ""}
        ${nextCh ? `<button id="nextChapterQuizBtn" class="btn btn-secondary" data-next="${nextCh}" type="button">Go to Chapter ${nextCh} <span class="mif-chevron-right"></span></button>` : ""}
        <button id="reviewAllQuizBtn" class="btn btn-ghost" type="button">Back to Questions</button>
      </div>
    `;
  }

  function renderSectionA() {
    const paper = getActivePaper();
    const host = document.getElementById("mcqList");
    const focusNav = document.getElementById("focusNavA");
    const completeEl = document.getElementById("quizCompleteCard");
    const list = getActiveMcqsA();
    const scopeKey = getScopeKey();
    const revealGrades = state.instantMode || !!state.examSubmittedA[scopeKey];
    const multiChapter = isSessionMode();

    renderSessionBanner();

    if (!list.length) {
      focusNav.classList.add("hidden");
      completeEl.classList.add("hidden");
      host.innerHTML = `<div class="empty-state">No MCQs match your current filter. Try resetting filters or switching chapters.</div>`;
      saveStudyBankPosition();
      return;
    }

    if (state.focusMode && state.quizFinished) {
      focusNav.classList.add("hidden");
      host.innerHTML = "";
      completeEl.classList.remove("hidden");
      renderQuizCompleteCard(paper, list);
      saveStudyBankPosition();
      return;
    }
    completeEl.classList.add("hidden");

    let visibleList = list;
    if (state.focusMode) {
      if (state.focusIndexA >= list.length) state.focusIndexA = list.length - 1;
      if (state.focusIndexA < 0) state.focusIndexA = 0;
      visibleList = [list[state.focusIndexA]];
      focusNav.classList.remove("hidden");

      const answeredInList = list.filter((q) => !!getMcqAnswer(getMcqKey(q, paper))).length;
      const pct = Math.round(((state.focusIndexA + 1) / list.length) * 100);
      document.getElementById("focusCounterA").textContent = `Question ${state.focusIndexA + 1} of ${list.length} (${answeredInList} answered)`;
      document.getElementById("quizProgressBar").style.width = `${pct}%`;
      document.getElementById("prevMcqBtn").disabled = state.focusIndexA === 0;
      document.getElementById("nextMcqBtn").innerHTML = state.focusIndexA === list.length - 1
        ? `Finish Quiz <span class="mif-chevron-right"></span>`
        : `Next Question <span class="mif-chevron-right"></span>`;
    } else {
      focusNav.classList.add("hidden");
    }

    saveStudyBankPosition();

    const salt = state.drillSession ? state.drillSession.optionSalt : state.optionSalt;
    const activeSpeakId = Core.tts.getActiveId();

    host.innerHTML = visibleList
      .map((q) => {
        const chNum = q._ch || paper.chapter;
        const k = Core.mcqKey(chNum, q.number);
        const userCanon = getMcqAnswer(k);
        const flagged = !!state.progress.mcqFlags[k];
        const isGraded = revealGrades && !!userCanon;
        const isCorrect = isGraded && userCanon === q.answer;
        const isWrong = isGraded && userCanon !== q.answer;
        const mapping = Core.getOptionMapping(k, salt);
        const userDisp = userCanon ? mapping.canonToDisplay[userCanon] : null;
        const correctDisp = mapping.canonToDisplay[q.answer];
        const speakQId = `mcq_${k}`;
        const speakEId = `expl_${k}`;
        const isSpeakingQ = activeSpeakId === speakQId;
        const isSpeakingE = activeSpeakId === speakEId;
        const displayTitle = multiChapter
          ? `Q${q._displayNum} (Ch ${chNum} · #${q.number})`
          : `Question ${q.number}`;

        const optionsHtml = mapping.letters
          .map((dispLetter) => {
            const canonLetter = mapping.displayToCanon[dispLetter];
            let cls = "opt-btn";
            if (isGraded) {
              if (canonLetter === q.answer) cls += " correct";
              else if (canonLetter === userCanon) cls += " wrong";
            } else if (userCanon === canonLetter) {
              cls += " selected";
            }
            const disabledAttr = isGraded ? "disabled" : "";
            return `
              <button class="${cls}" data-k="${k}" data-ch="${chNum}" data-q="${q.number}" data-opt="${canonLetter}" aria-pressed="${userCanon === canonLetter ? "true" : "false"}" ${disabledAttr} type="button">
                <span class="opt-key">${dispLetter}</span>
                <span>${Core.formatInlineMarkdown(q.options[canonLetter])}</span>
              </button>`;
          })
          .join("");

        let feedbackHtml = "";
        if (isGraded) {
          const explText = q.explanation ? Core.formatInlineMarkdown(q.explanation) : Core.formatInlineMarkdown(q.options[q.answer]);
          if (isCorrect) {
            feedbackHtml = `
              <div class="feedback-banner correct" aria-live="polite">
                <div class="feedback-verdict">
                  <span><span class="mif-checkmark"></span> Correct! (${correctDisp})</span>
                  <button class="flag-btn speak-btn speak-expl-btn ${isSpeakingE ? "speaking" : ""}" data-speak-id="${speakEId}" data-ch="${chNum}" data-q="${q.number}" type="button" style="float:right;">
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
                  <button class="flag-btn speak-btn speak-expl-btn ${isSpeakingE ? "speaking" : ""}" data-speak-id="${speakEId}" data-ch="${chNum}" data-q="${q.number}" type="button" style="float:right;">
                    <span class="${isSpeakingE ? "mif-stop" : "mif-volume-medium"}"></span> ${isSpeakingE ? "Stop" : "Listen"}
                  </button>
                </div>
                ${wrongReason}
                <div class="feedback-correct-line">Correct Answer: <strong>${correctDisp})</strong> ${Core.formatInlineMarkdown(q.options[q.answer])}</div>
                <div class="feedback-expl"><strong>Why ${correctDisp} is correct:</strong> ${explText} <a href="notes.html#ch-${chNum}"><span class="mif-open-book"></span> Review Ch ${chNum} notes</a></div>
              </div>`;
          }
        }

        const quizFooterHtml = state.focusMode
          ? `<div class="quiz-card-footer">
              <span class="quiz-hint">Shortcuts: A–D / 1–4 answer · V read · F flag · R retry · Enter / → next</span>
              <button class="btn btn-sm btn-primary card-next-btn" type="button">
                ${state.focusIndexA === list.length - 1 ? `Finish &amp; See Results <span class="mif-chevron-right"></span>` : `Next Question <span class="mif-chevron-right"></span>`}
              </button>
            </div>`
          : "";

        return `
          <article class="q-card ${isCorrect ? "is-correct" : ""} ${isWrong ? "is-wrong" : ""}">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">${displayTitle}</span>
                <span class="q-topic">${Core.escapeHtml(q.topic)}</span>
                <span class="q-topic">1 Mark</span>
              </div>
              <div class="q-actions">
                <button class="flag-btn speak-btn speak-q-btn ${isSpeakingQ ? "speaking" : ""}" data-speak-id="${speakQId}" data-ch="${chNum}" data-q="${q.number}" type="button" title="Read question aloud (V)">
                  <span class="${isSpeakingQ ? "mif-stop" : "mif-volume-high"}"></span> ${isSpeakingQ ? "Stop" : "Read"}
                </button>
                ${userCanon ? `<button class="flag-btn clear-mcq-btn" data-k="${k}" type="button"><span class="mif-loop2"></span> Retry</button>` : ""}
                <button class="flag-btn toggle-flag-a ${flagged ? "flagged" : ""}" data-k="${k}" aria-pressed="${flagged ? "true" : "false"}" type="button">
                  <span class="${flagged ? "mif-star-full" : "mif-star-empty"}"></span> ${flagged ? "Flagged" : "Flag"}
                </button>
              </div>
            </div>
            <div class="q-stem">${Core.formatBlockMarkdown(q.question)}</div>
            <div class="options-grid">${optionsHtml}</div>
            ${feedbackHtml}
            ${quizFooterHtml}
          </article>`;
      })
      .join("");
  }

  function computeRubricTotal(q, checks) {
    let total = 0;
    (q.rubric || []).forEach((part, i) => {
      if (checks[i]) total += Number(part.marks || 0);
    });
    return Math.min(q.marks, Math.round(total));
  }

  function renderSectionB() {
    const paper = getActivePaper();
    const host = document.getElementById("secBList");
    const statusVal = document.getElementById("statusFilterB").value;
    const query = document.getElementById("searchB").value.trim().toLowerCase();
    const store = getSecBStore();
    const multiChapter = isSessionMode();
    const activeSpeakId = Core.tts.getActiveId();

    const list = paper.sectionB.filter((q) => {
      const k = getSecBKey(q, paper);
      const score = store.scores[k];
      const flagged = !!state.progress.secBFlags[k];
      const mastered = Core.isSecBMastered(score, q.marks);

      if (statusVal === "ungraded" && typeof score === "number") return false;
      if (statusVal === "graded" && typeof score !== "number") return false;
      if (statusVal === "weak" && (typeof score !== "number" || mastered)) return false;
      if (statusVal === "mastered" && !mastered) return false;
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
        const k = Core.secBKey(chNum, q.number);
        const note = store.notes[k] || "";
        const score = store.scores[k];
        const checks = store.rubric[k] || [];
        const isManual = !!store.manual[k];
        const flagged = !!state.progress.secBFlags[k];
        const revealed = !!state.revealedB[k];
        const rubricTotal = computeRubricTotal(q, checks);
        const wordCount = note.trim() ? note.trim().split(/\s+/).length : 0;
        const targetMin = q.marks * 15;
        const targetMax = q.marks * 25;
        const speakQId = `secb_${k}`;
        const speakAId = `secb_ans_${k}`;
        const isSpeakingQ = activeSpeakId === speakQId;
        const isSpeakingA = activeSpeakId === speakAId;

        const displayHeader = multiChapter
          ? `Question ${q._displayNum} (Ch ${chNum} · #${q.number}): ${q.title}`
          : `Question ${q.number}: ${q.title}`;

        const scorePills = Array.from({ length: q.marks + 1 }, (_, n) => {
          const active = score === n ? "active" : "";
          return `<button class="grade-pill ${active}" data-k="${k}" data-score="${n}" aria-pressed="${score === n ? "true" : "false"}" type="button">${n}</button>`;
        }).join("");

        const rubricHtml = (q.rubric || [])
          .map((item, idx) => {
            const checked = !!checks[idx];
            return `
              <label class="rubric-check ${checked ? "checked" : ""}">
                <input type="checkbox" class="rubric-cb-b" data-k="${k}" data-ch="${chNum}" data-q="${q.number}" data-idx="${idx}" ${checked ? "checked" : ""} />
                <span>${Core.formatInlineMarkdown(item.label)}</span>
              </label>`;
          })
          .join("");

        let kwHtml = "";
        if (state.keywordCheckedB[k]) {
          const analysis = Core.analyzeDraftKeywords(note, q.rubric, q.modelAnswer);
          kwHtml = `
            <div class="keyword-check-panel">
              <strong><span class="mif-spell-check"></span> Key Concept Check (${analysis.matched.length}/${analysis.concepts.length} covered):</strong>
              <div class="kw-chips">
                ${analysis.matched.map((c) => `<span class="kw-chip hit"><span class="mif-checkmark"></span> ${Core.escapeHtml(c)}</span>`).join("")}
                ${analysis.missing.map((c) => `<span class="kw-chip miss"><span class="mif-cross"></span> ${Core.escapeHtml(c)}</span>`).join("")}
              </div>
            </div>`;
        }

        return `
          <article class="q-card">
            <div class="q-head">
              <div class="q-meta">
                <span class="q-num">${Core.escapeHtml(displayHeader)}</span>
                <span class="q-topic">${q.marks} Marks</span>
                ${typeof score === "number" ? `<span class="pill pill-accent">Self-Score: ${score}/${q.marks}</span>` : ""}
              </div>
              <div class="q-actions">
                <button class="flag-btn speak-btn speak-secb-q ${isSpeakingQ ? "speaking" : ""}" data-speak-id="${speakQId}" data-ch="${chNum}" data-q="${q.number}" type="button" title="Read question aloud">
                  <span class="${isSpeakingQ ? "mif-stop" : "mif-volume-high"}"></span> ${isSpeakingQ ? "Stop" : "Read"}
                </button>
                <button class="flag-btn toggle-flag-b ${flagged ? "flagged" : ""}" data-k="${k}" aria-pressed="${flagged ? "true" : "false"}" type="button">
                  <span class="${flagged ? "mif-star-full" : "mif-star-empty"}"></span> ${flagged ? "Flagged" : "Flag"}
                </button>
              </div>
            </div>

            <div class="secb-body">${Core.formatBlockMarkdown(q.body)}</div>

            <div class="scratchpad-wrap">
              <textarea
                class="scratchpad"
                data-k="${k}"
                placeholder="Draft your structured points or outline here (auto-saved)..."
              >${Core.escapeHtml(note)}</textarea>
              <div class="scratchpad-meta" data-meta="${k}" data-min="${targetMin}" data-max="${targetMax}">${wordCount} word${wordCount === 1 ? "" : "s"} drafted · target ~${targetMin}–${targetMax} words</div>
            </div>

            <div class="secb-controls">
              <div class="toolbar-group">
                <button class="btn btn-sm ${revealed ? "btn-secondary" : "btn-primary"} toggle-ans-b" data-k="${k}" type="button">
                  <span class="mif-eye"></span> ${revealed ? "Hide Model Answer" : "Reveal Model Answer &amp; Rubric"}
                </button>
                <button class="btn btn-sm btn-secondary toggle-kw-b" data-k="${k}" type="button">
                  <span class="mif-spell-check"></span> ${state.keywordCheckedB[k] ? "Hide Key Points" : "Check Key Points"}
                </button>
              </div>

              <div class="grade-pills" aria-label="Self-score">
                <span class="grade-label">Self-Grade:</span>
                ${scorePills}
              </div>
            </div>

            ${kwHtml}

            ${
              revealed
                ? `<div class="model-answer">
                    <div class="rubric-box">
                      <div class="rubric-sync-row">
                        <span class="model-answer-title" style="margin-bottom:0">Interactive Marking Checklist (Rubric total: ${rubricTotal}/${q.marks})</span>
                        ${
                          isManual
                            ? `<button class="btn btn-sm btn-ghost sync-rubric-b" data-k="${k}" data-ch="${chNum}" data-q="${q.number}" type="button">Manual score · Sync to ${rubricTotal}/${q.marks}</button>`
                            : ""
                        }
                      </div>
                      <div class="rubric-grid">${rubricHtml}</div>
                    </div>
                    <div class="rubric-sync-row">
                      <div class="model-answer-title" style="margin-bottom:0">Model Answer &amp; Marking Guide</div>
                      <button class="flag-btn speak-btn speak-expl-btn speak-secb-ans ${isSpeakingA ? "speaking" : ""}" data-speak-id="${speakAId}" data-ch="${chNum}" data-q="${q.number}" type="button">
                        <span class="${isSpeakingA ? "mif-stop" : "mif-volume-medium"}"></span> ${isSpeakingA ? "Stop" : "Listen"}
                      </button>
                    </div>
                    ${Core.formatBlockMarkdown(q.modelAnswer)}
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
    const multiChapter = isSessionMode();

    const groups = new Map();
    for (const q of paper.sectionA) {
      const chNum = q._ch || paper.chapter;
      const label = multiChapter ? `Ch ${chNum}: ${q.topic}` : q.topic;
      if (!groups.has(label)) groups.set(label, { total: 0, answered: 0, correct: 0 });
      const g = groups.get(label);
      g.total += 1;
      const ans = getMcqAnswer(Core.mcqKey(chNum, q.number));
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
              <span>${Core.escapeHtml(topic)}</span>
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

  function speakMcq(q, paper) {
    if (!q || !paper) return;
    const chNum = q._ch || paper.chapter;
    const k = Core.mcqKey(chNum, q.number);
    const salt = state.drillSession ? state.drillSession.optionSalt : state.optionSalt;
    const mapping = Core.getOptionMapping(k, salt);
    const label = isSessionMode() ? `Question ${q._displayNum}` : `Question ${q.number}`;
    Core.tts.toggle(`mcq_${k}`, Core.buildMcqSpeechText(q, mapping, label), state.progress.tts);
  }

  function speakMcqExplanation(q, paper) {
    if (!q || !paper) return;
    const chNum = q._ch || paper.chapter;
    const k = Core.mcqKey(chNum, q.number);
    const userCanon = getMcqAnswer(k);
    const salt = state.drillSession ? state.drillSession.optionSalt : state.optionSalt;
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

  function maybeAutoReadA() {
    Core.tts.stop();
    if (!state.progress.tts.autoRead || state.activeTab !== "secA" || !state.focusMode || state.quizFinished) return;
    const paper = getActivePaper();
    const q = getActiveMcqsA()[state.focusIndexA];
    if (q && paper) speakMcq(q, paper);
  }

  function setActiveTab(tabName) {
    Core.tts.stop();
    state.activeTab = tabName;
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      const active = btn.dataset.tab === tabName;
      btn.classList.toggle("active", active);
      btn.setAttribute("aria-selected", String(active));
    });
    renderAll();
  }

  function setModeUi(mode) {
    state.mode = mode;
    document.querySelectorAll(".mode-btn").forEach((b) => {
      const active = b.dataset.mode === mode;
      b.classList.toggle("active", active);
      b.setAttribute("aria-selected", String(active));
    });
  }

  function toggleSidebar(open) {
    document.getElementById("sidebar").classList.toggle("open", open);
    document.getElementById("sidebarBackdrop").classList.toggle("hidden", !open);
  }

  function startDrill(label, ids) {
    if (!ids.length) return;
    state.drillSession = {
      label,
      ids: ids.slice(),
      answers: {},
      optionSalt: state.optionSalt + 1,
    };
    state.focusIndexA = 0;
    state.quizFinished = false;
    rebuildSnapshotA();
    setActiveTab("secA");
  }

  function saveStudyBankPosition() {
    if (!state.data || state.drillSession || state.mode === "mixer" || state.mode === "sim") return;
    const prev = (state.progress.positions && state.progress.positions.studyBank) || {};
    const chapterIndexes = { ...(prev.chapterIndexes || {}) };
    if (state.mode === "chapter") {
      chapterIndexes[state.activeChapter] = state.focusIndexA;
    }
    state.progress.positions.studyBank = {
      mode: state.mode,
      activeChapter: state.activeChapter,
      activeTab: state.activeTab,
      focusIndexA: state.focusIndexA,
      allIndexA: state.mode === "all" ? state.focusIndexA : (prev.allIndexA || 0),
      chapterIndexes,
      focusMode: state.focusMode,
      instantMode: state.instantMode,
      quizFinished: state.quizFinished,
      topicFilterA: document.getElementById("topicFilterA").value,
      statusFilterA: document.getElementById("statusFilterA").value,
      searchA: document.getElementById("searchA").value,
      statusFilterB: document.getElementById("statusFilterB").value,
      searchB: document.getElementById("searchB").value,
      shuffledOrders: state.shuffledOrders,
      optionSalt: state.optionSalt,
    };
    Core.saveProgress(state.progress);
  }

  function restoreStudyBankPosition() {
    const saved = state.progress.positions && state.progress.positions.studyBank;
    if (!saved || typeof saved !== "object") return;
    if (saved.mode === "chapter" || saved.mode === "all") {
      setModeUi(saved.mode);
    }
    if (typeof saved.activeChapter === "number" && saved.activeChapter >= 1 && saved.activeChapter <= 7) {
      state.activeChapter = saved.activeChapter;
    }
    if (typeof saved.focusMode === "boolean") {
      state.focusMode = saved.focusMode;
      document.getElementById("focusModeChk").checked = saved.focusMode;
    }
    if (typeof saved.instantMode === "boolean") {
      state.instantMode = saved.instantMode;
      document.getElementById("instantModeChk").checked = saved.instantMode;
    }
    if (saved.shuffledOrders && typeof saved.shuffledOrders === "object") {
      state.shuffledOrders = saved.shuffledOrders;
    }
    if (typeof saved.optionSalt === "number") state.optionSalt = saved.optionSalt;

    // Populate topic options for active paper before restoring topicFilterA
    renderHeaderAndScoreboard();

    if (saved.topicFilterA) {
      const sel = document.getElementById("topicFilterA");
      if (Array.from(sel.options).some((o) => o.value === saved.topicFilterA)) {
        sel.value = saved.topicFilterA;
      }
    }
    if (saved.statusFilterA) {
      const sel = document.getElementById("statusFilterA");
      if (Array.from(sel.options).some((o) => o.value === saved.statusFilterA)) {
        sel.value = saved.statusFilterA;
      }
    }
    if (typeof saved.searchA === "string") document.getElementById("searchA").value = saved.searchA;
    if (saved.statusFilterB) {
      const sel = document.getElementById("statusFilterB");
      if (Array.from(sel.options).some((o) => o.value === saved.statusFilterB)) {
        sel.value = saved.statusFilterB;
      }
    }
    if (typeof saved.searchB === "string") document.getElementById("searchB").value = saved.searchB;

    if (state.mode === "all") {
      state.focusIndexA = Number(saved.allIndexA || saved.focusIndexA || 0);
    } else if (saved.chapterIndexes && typeof saved.chapterIndexes[state.activeChapter] === "number") {
      state.focusIndexA = saved.chapterIndexes[state.activeChapter];
    } else if (typeof saved.focusIndexA === "number") {
      state.focusIndexA = saved.focusIndexA;
    }
    state.quizFinished = !!saved.quizFinished;

    if (saved.activeTab && ["secA", "secB", "summary"].includes(saved.activeTab)) {
      state.activeTab = saved.activeTab;
      document.querySelectorAll(".tab-btn").forEach((btn) => {
        const active = btn.dataset.tab === saved.activeTab;
        btn.classList.toggle("active", active);
        btn.setAttribute("aria-selected", String(active));
      });
    }
  }

  function applyQueryParams() {
    const params = new URLSearchParams(location.search);
    const modeParam = params.get("mode");
    const chParam = Number(params.get("ch"));

    if (chParam >= 1 && chParam <= 7) {
      state.activeChapter = chParam;
      setModeUi("chapter");
      return true;
    }
    if (modeParam === "sim") {
      setModeUi("sim");
      buildSimPaper(false);
      return true;
    }
    if (modeParam === "mixer") {
      setModeUi("mixer");
      buildMixerPaper(true);
      return true;
    }
    if (modeParam === "srs") {
      setModeUi("mixer");
      state.mixerConfig.chapters = [1, 2, 3, 4, 5, 6, 7];
      state.mixerConfig.mcqCount = 999;
      state.mixerConfig.secBCount = 0;
      state.mixerConfig.pool = "due";
      document.getElementById("mixerSourceFilter").value = "due";
      document.getElementById("mixerMcqCount").value = "999";
      document.getElementById("mixerSecBCount").value = "0";
      buildMixerPaper(true, "Spaced Repetition — Due Review");
      return true;
    }
    if (modeParam === "weak-topics") {
      setModeUi("mixer");
      const topicStats = new Map();
      for (const ch of state.data.chapters) {
        for (const q of ch.sectionA) {
          const tKey = `Ch ${ch.chapter}: ${q.topic}`;
          if (!topicStats.has(tKey)) topicStats.set(tKey, { total: 0, correct: 0, answered: 0 });
          const st = topicStats.get(tKey);
          st.total += 1;
          const ans = state.progress.mcqAnswers[Core.mcqKey(ch.chapter, q.number)];
          if (ans) {
            st.answered += 1;
            if (ans === q.answer) st.correct += 1;
          }
        }
      }
      const weakest = Array.from(topicStats.entries())
        .sort((a, b) => a[1].correct / a[1].total - b[1].correct / b[1].total)
        .slice(0, 3)
        .map(([k]) => k);
      state.mixerConfig.chapters = [1, 2, 3, 4, 5, 6, 7];
      state.mixerConfig.mcqCount = 999;
      state.mixerConfig.secBCount = 0;
      state.mixerConfig.pool = "all";
      buildMixerPaper(true, `Weakest Topics Drill (${weakest.length} topics)`, new Set(weakest));
      return true;
    }
    return false;
  }

  function bindEvents() {
    Core.bindTablistKeyboard(document.getElementById("modeTablist"));
    Core.bindTablistKeyboard(document.getElementById("viewTablist"));

    document.getElementById("chapterNav").addEventListener("click", (e) => {
      const btn = e.target.closest(".chapter-item");
      if (!btn) return;
      state.drillSession = null;
      if (state.timer.countdown) {
        stopTimer();
        state.timer.countdown = false;
        state.simState.active = false;
        document.getElementById("instantModeChk").disabled = false;
      }
      setModeUi("chapter");
      state.activeChapter = Number(btn.dataset.ch);
      state.focusIndexA = 0;
      state.quizFinished = false;
      toggleSidebar(false);
      renderHeaderAndScoreboard();
      rebuildSnapshotA();
      renderAll();
    });

    document.querySelectorAll(".mode-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const nextMode = btn.dataset.mode;
        state.drillSession = null;
        if (nextMode !== "sim" && state.timer.countdown) {
          stopTimer();
          state.timer.countdown = false;
          state.simState.active = false;
          document.getElementById("instantModeChk").disabled = false;
        }
        setModeUi(nextMode);
        state.focusIndexA = 0;
        state.quizFinished = false;
        if (nextMode === "mixer" && !state.mixerPaper) buildMixerPaper(false);
        if (nextMode === "sim" && !state.simPaper) buildSimPaper(false);
        if (nextMode === "sim") renderSimPanel();
        toggleSidebar(false);
        renderHeaderAndScoreboard();
        rebuildSnapshotA();
        renderAll();
      });
    });

    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => setActiveTab(btn.dataset.tab));
    });

    document.getElementById("menuToggleBtn").addEventListener("click", () => toggleSidebar(true));
    document.getElementById("sidebarBackdrop").addEventListener("click", () => toggleSidebar(false));

    const toggleTheme = () => Core.applyTheme(state.progress, state.progress.theme === "dark" ? "light" : "dark");
    document.getElementById("themeToggleBtn").addEventListener("click", toggleTheme);
    document.getElementById("themeToggleMobile").addEventListener("click", toggleTheme);
    document.getElementById("printBtn").addEventListener("click", () => window.print());

    document.getElementById("exportProgressBtn").addEventListener("click", () => {
      Core.exportProgress(state.progress);
    });
    document.getElementById("importProgressBtn").addEventListener("click", () => {
      document.getElementById("importProgressInput").click();
    });
    document.getElementById("importProgressInput").addEventListener("change", (e) => {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      Core.importProgressFile(file, state.progress, (err, imported) => {
        if (err) {
          alert(`Could not import progress: ${err.message}`);
          return;
        }
        state.progress = imported;
        Core.applyTheme(state.progress, state.progress.theme);
        rebuildSnapshotA();
        renderSimPanel();
        renderAll();
      });
      e.target.value = "";
    });

    document.getElementById("resetProgressBtn").addEventListener("click", () => {
      if (!confirm("Reset ALL saved MCQ answers, Section B scores, flags, notes, and simulation history?")) return;
      state.progress = {
        ...Core.loadProgress(),
        mcqAnswers: {},
        mcqFirstCorrect: {},
        mcqFlags: {},
        mcqSrs: {},
        secBNotes: {},
        secBScores: {},
        secBFlags: {},
        secBRubric: {},
        secBManual: {},
        examHistory: [],
        flashcards: {},
        positions: {},
        theme: state.progress.theme,
      };
      state.sessionAnswers = { all: {}, mixer: {}, sim: {} };
      state.revealedB = {};
      state.examSubmittedA = {};
      state.drillSession = null;
      Core.saveProgress(state.progress);
      rebuildSnapshotA();
      renderSimPanel();
      renderAll();
    });

    document.getElementById("timerToggleBtn").addEventListener("click", () => {
      if (state.timer.running) {
        stopTimer();
      } else if (state.timer.countdown) {
        startCountdownTimer();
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
      stopTimer();
      if (state.timer.countdown) {
        state.simState.remainingSec = state.simState.totalSec;
      } else {
        state.timer.seconds = 0;
      }
      updateTimerUI();
    });

    document.getElementById("generateMockBtn").addEventListener("click", () => {
      state.drillSession = null;
      const checked = Array.from(document.querySelectorAll(".mixer-ch-chk:checked")).map((c) => Number(c.value));
      state.mixerConfig.chapters = checked;
      state.mixerConfig.mcqCount = Number(document.getElementById("mixerMcqCount").value);
      state.mixerConfig.secBCount = Number(document.getElementById("mixerSecBCount").value);
      state.mixerConfig.pool = document.getElementById("mixerSourceFilter").value;
      buildMixerPaper(true);
      renderHeaderAndScoreboard();
      rebuildSnapshotA();
      renderAll();
    });

    document.getElementById("startSimBtn").addEventListener("click", () => {
      state.drillSession = null;
      const checked = Array.from(document.querySelectorAll(".sim-ch-chk:checked")).map((c) => Number(c.value));
      state.simConfig.chapters = checked.length ? checked : [1, 2, 3, 4, 5, 6, 7];
      state.simConfig.format = document.getElementById("simFormat").value;
      state.simConfig.minutes = Number(document.getElementById("simMinutes").value);
      buildSimPaper(true);
      renderSimPanel();
      renderHeaderAndScoreboard();
      rebuildSnapshotA();
      setActiveTab("secA");
    });

    document.getElementById("submitSimBtn").addEventListener("click", () => {
      if (confirm("Submit your timed exam simulation and grade Section A?")) {
        submitSimExam(false);
      }
    });

    const onFilterAChange = () => {
      state.drillSession = null;
      state.focusIndexA = 0;
      state.quizFinished = false;
      rebuildSnapshotA();
      renderSectionA();
    };

    document.getElementById("topicFilterA").addEventListener("change", onFilterAChange);
    document.getElementById("statusFilterA").addEventListener("change", onFilterAChange);
    document.getElementById("searchA").addEventListener("input", onFilterAChange);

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
      const list = getActiveMcqsA();
      if (state.focusIndexA >= list.length - 1) {
        state.quizFinished = true;
      } else {
        state.focusIndexA += 1;
      }
      renderSectionA();
      maybeAutoReadA();
    };

    document.getElementById("prevMcqBtn").addEventListener("click", () => {
      if (state.focusIndexA > 0) {
        state.focusIndexA -= 1;
        state.quizFinished = false;
        renderSectionA();
        maybeAutoReadA();
      }
    });

    document.getElementById("nextMcqBtn").addEventListener("click", advanceQuiz);

    document.getElementById("shuffleABtn").addEventListener("click", () => {
      const paper = getActivePaper();
      const scopeKey = getScopeKey();
      const ids = paper.sectionA.map((q) => getMcqId(q, paper));
      state.shuffledOrders[scopeKey] = Core.shuffleArray(ids);
      state.optionSalt += 1;
      if (state.drillSession) {
        state.drillSession.ids = Core.shuffleArray(state.drillSession.ids);
        state.drillSession.optionSalt += 1;
      }
      state.focusIndexA = 0;
      state.quizFinished = false;
      rebuildSnapshotA();
      renderSectionA();
    });

    document.getElementById("submitAllABtn").addEventListener("click", () => {
      state.examSubmittedA[getScopeKey()] = true;
      renderAll();
    });

    document.getElementById("resetChapterABtn").addEventListener("click", () => {
      const paper = getActivePaper();
      if (state.drillSession) {
        state.drillSession.answers = {};
      } else if (isSessionMode()) {
        state.sessionAnswers[state.mode] = {};
      } else {
        for (const q of paper.sectionA) {
          delete state.progress.mcqAnswers[getMcqKey(q, paper)];
        }
        Core.saveProgress(state.progress);
      }
      state.examSubmittedA[getScopeKey()] = false;
      state.focusIndexA = 0;
      state.quizFinished = false;
      rebuildSnapshotA();
      renderAll();
    });

    document.getElementById("sessionBanner").addEventListener("click", (e) => {
      if (e.target.closest("#exitDrillSessionBtn")) {
        state.drillSession = null;
        state.focusIndexA = 0;
        state.quizFinished = false;
        rebuildSnapshotA();
        renderAll();
      } else if (e.target.closest("#clearSessionBtn")) {
        state.sessionAnswers[state.mode] = {};
        state.focusIndexA = 0;
        state.quizFinished = false;
        rebuildSnapshotA();
        renderAll();
      }
    });

    document.getElementById("mcqList").addEventListener("click", (e) => {
      const speakQBtn = e.target.closest(".speak-q-btn");
      if (speakQBtn) {
        const paper = getActivePaper();
        const chNum = Number(speakQBtn.dataset.ch);
        const qNum = Number(speakQBtn.dataset.q);
        const q = paper.sectionA.find((item) => (item._ch || paper.chapter) === chNum && item.number === qNum);
        speakMcq(q, paper);
        return;
      }
      const speakExplBtn = e.target.closest(".speak-expl-btn");
      if (speakExplBtn) {
        const paper = getActivePaper();
        const chNum = Number(speakExplBtn.dataset.ch);
        const qNum = Number(speakExplBtn.dataset.q);
        const q = paper.sectionA.find((item) => (item._ch || paper.chapter) === chNum && item.number === qNum);
        speakMcqExplanation(q, paper);
        return;
      }
      if (e.target.closest(".card-next-btn")) {
        advanceQuiz();
        return;
      }
      const optBtn = e.target.closest(".opt-btn");
      if (optBtn && !optBtn.disabled) {
        const paper = getActivePaper();
        const chNum = Number(optBtn.dataset.ch);
        const qNum = Number(optBtn.dataset.q);
        const q = paper.sectionA.find((item) => (item._ch || paper.chapter) === chNum && item.number === qNum);
        if (q) {
          setMcqAnswer(q, paper, optBtn.dataset.opt);
          renderAll();
        }
        return;
      }
      const clearBtn = e.target.closest(".clear-mcq-btn");
      if (clearBtn) {
        clearMcqAnswer(clearBtn.dataset.k);
        renderAll();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-a");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.mcqFlags[k] = !state.progress.mcqFlags[k];
        Core.saveProgress(state.progress);
        renderAll();
      }
    });

    document.getElementById("quizCompleteCard").addEventListener("click", (e) => {
      const retryBtn = e.target.closest("#retryWrongQuizBtn");
      if (retryBtn) {
        const ids = retryBtn.dataset.wrong.split(",").filter(Boolean);
        startDrill("Wrong Questions Drill", ids);
      } else if (e.target.closest("#restartQuizBtn")) {
        if (state.drillSession) {
          state.drillSession.answers = {};
          state.drillSession.optionSalt += 1;
        } else if (isSessionMode()) {
          state.sessionAnswers[state.mode] = {};
          state.optionSalt += 1;
        } else {
          const paper = getActivePaper();
          for (const q of paper.sectionA) {
            delete state.progress.mcqAnswers[getMcqKey(q, paper)];
          }
          Core.saveProgress(state.progress);
        }
        document.getElementById("statusFilterA").value = "all";
        state.focusIndexA = 0;
        state.quizFinished = false;
        rebuildSnapshotA();
        renderAll();
      } else if (e.target.closest("#exitDrillCardBtn")) {
        state.drillSession = null;
        state.focusIndexA = 0;
        state.quizFinished = false;
        rebuildSnapshotA();
        renderAll();
      } else if (e.target.closest("#nextChapterQuizBtn")) {
        const nextCh = Number(e.target.closest("#nextChapterQuizBtn").dataset.next);
        setModeUi("chapter");
        state.activeChapter = nextCh;
        state.focusIndexA = 0;
        state.quizFinished = false;
        document.getElementById("statusFilterA").value = "all";
        renderHeaderAndScoreboard();
        rebuildSnapshotA();
        renderAll();
      } else if (e.target.closest("#reviewAllQuizBtn")) {
        state.quizFinished = false;
        renderSectionA();
      }
    });

    document.getElementById("statusFilterB").addEventListener("change", renderSectionB);
    document.getElementById("searchB").addEventListener("input", renderSectionB);

    document.getElementById("revealAllBBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      for (const q of paper.sectionB) {
        state.revealedB[getSecBKey(q, paper)] = true;
      }
      renderSectionB();
    });

    document.getElementById("hideAllBBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      for (const q of paper.sectionB) {
        state.revealedB[getSecBKey(q, paper)] = false;
      }
      renderSectionB();
    });

    document.getElementById("resetChapterBBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      const store = getSecBStore();
      for (const q of paper.sectionB) {
        const k = getSecBKey(q, paper);
        delete store.scores[k];
        delete store.notes[k];
        delete store.rubric[k];
        delete store.manual[k];
      }
      if (!isSessionMode() || state.mode === "all") Core.saveProgress(state.progress);
      renderAll();
    });

    const secBList = document.getElementById("secBList");
    secBList.addEventListener("click", (e) => {
      const sqBtn = e.target.closest(".speak-secb-q");
      if (sqBtn) {
        const paper = getActivePaper();
        const chNum = Number(sqBtn.dataset.ch);
        const qNum = Number(sqBtn.dataset.q);
        const q = paper.sectionB.find((item) => (item._ch || paper.chapter) === chNum && item.number === qNum);
        if (q) {
          const k = Core.secBKey(chNum, q.number);
          Core.tts.toggle(`secb_${k}`, Core.buildSecBSpeechText(q, `Question ${q.number}: ${q.title}`), state.progress.tts);
        }
        return;
      }
      const saBtn = e.target.closest(".speak-secb-ans");
      if (saBtn) {
        const paper = getActivePaper();
        const chNum = Number(saBtn.dataset.ch);
        const qNum = Number(saBtn.dataset.q);
        const q = paper.sectionB.find((item) => (item._ch || paper.chapter) === chNum && item.number === qNum);
        if (q) {
          const k = Core.secBKey(chNum, q.number);
          Core.tts.toggle(`secb_ans_${k}`, `Model answer for ${q.title}. ${q.modelAnswer}`, state.progress.tts);
        }
        return;
      }
      const ansBtn = e.target.closest(".toggle-ans-b");
      if (ansBtn) {
        const k = ansBtn.dataset.k;
        state.revealedB[k] = !state.revealedB[k];
        renderSectionB();
        return;
      }
      const kwBtn = e.target.closest(".toggle-kw-b");
      if (kwBtn) {
        const k = kwBtn.dataset.k;
        state.keywordCheckedB[k] = !state.keywordCheckedB[k];
        renderSectionB();
        return;
      }
      const syncBtn = e.target.closest(".sync-rubric-b");
      if (syncBtn) {
        const paper = getActivePaper();
        const k = syncBtn.dataset.k;
        const chNum = Number(syncBtn.dataset.ch);
        const qNum = Number(syncBtn.dataset.q);
        const q = paper.sectionB.find((item) => (item._ch || paper.chapter) === chNum && item.number === qNum);
        if (q) {
          const checks = getSecBStore().rubric[k] || [];
          persistSecBStore(k, undefined, computeRubricTotal(q, checks), undefined, false);
          renderAll();
        }
        return;
      }
      const gradeBtn = e.target.closest(".grade-pill");
      if (gradeBtn) {
        persistSecBStore(gradeBtn.dataset.k, undefined, Number(gradeBtn.dataset.score), undefined, true);
        renderAll();
        return;
      }
      const flagBtn = e.target.closest(".toggle-flag-b");
      if (flagBtn) {
        const k = flagBtn.dataset.k;
        state.progress.secBFlags[k] = !state.progress.secBFlags[k];
        Core.saveProgress(state.progress);
        renderAll();
      }
    });

    secBList.addEventListener("change", (e) => {
      const cb = e.target.closest(".rubric-cb-b");
      if (!cb) return;
      const paper = getActivePaper();
      const k = cb.dataset.k;
      const chNum = Number(cb.dataset.ch);
      const qNum = Number(cb.dataset.q);
      const idx = Number(cb.dataset.idx);
      const q = paper.sectionB.find((item) => (item._ch || paper.chapter) === chNum && item.number === qNum);
      if (!q) return;
      const store = getSecBStore();
      const checks = store.rubric[k] ? store.rubric[k].slice() : [];
      checks[idx] = cb.checked;
      const total = computeRubricTotal(q, checks);
      persistSecBStore(k, undefined, total, checks, false);
      renderAll();
    });

    secBList.addEventListener("input", (e) => {
      const ta = e.target.closest(".scratchpad");
      if (ta) {
        const k = ta.dataset.k;
        persistSecBStore(k, ta.value, undefined, undefined, undefined);
        const words = ta.value.trim() ? ta.value.trim().split(/\s+/).length : 0;
        const metaEl = secBList.querySelector(`.scratchpad-meta[data-meta="${k}"]`);
        if (metaEl) {
          metaEl.textContent = `${words} word${words === 1 ? "" : "s"} drafted · target ~${metaEl.dataset.min}–${metaEl.dataset.max} words`;
        }
      }
    });

    document.getElementById("drillWrongBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      const wrongIds = paper.sectionA
        .filter((q) => {
          const ans = getMcqAnswer(getMcqKey(q, paper));
          return ans && ans !== q.answer;
        })
        .map((q) => getMcqId(q, paper));
      if (!wrongIds.length) {
        alert("No wrong MCQs in the current paper yet.");
        return;
      }
      startDrill("Wrong / Missed MCQs Drill", wrongIds);
    });

    document.getElementById("drillFlaggedBtn").addEventListener("click", () => {
      const paper = getActivePaper();
      const flaggedIds = paper.sectionA
        .filter((q) => !!state.progress.mcqFlags[getMcqKey(q, paper)])
        .map((q) => getMcqId(q, paper));
      if (!flaggedIds.length) {
        alert("No flagged MCQs in the current paper.");
        return;
      }
      startDrill("Flagged MCQs Review", flaggedIds);
    });

    document.getElementById("jumpUngradedBBtn").addEventListener("click", () => {
      document.getElementById("statusFilterB").value = "ungraded";
      setActiveTab("secB");
    });

    document.addEventListener("keydown", (e) => {
      if (Core.isShortcutBlocked(e)) return;
      if (state.activeTab === "secA" && state.focusMode && !state.quizFinished) {
        const keyMap = { "1": "A", "2": "B", "3": "C", "4": "D", a: "A", b: "B", c: "C", d: "D" };
        const dispLetter = keyMap[e.key.toLowerCase()];
        const paper = getActivePaper();
        const list = getActiveMcqsA();
        const q = list[state.focusIndexA];
        if (!q || !paper) return;
        const k = getMcqKey(q, paper);
        const scopeKey = getScopeKey();
        const revealGrades = state.instantMode || !!state.examSubmittedA[scopeKey];
        const isLocked = revealGrades && !!getMcqAnswer(k);

        if (dispLetter) {
          if (isLocked) return;
          const salt = state.drillSession ? state.drillSession.optionSalt : state.optionSalt;
          const mapping = Core.getOptionMapping(k, salt);
          setMcqAnswer(q, paper, mapping.displayToCanon[dispLetter]);
          renderAll();
        } else if (e.key === "ArrowRight" || e.key === "Enter") {
          advanceQuiz();
        } else if (e.key === "ArrowLeft" && state.focusIndexA > 0) {
          state.focusIndexA -= 1;
          renderSectionA();
          maybeAutoReadA();
        } else if (e.key.toLowerCase() === "v") {
          speakMcq(q, paper);
        } else if (e.key.toLowerCase() === "f") {
          state.progress.mcqFlags[k] = !state.progress.mcqFlags[k];
          Core.saveProgress(state.progress);
          renderAll();
        } else if (e.key.toLowerCase() === "r" && getMcqAnswer(k)) {
          clearMcqAnswer(k);
          renderAll();
        }
      }
    });
  }

  function initData(data) {
    state.data = data;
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
        if (e.target.checked) maybeAutoReadA();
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
    buildAllMcqsPaper();
    buildChapterCheckboxes("mixerChapters", "mixer-ch-chk", state.mixerConfig.chapters);
    buildChapterCheckboxes("simChapters", "sim-ch-chk", state.simConfig.chapters);
    buildMixerPaper(false);
    buildSimPaper(false);
    const hasQueryOverride = applyQueryParams();
    if (!hasQueryOverride) {
      restoreStudyBankPosition();
    }
    renderSimPanel();
    renderHeaderAndScoreboard();
    rebuildSnapshotA();
    renderAll();
    bindEvents();
  }

  if (window.IML302_EXAMS) {
    initData(window.IML302_EXAMS);
  }
})();
