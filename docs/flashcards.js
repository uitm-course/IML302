(() => {
  const Core = window.IML302Core;

  const state = {
    cards: [],
    order: null,
    index: 0,
    flipped: false,
    definitionFirst: false,
    progress: Core.loadProgress(),
  };

  function getOrderedCards() {
    if (!state.order) return state.cards.slice();
    const map = new Map(state.cards.map((c) => [c.id, c]));
    return state.order.map((id) => map.get(id)).filter(Boolean);
  }

  function getFilteredCards() {
    const chVal = document.getElementById("fcChapterFilter").value;
    const diffVal = document.getElementById("fcDiffFilter").value;
    const statusVal = document.getElementById("fcStatusFilter").value;
    const query = document.getElementById("fcSearch").value.trim().toLowerCase();

    return getOrderedCards().filter((c) => {
      const st = state.progress.flashcards[c.id] || "unseen";
      if (chVal !== "all" && String(c.chapter) !== chVal) return false;
      if (diffVal !== "all" && c.difficulty !== diffVal) return false;
      if (statusVal !== "all" && st !== statusVal) return false;
      if (query) {
        const hay = `${c.term} ${c.definition}`.toLowerCase();
        if (!hay.includes(query)) return false;
      }
      return true;
    });
  }

  function renderStats() {
    let known = 0;
    let review = 0;
    let unseen = 0;
    for (const c of state.cards) {
      const st = state.progress.flashcards[c.id];
      if (st === "known") known += 1;
      else if (st === "review") review += 1;
      else unseen += 1;
    }
    const total = state.cards.length;
    const pct = total ? Math.round((known / total) * 100) : 0;
    document.getElementById("fcKnown").textContent = `${known} / ${total}`;
    document.getElementById("fcReview").textContent = String(review);
    document.getElementById("fcUnseen").textContent = String(unseen);
    document.getElementById("fcPct").textContent = `${pct}%`;
  }

  function saveFcPosition() {
    if (!state.cards.length) return;
    state.progress.positions.flashcards = {
      index: state.index,
      order: state.order,
      definitionFirst: state.definitionFirst,
      chapter: document.getElementById("fcChapterFilter").value,
      diff: document.getElementById("fcDiffFilter").value,
      status: document.getElementById("fcStatusFilter").value,
      search: document.getElementById("fcSearch").value,
    };
    Core.saveProgress(state.progress);
  }

  function restoreFcPosition() {
    const saved = state.progress.positions && state.progress.positions.flashcards;
    if (!saved || typeof saved !== "object") return;
    if (Array.isArray(saved.order) && saved.order.length === state.cards.length) {
      state.order = saved.order;
    }
    if (typeof saved.definitionFirst === "boolean") {
      state.definitionFirst = saved.definitionFirst;
      document.getElementById("fcSwapChk").checked = saved.definitionFirst;
    }
    if (saved.chapter) {
      const sel = document.getElementById("fcChapterFilter");
      if (Array.from(sel.options).some((o) => o.value === saved.chapter)) sel.value = saved.chapter;
    }
    if (saved.diff) {
      const sel = document.getElementById("fcDiffFilter");
      if (Array.from(sel.options).some((o) => o.value === saved.diff)) sel.value = saved.diff;
    }
    if (saved.status) {
      const sel = document.getElementById("fcStatusFilter");
      if (Array.from(sel.options).some((o) => o.value === saved.status)) sel.value = saved.status;
    }
    if (typeof saved.search === "string") document.getElementById("fcSearch").value = saved.search;
    if (typeof saved.index === "number" && saved.index >= 0) state.index = saved.index;
  }

  function render() {
    renderStats();
    const list = getFilteredCards();
    const stage = document.getElementById("fcStage");
    const nav = document.getElementById("fcNav");

    if (!list.length) {
      nav.classList.add("hidden");
      stage.innerHTML = `<div class="empty-state">No flashcards match your current filters.</div>`;
      saveFcPosition();
      return;
    }

    nav.classList.remove("hidden");
    if (state.index >= list.length) state.index = list.length - 1;
    if (state.index < 0) state.index = 0;
    saveFcPosition();
    const card = list[state.index];
    const status = state.progress.flashcards[card.id] || "unseen";

    document.getElementById("fcCounter").textContent = `Card ${state.index + 1} of ${list.length}`;
    document.getElementById("fcProgressBar").style.width = `${Math.round(((state.index + 1) / list.length) * 100)}%`;
    document.getElementById("fcPrevBtn").disabled = state.index === 0;
    document.getElementById("fcNextBtn").disabled = state.index === list.length - 1;

    const showDef = state.definitionFirst ? !state.flipped : state.flipped;
    const sideLabel = showDef ? "Definition" : "Term";
    const bodyText = showDef ? card.definition : card.term;
    const speakId = `fc_${card.id}_${showDef ? "def" : "term"}`;
    const isSpeaking = Core.tts.getActiveId() === speakId;
    const statusLabel = status === "known"
      ? `<span class="mif-checkmark"></span> Known`
      : status === "review"
      ? `<span class="mif-loop2"></span> Still Learning`
      : "Unseen";

    stage.innerHTML = `
      <button id="fcFlipCard" class="flashcard-card ${state.flipped ? "is-flipped" : ""}" type="button" aria-label="Flip flashcard">
        <div class="flashcard-meta">
          <div class="q-meta">
            <span class="pill pill-primary"><span class="mif-bookmark"></span> Chapter ${card.chapter}</span>
            <span class="pill pill-neutral">${Core.escapeHtml(card.difficulty)}</span>
            <span class="pill pill-accent">${sideLabel}</span>
          </div>
          <span class="q-topic">${statusLabel}</span>
        </div>
        <div class="flashcard-body">${Core.escapeHtml(bodyText)}</div>
        <div class="flashcard-meta">
          <span class="quiz-hint">Space flip · V read · 1 Still Learning · 2 Got It · ←/→ Navigate</span>
        </div>
      </button>

      <div class="flashcard-actions" style="margin-top:12px;">
        <button id="fcMarkReviewBtn" class="btn btn-secondary" type="button"><span class="mif-loop2"></span> 1 · Still Learning</button>
        <button id="fcSpeakBtn" class="btn btn-ghost speak-btn ${isSpeaking ? "speaking" : ""}" data-speak-id="${speakId}" type="button"><span class="${isSpeaking ? "mif-stop" : "mif-volume-high"}"></span> ${isSpeaking ? "Stop" : "V · Read"}</button>
        <button id="fcFlipBtn" class="btn btn-ghost" type="button"><span class="mif-refresh"></span> Space · Flip</button>
        <button id="fcMarkKnownBtn" class="btn btn-primary" type="button"><span class="mif-checkmark"></span> 2 · Got It</button>
      </div>
    `;
  }

  function speakCurrentCard() {
    const list = getFilteredCards();
    const card = list[state.index];
    if (!card) return;
    const showDef = state.definitionFirst ? !state.flipped : state.flipped;
    const bodyText = showDef ? card.definition : card.term;
    const speakId = `fc_${card.id}_${showDef ? "def" : "term"}`;
    Core.tts.toggle(speakId, bodyText, state.progress.tts);
  }

  function maybeAutoRead() {
    Core.tts.stop();
    if (!state.progress.tts.autoRead) return;
    speakCurrentCard();
  }

  function markCard(status) {
    const list = getFilteredCards();
    const card = list[state.index];
    if (!card) return;
    state.progress.flashcards[card.id] = status;
    Core.saveProgress(state.progress);
    if (state.index < list.length - 1) {
      state.index += 1;
      state.flipped = false;
    }
    render();
    maybeAutoRead();
  }

  function init(data) {
    state.cards = data.cards || [];
    Core.applyTheme(state.progress, state.progress.theme || "light");
    Core.registerServiceWorker();
    Core.tts.subscribe((activeId) => {
      const btn = document.getElementById("fcSpeakBtn");
      if (!btn) return;
      const isMe = activeId && btn.dataset.speakId === activeId;
      btn.classList.toggle("speaking", !!isMe);
      btn.innerHTML = isMe
        ? `<span class="mif-stop"></span> Stop`
        : `<span class="mif-volume-high"></span> V · Read`;
    });

    const autoChk = document.getElementById("fcAutoReadChk");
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
    document.getElementById("fcTotalPill").textContent = `${state.cards.length} Cards`;

    const chapters = Array.from(new Set(state.cards.map((c) => c.chapter))).sort((a, b) => a - b);
    const chSel = document.getElementById("fcChapterFilter");
    chSel.innerHTML =
      `<option value="all">All Chapters (${chapters.length})</option>` +
      chapters.map((ch) => `<option value="${ch}">Chapter ${ch}</option>`).join("");

    restoreFcPosition();
    render();

    document.getElementById("themeToggleBtn").addEventListener("click", () => {
      Core.applyTheme(state.progress, state.progress.theme === "dark" ? "light" : "dark");
    });

    const resetIdx = () => {
      state.index = 0;
      state.flipped = false;
      render();
    };

    document.getElementById("fcChapterFilter").addEventListener("change", resetIdx);
    document.getElementById("fcDiffFilter").addEventListener("change", resetIdx);
    document.getElementById("fcStatusFilter").addEventListener("change", resetIdx);
    document.getElementById("fcSearch").addEventListener("input", resetIdx);
    document.getElementById("fcSwapChk").addEventListener("change", (e) => {
      state.definitionFirst = e.target.checked;
      state.flipped = false;
      render();
    });

    document.getElementById("fcShuffleBtn").addEventListener("click", () => {
      state.order = Core.shuffleArray(state.cards.map((c) => c.id));
      resetIdx();
    });

    document.getElementById("fcResetBtn").addEventListener("click", () => {
      if (!confirm("Reset flashcard progress?")) return;
      state.progress.flashcards = {};
      Core.saveProgress(state.progress);
      resetIdx();
    });

    document.getElementById("fcPrevBtn").addEventListener("click", () => {
      if (state.index > 0) {
        state.index -= 1;
        state.flipped = false;
        render();
        maybeAutoRead();
      }
    });
    document.getElementById("fcNextBtn").addEventListener("click", () => {
      const list = getFilteredCards();
      if (state.index < list.length - 1) {
        state.index += 1;
        state.flipped = false;
        render();
        maybeAutoRead();
      }
    });

    document.getElementById("fcStage").addEventListener("click", (e) => {
      if (e.target.closest("#fcSpeakBtn")) {
        speakCurrentCard();
      } else if (e.target.closest("#fcFlipCard") || e.target.closest("#fcFlipBtn")) {
        state.flipped = !state.flipped;
        render();
        maybeAutoRead();
      } else if (e.target.closest("#fcMarkReviewBtn")) {
        markCard("review");
      } else if (e.target.closest("#fcMarkKnownBtn")) {
        markCard("known");
      }
    });

    document.addEventListener("keydown", (e) => {
      if (Core.isShortcutBlocked(e)) return;
      if (e.key === " " || e.code === "Space") {
        e.preventDefault();
        state.flipped = !state.flipped;
        render();
        maybeAutoRead();
      } else if (e.key.toLowerCase() === "v") {
        speakCurrentCard();
      } else if (e.key === "1") {
        markCard("review");
      } else if (e.key === "2") {
        markCard("known");
      } else if (e.key === "ArrowLeft" && state.index > 0) {
        state.index -= 1;
        state.flipped = false;
        render();
        maybeAutoRead();
      } else if (e.key === "ArrowRight") {
        const list = getFilteredCards();
        if (state.index < list.length - 1) {
          state.index += 1;
          state.flipped = false;
          render();
          maybeAutoRead();
        }
      }
    });
  }

  if (window.IML302_FLASHCARDS) {
    init(window.IML302_FLASHCARDS);
  }
})();
