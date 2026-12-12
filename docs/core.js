(() => {
  const STORAGE_KEY = "iml302_exam_bank_v1";
  const DAY_MS = 24 * 60 * 60 * 1000;
  const SRS_INTERVAL_DAYS = [1, 3, 7, 14, 30];

  function detectPreferredTheme() {
    try {
      if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
        return "dark";
      }
    } catch (_) {}
    return "light";
  }

  function loadProgress() {
    const defaults = {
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
      tts: { autoRead: false, rate: 1.0, voiceURI: "" },
      theme: detectPreferredTheme(),
    };
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object") {
          return {
            ...defaults,
            ...parsed,
            mcqAnswers: parsed.mcqAnswers || {},
            mcqFirstCorrect: parsed.mcqFirstCorrect || {},
            mcqFlags: parsed.mcqFlags || {},
            mcqSrs: parsed.mcqSrs || {},
            secBNotes: parsed.secBNotes || {},
            secBScores: parsed.secBScores || {},
            secBFlags: parsed.secBFlags || {},
            secBRubric: parsed.secBRubric || {},
            secBManual: parsed.secBManual || {},
            examHistory: Array.isArray(parsed.examHistory) ? parsed.examHistory : [],
            flashcards: parsed.flashcards || {},
            positions: parsed.positions || {},
            tts: {
              autoRead: !!(parsed.tts && parsed.tts.autoRead),
              rate: (parsed.tts && Number(parsed.tts.rate)) || 1.0,
              voiceURI: (parsed.tts && parsed.tts.voiceURI) || "",
            },
            theme: parsed.theme || defaults.theme,
          };
        }
      }
    } catch (_) {}
    return defaults;
  }

  function saveProgress(progress) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
      return true;
    } catch (_) {
      return false;
    }
  }

  function applyTheme(progress, theme) {
    const resolved = theme === "dark" ? "dark" : "light";
    progress.theme = resolved;
    document.documentElement.setAttribute("data-theme", resolved);
    const metaTheme = document.querySelector('meta[name="theme-color"]');
    if (metaTheme) {
      metaTheme.setAttribute("content", resolved === "dark" ? "#0b1120" : "#1d4ed8");
    }
    saveProgress(progress);
  }

  function exportProgress(progress) {
    const payload = {
      app: "IML302 Exam Practice Hub",
      exportedAt: new Date().toISOString(),
      version: 1,
      progress,
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const dateStr = new Date().toISOString().slice(0, 10);
    const a = document.createElement("a");
    a.href = url;
    a.download = `iml302-progress-${dateStr}.json`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function importProgressFile(file, currentProgress, callback) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(String(reader.result || ""));
        const data = parsed && parsed.progress ? parsed.progress : parsed;
        if (!data || typeof data !== "object" || (!data.mcqAnswers && !data.secBScores && !data.flashcards)) {
          callback(new Error("Invalid IML302 progress file."));
          return;
        }
        const merged = {
          ...loadProgress(),
          ...data,
          mcqAnswers: data.mcqAnswers || {},
          mcqFirstCorrect: data.mcqFirstCorrect || {},
          mcqFlags: data.mcqFlags || {},
          mcqSrs: data.mcqSrs || {},
          secBNotes: data.secBNotes || {},
          secBScores: data.secBScores || {},
          secBFlags: data.secBFlags || {},
          secBRubric: data.secBRubric || {},
          secBManual: data.secBManual || {},
          examHistory: Array.isArray(data.examHistory) ? data.examHistory : [],
          flashcards: data.flashcards || {},
          theme: data.theme || currentProgress.theme || "light",
        };
        saveProgress(merged);
        callback(null, merged);
      } catch (err) {
        callback(err);
      }
    };
    reader.readAsText(file);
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

    withTokens = withTokens.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, label, href) => {
      const safeHref = /^(https?:\/\/|#|mailto:|[a-z0-9._/-]+\.html)/i.test(href.trim()) ? href.trim() : "#";
      const idx = tokens.length;
      tokens.push(`<a href="${escapeHtml(safeHref)}">${escapeHtml(label)}</a>`);
      return `@@TOK_${idx}@@`;
    });

    let html = escapeHtml(withTokens);
    html = html.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
    html = html.replace(/\*([^*\n]+?)\*/g, "<em>$1</em>");
    html = html.replace(/@@TOK_(\d+)@@/g, (_, idx) => tokens[Number(idx)] || "");
    return html;
  }

  function parseTableRow(line) {
    return line
      .trim()
      .replace(/^\|/, "")
      .replace(/\|$/, "")
      .split("|")
      .map((cell) => cell.trim());
  }

  function formatBlockMarkdown(raw) {
    const lines = String(raw || "").split(/\r?\n/);
    const out = [];
    let listDepth = 0;

    function closeLists() {
      while (listDepth > 0) {
        out.push("</ul>");
        listDepth -= 1;
      }
    }

    for (let i = 0; i < lines.length; i += 1) {
      const rawLine = lines[i];
      const trimmed = rawLine.trim();

      if (!trimmed || /^---+$/.test(trimmed)) {
        closeLists();
        continue;
      }

      // Markdown tables
      if (trimmed.startsWith("|") && i + 1 < lines.length && /^\|?[\s:-]+\|/.test(lines[i + 1].trim())) {
        closeLists();
        const headers = parseTableRow(trimmed);
        i += 2; // skip header + separator
        const rows = [];
        while (i < lines.length && lines[i].trim().startsWith("|")) {
          rows.push(parseTableRow(lines[i]));
          i += 1;
        }
        i -= 1;
        out.push(
          `<div class="md-table-wrap"><table class="md-table"><thead><tr>${headers
            .map((h) => `<th>${formatInlineMarkdown(h)}</th>`)
            .join("")}</tr></thead><tbody>${rows
            .map(
              (r) =>
                `<tr>${headers
                  .map((_, ci) => `<td>${formatInlineMarkdown(r[ci] || "")}</td>`)
                  .join("")}</tr>`
            )
            .join("")}</tbody></table></div>`
        );
        continue;
      }

      // Headings
      const hMatch = trimmed.match(/^(#{1,4})\s+(.*)$/);
      if (hMatch) {
        closeLists();
        const level = Math.min(4, Math.max(2, hMatch[1].length));
        const text = hMatch[2].trim();
        const idAttr = text
          .toLowerCase()
          .replace(/[^a-z0-9]+/g, "-")
          .replace(/^-|-$/g, "");
        out.push(`<h${level} id="${escapeHtml(idAttr)}">${formatInlineMarkdown(text)}</h${level}>`);
        continue;
      }

      // Blockquotes
      if (trimmed.startsWith(">")) {
        closeLists();
        const quoteLines = [trimmed.replace(/^>\s?/, "")];
        while (i + 1 < lines.length && lines[i + 1].trim().startsWith(">")) {
          i += 1;
          quoteLines.push(lines[i].trim().replace(/^>\s?/, ""));
        }
        out.push(`<blockquote>${quoteLines.map((l) => `<p>${formatInlineMarkdown(l)}</p>`).join("")}</blockquote>`);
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
        closeLists();
        out.push(`<p>${formatInlineMarkdown(trimmed)}</p>`);
      }
    }

    closeLists();
    return out.join("");
  }

  function mcqKey(chNum, qNum) {
    return `c${chNum}_a${qNum}`;
  }

  function secBKey(chNum, qNum) {
    return `c${chNum}_b${qNum}`;
  }

  function shuffleArray(arr) {
    const copy = arr.slice();
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  function hashString(str) {
    let h = 2166136261;
    for (let i = 0; i < str.length; i += 1) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return h >>> 0;
  }

  function mulberry32(seed) {
    let a = seed >>> 0;
    return function () {
      a = (a + 0x6d2b79f5) >>> 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function getOptionMapping(questionKey, salt = 0) {
    const letters = ["A", "B", "C", "D"];
    const rng = mulberry32(hashString(`${questionKey}::${salt}`));
    const perm = letters.slice();
    for (let i = perm.length - 1; i > 0; i -= 1) {
      const j = Math.floor(rng() * (i + 1));
      [perm[i], perm[j]] = [perm[j], perm[i]];
    }
    const displayToCanon = {};
    const canonToDisplay = {};
    letters.forEach((dispLetter, idx) => {
      const canonLetter = perm[idx];
      displayToCanon[dispLetter] = canonLetter;
      canonToDisplay[canonLetter] = dispLetter;
    });
    return { letters, displayToCanon, canonToDisplay };
  }

  function recordSrsResult(progress, key, isCorrect, nowMs = Date.now()) {
    if (!progress.mcqSrs) progress.mcqSrs = {};
    const prev = progress.mcqSrs[key] || { box: 0, wrongCount: 0 };
    if (isCorrect) {
      const nextBox = Math.min(SRS_INTERVAL_DAYS.length - 1, (prev.box || 0) + 1);
      progress.mcqSrs[key] = {
        box: nextBox,
        lastAt: nowMs,
        dueAt: nowMs + SRS_INTERVAL_DAYS[nextBox] * DAY_MS,
        wrongCount: prev.wrongCount || 0,
      };
    } else {
      progress.mcqSrs[key] = {
        box: 0,
        lastAt: nowMs,
        dueAt: nowMs + DAY_MS,
        wrongCount: (prev.wrongCount || 0) + 1,
      };
    }
  }

  function isSrsDue(progress, key, correctCanonAnswer, nowMs = Date.now()) {
    const srs = progress.mcqSrs && progress.mcqSrs[key];
    if (srs && typeof srs.dueAt === "number") {
      return srs.dueAt <= nowMs;
    }
    const ans = progress.mcqAnswers && progress.mcqAnswers[key];
    return !!(ans && correctCanonAnswer && ans !== correctCanonAnswer);
  }

  function isSecBMastered(score, marks) {
    return typeof score === "number" && marks > 0 && score / marks >= 0.7;
  }

  const STOP_WORDS = new Set([
    "about", "above", "across", "after", "against", "among", "answer", "because", "before",
    "between", "both", "could", "describe", "each", "either", "ensure", "every", "example",
    "explain", "first", "following", "from", "have", "identify", "includes", "including",
    "information", "into", "library", "libraries", "marks", "model", "more", "most", "must",
    "other", "patron", "patrons", "question", "reference", "service", "services", "should",
    "since", "some", "such", "than", "that", "their", "them", "then", "there", "these",
    "they", "this", "those", "through", "under", "used", "user", "users", "using", "what",
    "when", "where", "which", "while", "with", "within", "without", "would",
  ]);

  function extractKeyConcepts(rubric, modelAnswer) {
    const concepts = [];
    const seen = new Set();

    function addConcept(raw) {
      const clean = raw
        .replace(/^\([a-z0-9]+\)\s*/i, "")
        .replace(/\(\d+(?:\.\d+)?\s*(?:m|marks?)\b[^)]*\)/gi, "")
        .replace(/[*_`]/g, "")
        .replace(/[:;,.]+$/g, "")
        .trim();
      if (clean.length < 3) return;
      const norm = clean.toLowerCase();
      if (STOP_WORDS.has(norm) || seen.has(norm)) return;
      seen.add(norm);
      concepts.push(clean);
    }

    // 1. Bolded terms inside modelAnswer (highest signal concepts)
    const boldRe = /\*\*([^*\n]{3,48})\*\*/g;
    let m;
    while ((m = boldRe.exec(String(modelAnswer || ""))) !== null) {
      const inner = m[1].trim();
      if (/^\([a-z0-9]+\)/i.test(inner)) continue;
      addConcept(inner);
      if (concepts.length >= 12) break;
    }

    // 2. Key nouns from rubric headings
    if (concepts.length < 10 && Array.isArray(rubric)) {
      for (const item of rubric) {
        const cleaned = String(item.label || "")
          .replace(/^\([a-z0-9]+\)\s*/i, "")
          .replace(/\(\d+(?:\.\d+)?\s*(?:m|marks?)\b[^)]*\)/gi, "");
        const words = cleaned.split(/[^A-Za-z0-9+&/-]+/).filter((w) => w.length >= 5 && !STOP_WORDS.has(w.toLowerCase()));
        for (const w of words.slice(0, 2)) {
          addConcept(w);
          if (concepts.length >= 12) break;
        }
      }
    }
    return concepts.slice(0, 12);
  }

  function analyzeDraftKeywords(draftText, rubric, modelAnswer) {
    const concepts = extractKeyConcepts(rubric, modelAnswer);
    const hay = String(draftText || "").toLowerCase();
    const matched = [];
    const missing = [];

    for (const c of concepts) {
      const tokens = c
        .toLowerCase()
        .split(/[^a-z0-9+&]+/)
        .filter((t) => t.length >= 3 && !STOP_WORDS.has(t));
      const hit =
        hay.includes(c.toLowerCase()) ||
        (tokens.length > 0 && tokens.every((t) => hay.includes(t)));
      if (hit) matched.push(c);
      else missing.push(c);
    }
    return { concepts, matched, missing };
  }

  function formatSeconds(sec) {
    const s = Math.max(0, Math.floor(sec));
    const hrs = Math.floor(s / 3600);
    const mins = Math.floor((s % 3600) / 60);
    const secs = s % 60;
    if (hrs > 0) {
      return `${String(hrs).padStart(2, "0")}:${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
    }
    return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
  }

  function isShortcutBlocked(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return true;
    const t = e.target;
    if (!t) return false;
    const tag = t.tagName;
    if (tag === "TEXTAREA" || tag === "INPUT" || tag === "SELECT" || t.isContentEditable) {
      return true;
    }
    if (tag === "BUTTON" || tag === "A") {
      return e.key === "Enter" || e.key === " " || e.code === "Space";
    }
    return false;
  }

  function bindTablistKeyboard(tablistEl) {
    if (!tablistEl) return;
    tablistEl.addEventListener("keydown", (e) => {
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight" && e.key !== "Home" && e.key !== "End") return;
      const tabs = Array.from(tablistEl.querySelectorAll('[role="tab"]'));
      if (!tabs.length) return;
      const curIdx = tabs.indexOf(document.activeElement);
      if (curIdx === -1) return;
      e.preventDefault();
      let nextIdx = curIdx;
      if (e.key === "ArrowRight") nextIdx = (curIdx + 1) % tabs.length;
      else if (e.key === "ArrowLeft") nextIdx = (curIdx - 1 + tabs.length) % tabs.length;
      else if (e.key === "Home") nextIdx = 0;
      else if (e.key === "End") nextIdx = tabs.length - 1;
      tabs[nextIdx].focus();
      tabs[nextIdx].click();
    });
  }

  function registerServiceWorker() {
    if (
      typeof navigator !== "undefined" &&
      "serviceWorker" in navigator &&
      (location.protocol === "https:" || location.protocol === "http:")
    ) {
      navigator.serviceWorker.register("./sw.js").catch(() => {});
    }
  }

  function cleanTextForSpeech(raw) {
    let s = String(raw || "");
    s = s.replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g, (_, d, i) => d || i || "");
    s = s.replace(/\\frac\{([^}]*)\}\{([^}]*)\}/g, "$1 divided by $2");
    s = s.replace(/\\text\{([^}]*)\}/g, "$1");
    s = s.replace(/\\mathbf\{([^}]*)\}/g, "$1");
    s = s.replace(/\\times/g, " times ");
    s = s.replace(/\\%/g, " percent");
    s = s.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1");
    s = s.replace(/[*_`#>]/g, " ");
    s = s.replace(/≥/g, " at least ");
    s = s.replace(/≤/g, " at most ");
    s = s.replace(/→|—|·|\|/g, ", ");
    s = s.replace(/\s+/g, " ").trim();
    return s;
  }

  function buildMcqSpeechText(q, mapping, labelPrefix = `Question ${q.number}`) {
    const stem = cleanTextForSpeech(q.question);
    const opts = mapping.letters
      .map((disp) => {
        const canon = mapping.displayToCanon[disp];
        return `Option ${disp}: ${cleanTextForSpeech(q.options[canon])}.`;
      })
      .join(" ");
    return `${labelPrefix}. ${stem} ${opts}`;
  }

  function buildSecBSpeechText(q, headerLabel) {
    const body = cleanTextForSpeech(q.body);
    return `${cleanTextForSpeech(headerLabel)}. Worth ${q.marks} marks. ${body}`;
  }

  const ttsState = {
    activeId: null,
    listeners: new Set(),
  };

  function notifyTts() {
    ttsState.listeners.forEach((cb) => {
      try {
        cb(ttsState.activeId);
      } catch (_) {}
    });
  }

  const tts = {
    isSupported() {
      return typeof window !== "undefined" && "speechSynthesis" in window && "SpeechSynthesisUtterance" in window;
    },
    getActiveId() {
      return ttsState.activeId;
    },
    subscribe(cb) {
      ttsState.listeners.add(cb);
      return () => ttsState.listeners.delete(cb);
    },
    getVoices() {
      if (!this.isSupported()) return [];
      const all = window.speechSynthesis.getVoices() || [];
      const en = all.filter((v) => /^en\b/i.test(v.lang));
      const pool = en.length ? en : all;
      return pool.slice().sort((a, b) => {
        const score = (v) => {
          let sc = 0;
          if (/natural|neural|online/i.test(v.name)) sc += 4;
          if (/en-(MY|SG|GB|US)/i.test(v.lang)) sc += 2;
          if (/google|microsoft/i.test(v.name)) sc += 1;
          return sc;
        };
        return score(b) - score(a);
      });
    },
    stop() {
      if (!this.isSupported()) return;
      try {
        window.speechSynthesis.cancel();
      } catch (_) {}
      if (ttsState.activeId !== null) {
        ttsState.activeId = null;
        notifyTts();
      }
    },
    speak(id, text, prefs = {}) {
      if (!this.isSupported()) return false;
      const cleaned = cleanTextForSpeech(text);
      if (!cleaned) return false;
      try {
        window.speechSynthesis.cancel();
      } catch (_) {}
      const utt = new window.SpeechSynthesisUtterance(cleaned);
      const voices = this.getVoices();
      const chosen =
        (prefs.voiceURI && voices.find((v) => v.voiceURI === prefs.voiceURI)) ||
        voices[0] ||
        null;
      if (chosen) utt.voice = chosen;
      utt.lang = (chosen && chosen.lang) || "en-US";
      utt.rate = Math.min(2, Math.max(0.6, Number(prefs.rate) || 1.0));
      utt.pitch = 1.0;

      ttsState.activeId = id;
      notifyTts();

      const clearIfActive = () => {
        if (ttsState.activeId === id) {
          ttsState.activeId = null;
          notifyTts();
        }
      };
      utt.onend = clearIfActive;
      utt.onerror = clearIfActive;
      window.speechSynthesis.speak(utt);
      return true;
    },
    toggle(id, text, prefs = {}) {
      if (ttsState.activeId === id) {
        this.stop();
        return false;
      }
      return this.speak(id, text, prefs);
    },
    populateSelect(selectEl, savedVoiceURI) {
      if (!selectEl) return;
      if (!this.isSupported()) {
        selectEl.innerHTML = `<option value="">Voice unavailable</option>`;
        selectEl.disabled = true;
        return;
      }
      const voices = this.getVoices();
      if (!voices.length) {
        selectEl.innerHTML = `<option value="">Default Browser Voice</option>`;
        return;
      }
      selectEl.innerHTML =
        `<option value="">Auto English Voice</option>` +
        voices
          .slice(0, 24)
          .map(
            (v) =>
              `<option value="${escapeHtml(v.voiceURI)}">${escapeHtml(v.name)} (${escapeHtml(v.lang)})</option>`
          )
          .join("");
      if (savedVoiceURI && voices.some((v) => v.voiceURI === savedVoiceURI)) {
        selectEl.value = savedVoiceURI;
      }
    },
  };

  if (typeof window !== "undefined") {
    window.addEventListener("beforeunload", () => tts.stop());
  }

  window.IML302Core = {
    STORAGE_KEY,
    loadProgress,
    saveProgress,
    applyTheme,
    exportProgress,
    importProgressFile,
    escapeHtml,
    formatLatexInline,
    formatInlineMarkdown,
    formatBlockMarkdown,
    mcqKey,
    secBKey,
    shuffleArray,
    getOptionMapping,
    recordSrsResult,
    isSrsDue,
    isSecBMastered,
    analyzeDraftKeywords,
    formatSeconds,
    isShortcutBlocked,
    bindTablistKeyboard,
    registerServiceWorker,
    cleanTextForSpeech,
    buildMcqSpeechText,
    buildSecBSpeechText,
    tts,
  };
})();
