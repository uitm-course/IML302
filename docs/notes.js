(() => {
  const Core = window.IML302Core;

  const state = {
    notes: [],
    activeChapter: 1,
    progress: Core.loadProgress(),
  };

  function resolveInitialChapter() {
    const m = location.hash.match(/^#ch-(\d+)$/);
    if (m) {
      const ch = Number(m[1]);
      if (state.notes.some((n) => n.chapter === ch)) {
        state.activeChapter = ch;
      }
    }
  }

  function renderNav() {
    const nav = document.getElementById("notesNav");
    nav.innerHTML = state.notes
      .map(
        (n) => `
      <button class="chapter-item ${n.chapter === state.activeChapter ? "active" : ""}" data-ch="${n.chapter}" type="button">
        <div class="chapter-item-top">
          <span><span class="mif-open-book"></span> Chapter ${n.chapter}</span>
        </div>
        <div class="chapter-item-title">${Core.escapeHtml(n.title.replace(/^Chapter\s+\d+:\s*/i, ""))}</div>
      </button>`
      )
      .join("");
  }

  function renderArticle() {
    const query = document.getElementById("notesSearch").value.trim().toLowerCase();
    const host = document.getElementById("notesArticle");

    if (query) {
      const hits = state.notes.filter(
        (n) => n.title.toLowerCase().includes(query) || n.markdown.toLowerCase().includes(query)
      );
      if (!hits.length) {
        host.innerHTML = `<div class="empty-state">No study notes matched "${Core.escapeHtml(query)}".</div>`;
        return;
      }
      host.innerHTML = `
        <div class="hero-pills" style="margin-bottom:10px;">
          <span class="pill pill-primary">Search Results</span>
          <span class="pill pill-neutral">${hits.length} matching chapter${hits.length === 1 ? "" : "s"}</span>
        </div>
        ${hits
          .map((n) => {
            const lowerMd = n.markdown.toLowerCase();
            const matchIdx = lowerMd.indexOf(query);
            let excerpt = n.markdown.slice(0, 1200);
            if (matchIdx > 600) {
              const start = Math.max(0, n.markdown.lastIndexOf("\n", matchIdx - 250));
              excerpt = n.markdown.slice(start, start + 1200);
            }
            return `
          <div style="margin-bottom:24px; padding-bottom:18px; border-bottom:1px solid var(--border);">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
              <h2 style="margin:0; border:none;">${Core.escapeHtml(n.title)}</h2>
              <button class="btn btn-sm btn-primary open-note-btn" data-ch="${n.chapter}" type="button">Open Chapter ${n.chapter} <span class="mif-chevron-right"></span></button>
            </div>
            ${Core.formatBlockMarkdown(excerpt)}
          </div>`;
          })
          .join("")}
      `;
      return;
    }

    const note = state.notes.find((n) => n.chapter === state.activeChapter) || state.notes[0];
    if (!note) return;

    const quizLinks =
      note.chapter <= 7
        ? `
          <a class="btn btn-sm btn-primary" href="chapter-${note.chapter}.html"><span class="mif-question"></span> Ch ${note.chapter} MCQ Quiz</a>
          <a class="btn btn-sm btn-secondary" href="section-b-${note.chapter}.html"><span class="mif-assignment"></span> Ch ${note.chapter} Section B</a>`
        : "";

    host.innerHTML = `
      <div class="hero-top" style="margin-bottom:14px;">
        <div>
          <div class="hero-pills">
            <span class="pill pill-primary">Chapter ${note.chapter} Study Notes</span>
          </div>
          <h1 style="margin:6px 0 0; font-size:1.4rem;">${Core.escapeHtml(note.title)}</h1>
        </div>
        <div class="toolbar-group">
          ${quizLinks}
        </div>
      </div>
      ${Core.formatBlockMarkdown(note.markdown)}
    `;
  }

  function init(data) {
    state.notes = data.notes || [];
    Core.applyTheme(state.progress, state.progress.theme || "light");
    Core.registerServiceWorker();
    resolveInitialChapter();
    renderNav();
    renderArticle();

    document.getElementById("themeToggleBtn").addEventListener("click", () => {
      Core.applyTheme(state.progress, state.progress.theme === "dark" ? "light" : "dark");
    });

    document.getElementById("notesNav").addEventListener("click", (e) => {
      const btn = e.target.closest(".chapter-item");
      if (!btn) return;
      state.activeChapter = Number(btn.dataset.ch);
      document.getElementById("notesSearch").value = "";
      history.replaceState(null, "", `#ch-${state.activeChapter}`);
      renderNav();
      renderArticle();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });

    document.getElementById("notesArticle").addEventListener("click", (e) => {
      const btn = e.target.closest(".open-note-btn");
      if (!btn) return;
      state.activeChapter = Number(btn.dataset.ch);
      document.getElementById("notesSearch").value = "";
      history.replaceState(null, "", `#ch-${state.activeChapter}`);
      renderNav();
      renderArticle();
    });

    document.getElementById("notesSearch").addEventListener("input", renderArticle);

    window.addEventListener("hashchange", () => {
      resolveInitialChapter();
      renderNav();
      renderArticle();
    });
  }

  if (window.IML302_NOTES) {
    init(window.IML302_NOTES);
  }
})();
