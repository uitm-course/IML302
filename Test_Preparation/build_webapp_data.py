"""Parse all Chapter 1-7 exhaustive exam markdown papers, flashcards, and study notes into JS bundles for the web app."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAM_DIR = ROOT / "Test_Preparation"
NOTES_DIR = EXAM_DIR / "Study_Notes"
OUT_DIR = ROOT / "docs" / "data"

CHAPTER_META = {
    1: {
        "title": "Introduction to Reference and Information Services",
        "shortTitle": "Intro to Reference Services",
        "clo": "CLO1",
    },
    2: {
        "title": "Electronic Resources for Reference Services",
        "shortTitle": "Electronic Resources",
        "clo": "CLO1",
    },
    3: {
        "title": "Evaluation of Reference Services",
        "shortTitle": "Evaluation of Reference",
        "clo": "CLO1",
    },
    4: {
        "title": "Ready Reference Sources: Handbooks, Manuals & Directories",
        "shortTitle": "Ready Reference Sources",
        "clo": "CLO1",
    },
    5: {
        "title": "Search Strategy & Information Retrieval",
        "shortTitle": "Search Strategy",
        "clo": "CLO1",
    },
    6: {
        "title": "Reference & Social Media vs. Traditional Library Analytics",
        "shortTitle": "Social Media vs Traditional",
        "clo": "CLO2",
    },
    7: {
        "title": "Seven Layers of Reference and Social Media Analytics",
        "shortTitle": "Seven Layers of SMA",
        "clo": "CLO2 & CLO3",
    },
}

HEAD_THEME_SNIPPET = """  <script>
    (function(){try{var r=localStorage.getItem("iml302_exam_bank_v1"),t=r&&JSON.parse(r).theme;if(!t&&window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches)t="dark";document.documentElement.setAttribute("data-theme",t==="dark"?"dark":"light");}catch(_){}})();
  </script>"""

HEAD_PWA_META = """  <meta name="description" content="Interactive IML302 exam practice bank: MCQs with explanations, Section B rubric self-grading, timed exam simulation, flashcards, and study notes." />
  <meta name="theme-color" content="#1d4ed8" />
  <link rel="icon" href="icon.svg" type="image/svg+xml" />
  <link rel="manifest" href="manifest.webmanifest" />"""


def parse_section_a_questions(sec_a_text: str) -> list[dict]:
    """Extract all Section A MCQs, preserving topic subheadings."""
    lines = sec_a_text.splitlines()
    current_topic = "General"
    questions: list[dict] = []
    i = 0
    q_header_re = re.compile(r"^\*\*(\d+)\.\*\*\s*(.*)$")
    opt_re = re.compile(r"^([A-D])\)\s*(.*)$")

    while i < len(lines):
        line = lines[i].rstrip()
        if line.startswith("### "):
            current_topic = line[4:].strip()
            i += 1
            continue

        m = q_header_re.match(line)
        if m:
            q_num = int(m.group(1))
            q_lines = [m.group(2).strip()] if m.group(2).strip() else []
            i += 1
            while i < len(lines) and not opt_re.match(lines[i].rstrip()):
                s = lines[i].rstrip()
                if s:
                    q_lines.append(s)
                i += 1

            options = {}
            while i < len(lines):
                om = opt_re.match(lines[i].rstrip())
                if not om:
                    break
                opt_key = om.group(1)
                opt_lines = [om.group(2).strip()]
                i += 1
                while (
                    i < len(lines)
                    and lines[i].strip() != ""
                    and not opt_re.match(lines[i].rstrip())
                    and not q_header_re.match(lines[i].rstrip())
                    and not lines[i].startswith("### ")
                ):
                    opt_lines.append(lines[i].strip())
                    i += 1
                options[opt_key] = " ".join(opt_lines).strip()

            assert set(options.keys()) == {"A", "B", "C", "D"}, (
                f"MCQ {q_num} missing options: {options}"
            )
            questions.append(
                {
                    "number": q_num,
                    "topic": current_topic,
                    "question": "\n".join(q_lines).strip(),
                    "options": options,
                }
            )
            continue
        i += 1
    return questions


def parse_section_a_answers(ans_a_text: str) -> dict[int, dict]:
    """Extract Section A answer key mapping question number -> letter + explanation."""
    answers: dict[int, dict] = {}
    ans_re = re.compile(r"^(\d+)\.\s+\*\*([A-D])\*\*\s*(?:\((.*)\))?\s*$")
    for raw in ans_a_text.splitlines():
        line = raw.strip()
        m = ans_re.match(line)
        if m:
            num = int(m.group(1))
            letter = m.group(2)
            expl = (m.group(3) or "").strip()
            answers[num] = {"answer": letter, "explanation": expl}
    return answers


def parse_section_b_questions(sec_b_text: str) -> list[dict]:
    """Extract all Section B structured questions."""
    parts = re.split(r"^###\s+Question\s+(\d+):\s*(.+?)\s*$", sec_b_text, flags=re.M)
    questions: list[dict] = []
    for idx in range(1, len(parts), 3):
        num = int(parts[idx])
        raw_title = parts[idx + 1].strip()
        body = parts[idx + 2].strip()
        title_clean = re.sub(r"\s*\(\d+\s*Marks?\)\s*$", "", raw_title, flags=re.I)
        marks_match = re.search(r"\((\d+)\s*Marks?\)", raw_title, flags=re.I)
        marks = int(marks_match.group(1)) if marks_match else 10
        body = re.sub(r"\n?---+\s*$", "", body).strip()
        questions.append(
            {
                "number": num,
                "title": title_clean,
                "marks": marks,
                "body": body,
            }
        )
    return questions


def parse_section_b_answers(ans_b_text: str) -> dict[int, str]:
    """Extract Section B model answers keyed by question number."""
    parts = re.split(r"^####\s+Question\s+(\d+).*$", ans_b_text, flags=re.M)
    answers: dict[int, str] = {}
    for idx in range(1, len(parts), 2):
        num = int(parts[idx])
        body = re.sub(r"\n?---+\s*$", "", parts[idx + 1]).strip()
        answers[num] = body
    return answers


def parse_rubric_parts(model_answer: str, total_marks: int) -> list[dict]:
    """Extract top-level sub-part rubric items like (a) ... (4m) from a Section B model answer."""
    parts: list[dict] = []
    pat = re.compile(
        r"^(?:\*|-)\s+\*\*(\([a-z0-9]+\)\s+[^\n]+?)(?::\*\*|\*\*(?:\s|$))",
        flags=re.M | re.I,
    )
    for m in pat.finditer(model_answer):
        raw_label = m.group(1).strip().rstrip(":")
        mm = re.search(r"\((\d+(?:\.\d+)?)\s*(?:m|marks?)\b", raw_label, flags=re.I)
        marks = float(mm.group(1)) if mm else None
        parts.append({"label": raw_label, "marks": marks})

    if not parts:
        return [{"label": f"Full Answer ({total_marks}m)", "marks": float(total_marks)}]

    known = sum(p["marks"] for p in parts if p["marks"] is not None)
    missing = [p for p in parts if p["marks"] is None]
    if missing:
        rem = max(0.0, float(total_marks) - known)
        each = round(rem / len(missing), 2) if rem > 0 else round(total_marks / len(parts), 2)
        for p in missing:
            p["marks"] = each
    return parts


def build_all() -> dict:
    """Parse all 7 chapter markdown files and return bundled dataset."""
    expl_path = EXAM_DIR / "mcq_explanations.json"
    rich_expls: dict[str, str] = {}
    if expl_path.exists():
        rich_expls = json.loads(expl_path.read_text(encoding="utf-8"))

    wrong_expls: dict[str, dict[str, str]] = {}
    for ch_idx in range(1, 8):
        w_path = EXAM_DIR / f"wrong_explanations_ch{ch_idx}.json"
        if w_path.exists():
            wrong_expls.update(json.loads(w_path.read_text(encoding="utf-8")))

    chapters = []
    total_mcqs = 0
    total_sec_b = 0
    total_marks = 0

    for ch_num in range(1, 8):
        md_path = EXAM_DIR / f"Chapter_0{ch_num}_Exhaustive_Exam_Paper.md"
        text = md_path.read_text(encoding="utf-8")

        sec_a_raw = text.split("## SECTION A:")[1].split("## SECTION B:")[0]
        sec_b_raw = text.split("## SECTION B:")[1].split("## COMPLETE MODEL ANSWERS")[0]
        ans_raw = text.split("## COMPLETE MODEL ANSWERS")[1]

        ans_a_raw, ans_b_raw = ans_raw.split("### Section B Model Answers")

        mcqs = parse_section_a_questions(sec_a_raw)
        mcq_keys = parse_section_a_answers(ans_a_raw)
        assert len(mcqs) == len(mcq_keys), (
            f"Ch {ch_num}: {len(mcqs)} MCQs vs {len(mcq_keys)} keys"
        )
        for q in mcqs:
            num = q["number"]
            assert num in mcq_keys, f"Ch {ch_num}: missing key for Q{num}"
            q["answer"] = mcq_keys[num]["answer"]
            override_key = f"c{ch_num}_a{num}"
            q["explanation"] = rich_expls.get(override_key, mcq_keys[num]["explanation"])
            w_map = wrong_expls.get(override_key, {})
            expected_wrong = {"A", "B", "C", "D"} - {q["answer"]}
            assert set(w_map.keys()) == expected_wrong, (
                f"{override_key}: wrongExplanations keys {set(w_map.keys())} != {expected_wrong}"
            )
            assert all(isinstance(w_map[k], str) and len(w_map[k].strip()) >= 15 for k in expected_wrong), (
                f"{override_key}: empty or short wrong explanation"
            )
            q["wrongExplanations"] = w_map

        sec_b_qs = parse_section_b_questions(sec_b_raw)
        sec_b_ans = parse_section_b_answers(ans_b_raw)
        assert len(sec_b_qs) == len(sec_b_ans), (
            f"Ch {ch_num}: {len(sec_b_qs)} Sec B vs {len(sec_b_ans)} answers"
        )
        for q in sec_b_qs:
            num = q["number"]
            assert num in sec_b_ans and sec_b_ans[num], (
                f"Ch {ch_num}: missing Sec B answer for Q{num}"
            )
            q["modelAnswer"] = sec_b_ans[num]
            q["rubric"] = parse_rubric_parts(q["modelAnswer"], q["marks"])
            rubric_sum = sum(float(item["marks"] or 0) for item in q["rubric"])
            assert abs(rubric_sum - q["marks"]) <= 0.01, (
                f"Ch {ch_num} Sec B Q{num}: rubric sum {rubric_sum} != {q['marks']}"
            )

        sec_a_marks = len(mcqs)
        sec_b_marks = sum(q["marks"] for q in sec_b_qs)
        ch_marks = sec_a_marks + sec_b_marks

        topics = []
        for q in mcqs:
            if q["topic"] not in topics:
                topics.append(q["topic"])

        meta = CHAPTER_META[ch_num]
        chapters.append(
            {
                "chapter": ch_num,
                "title": meta["title"],
                "shortTitle": meta["shortTitle"],
                "clo": meta["clo"],
                "sourceFile": f"Test_Preparation/{md_path.name}",
                "stats": {
                    "mcqCount": len(mcqs),
                    "secBCount": len(sec_b_qs),
                    "secAMarks": sec_a_marks,
                    "secBMarks": sec_b_marks,
                    "totalMarks": ch_marks,
                },
                "topics": topics,
                "sectionA": mcqs,
                "sectionB": sec_b_qs,
            }
        )
        total_mcqs += len(mcqs)
        total_sec_b += len(sec_b_qs)
        total_marks += ch_marks

    return {
        "course": {
            "code": "IML302",
            "name": "Digital Reference and Information Analytics",
            "institution": "UiTM Cawangan Kedah",
            "semester": "20264",
            "lecturer": "Dr. Sharunizam Bin Shari",
        },
        "summary": {
            "chapterCount": len(chapters),
            "totalMcqs": total_mcqs,
            "totalSecB": total_sec_b,
            "totalMarks": total_marks,
        },
        "chapters": chapters,
    }


def build_hub_summary(data: dict) -> dict:
    """Create a lightweight summary payload for the hub page (avoids loading 740 KB exams.js)."""
    chapters = []
    for ch in data["chapters"]:
        chapters.append(
            {
                "chapter": ch["chapter"],
                "title": ch["title"],
                "shortTitle": ch["shortTitle"],
                "clo": ch["clo"],
                "stats": ch["stats"],
                "topics": ch["topics"],
                "mcqs": [
                    {"n": q["number"], "t": q["topic"], "a": q["answer"]}
                    for q in ch["sectionA"]
                ],
                "secB": [
                    {"n": q["number"], "m": q["marks"]}
                    for q in ch["sectionB"]
                ],
            }
        )
    return {
        "course": data["course"],
        "summary": data["summary"],
        "chapters": chapters,
    }


def build_flashcards() -> dict:
    """Parse Test_Preparation/Flashcards.csv into structured flashcard items."""
    csv_path = EXAM_DIR / "Flashcards.csv"
    cards = []
    if csv_path.exists():
        with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader, start=1):
                cards.append(
                    {
                        "id": f"fc_{idx}",
                        "term": (row.get("Term") or "").strip(),
                        "definition": (row.get("Definition") or "").strip(),
                        "chapter": int((row.get("Chapter") or "1").strip()),
                        "difficulty": (row.get("Difficulty") or "Medium").strip(),
                    }
                )
    return {"total": len(cards), "cards": cards}


def build_study_notes() -> dict:
    """Bundle Test_Preparation/Study_Notes/01..08_*.md for in-app study notes reader."""
    notes = []
    if NOTES_DIR.exists():
        for md_path in sorted(NOTES_DIR.glob("[0-9][0-9]_*.md")):
            m = re.match(r"^(\d+)_", md_path.name)
            ch_num = int(m.group(1)) if m else len(notes) + 1
            raw = md_path.read_text(encoding="utf-8")
            first_h1 = next(
                (line[2:].strip() for line in raw.splitlines() if line.startswith("# ")),
                md_path.stem,
            )
            # Strip top H1 & relative asset links block to keep article clean
            body_lines = []
            for line in raw.splitlines():
                if line.startswith("# ") and line[2:].strip() == first_h1:
                    continue
                if "**Media Assets:**" in line:
                    continue
                body_lines.append(line)
            notes.append(
                {
                    "chapter": ch_num,
                    "title": first_h1,
                    "file": f"Test_Preparation/Study_Notes/{md_path.name}",
                    "markdown": "\n".join(body_lines).strip(),
                }
            )
    return {"total": len(notes), "notes": notes}


def run_qa_checks(data: dict) -> None:
    """Verify option-shuffle safety and report canonical key/length bias warnings."""
    letter_ref_re = re.compile(r"\b(?:option|answer|choice)\s*\(?[ABCD]\b|\([ABCD]\)", re.I)
    pos_opt_re = re.compile(
        r"\b(?:all|none|both)\s+of\s+the\s+(?:above|following|options)\b|\b[A-D]\s+and\s+[A-D]\b|\boption\s+[A-D]\b",
        re.I,
    )
    overall_keys = Counter()
    overall_longest = 0
    overall_count = 0

    for ch in data["chapters"]:
        ch_num = ch["chapter"]
        ch_keys = Counter()
        longest_hits = 0
        for q in ch["sectionA"]:
            ch_keys[q["answer"]] += 1
            overall_keys[q["answer"]] += 1
            overall_count += 1
            longest_key = max(q["options"], key=lambda k: len(q["options"][k]))
            if longest_key == q["answer"]:
                longest_hits += 1
                overall_longest += 1

            assert not letter_ref_re.search(q["explanation"]), (
                f"Ch {ch_num} Q{q['number']}: explanation contains hardcoded letter ref"
            )
            for k, v in q["wrongExplanations"].items():
                assert not letter_ref_re.search(v), (
                    f"Ch {ch_num} Q{q['number']} wrongExplanation[{k}] contains hardcoded letter ref"
                )
            for k, v in q["options"].items():
                assert not pos_opt_re.search(v), (
                    f"Ch {ch_num} Q{q['number']} option {k} uses positional wording: {v}"
                )

        max_share = max(ch_keys.values()) / len(ch["sectionA"])
        long_share = longest_hits / len(ch["sectionA"])
        if max_share > 0.40 or long_share > 0.50:
            print(
                f"[QA Notice] Ch {ch_num}: canonical key dist={dict(sorted(ch_keys.items()))} "
                f"(max={max_share:.0%}), longest-is-answer={long_share:.0%} "
                "-> mitigated at runtime via deterministic A-D option shuffle."
            )

    print(
        f"[QA Summary] {overall_count} MCQs verified safe for option shuffling. "
        f"Canonical key dist={dict(sorted(overall_keys.items()))}, "
        f"longest-is-answer={overall_longest}/{overall_count} ({overall_longest / overall_count:.0%})."
    )


def render_section_b_html(ch: dict) -> str:
    """Render a standalone interactive Section B Structured practice page for one chapter."""
    num = ch["chapter"]
    title = ch["title"]
    clo = ch["clo"]
    q_count = ch["stats"]["secBCount"]
    total_marks = ch["stats"]["secBMarks"]
    prev_link = (
        f'<a class="btn btn-sm btn-ghost" href="section-b-{num - 1}.html"><span class="mif-chevron-left"></span> Ch {num - 1}</a>'
        if num > 1
        else ""
    )
    next_link = (
        f'<a class="btn btn-sm btn-ghost" href="section-b-{num + 1}.html">Ch {num + 1} <span class="mif-chevron-right"></span></a>'
        if num < 7
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>IML302 Chapter {num} Section B Structured — {title}</title>
{HEAD_PWA_META}
{HEAD_THEME_SNIPPET}
  <link rel="stylesheet" href="vendor/metro/css/metro-all.min.css" />
  <link rel="stylesheet" href="styles.css" />
</head>
<body data-chapter="{num}">
  <div class="quiz-page">
    <header class="quiz-topbar">
      <div class="topbar-left">
        <a class="btn btn-sm btn-secondary" href="index.html"><span class="mif-home"></span> All Chapters</a>
        {prev_link}
        {next_link}
      </div>
      <div class="topbar-right">
        <a class="btn btn-sm btn-secondary" href="chapter-{num}.html"><span class="mif-question"></span> Ch {num} MCQ Quiz</a>
        <a class="btn btn-sm btn-ghost" href="notes.html#ch-{num}"><span class="mif-open-book"></span> Study Notes</a>
        <a class="btn btn-sm btn-ghost" href="study-bank.html"><span class="mif-magic-wand"></span> Mock Mixer</a>
        <button id="themeToggleBtn" class="btn btn-sm btn-ghost" type="button"><span class="mif-contrast"></span> Theme</button>
      </div>
    </header>

    <section class="chapter-hero">
      <div class="hero-top">
        <div>
          <div class="hero-pills">
            <span class="pill pill-accent"><span class="mif-assignment"></span> Chapter {num} · Section B Structured</span>
            <span class="pill pill-neutral">{clo}</span>
            <span class="pill pill-primary"><span class="mif-trophy"></span> {q_count} Questions · {total_marks} Marks</span>
          </div>
          <h2>{title}</h2>
        </div>

        <div class="timer-box" aria-label="Study Timer">
          <span class="mif-alarm"></span>
          <span id="timerDisplay" class="timer-display">00:00</span>
          <div class="timer-controls">
            <button id="timerToggleBtn" class="btn btn-sm btn-secondary" type="button"><span class="mif-play"></span> Start</button>
            <button id="timerResetBtn" class="btn btn-sm btn-ghost" type="button"><span class="mif-refresh"></span> Reset</button>
          </div>
        </div>
      </div>

      <div class="scoreboard quiz-scoreboard">
        <div class="stat-box">
          <span class="stat-label">Self-Score</span>
          <strong id="statScore" class="stat-value">0 / {total_marks}</strong>
          <span id="statGraded" class="stat-sub">0 / {q_count} graded</span>
        </div>
        <div class="stat-box">
          <span class="stat-label">Mastered (≥70%)</span>
          <strong id="statMastered" class="stat-value">0 / {q_count}</strong>
          <span class="stat-sub">Target threshold</span>
        </div>
        <div class="stat-box">
          <span class="stat-label">Needs Review (&lt;70%)</span>
          <strong id="statWeak" class="stat-value">0</strong>
          <span class="stat-sub">Re-practice list</span>
        </div>
        <div class="stat-box">
          <span class="stat-label">Mastery / Flagged</span>
          <strong id="statPct" class="stat-value">0%</strong>
          <span class="stat-sub"><span id="statFlagged">0</span> flagged</span>
        </div>
      </div>
    </section>

    <div class="toolbar">
      <div class="toolbar-group">
        <select id="statusFilter" class="input input-sm" aria-label="Filter Section B">
          <option value="all">All Questions ({q_count})</option>
          <option value="ungraded">Ungraded Only</option>
          <option value="weak">Needs Review (&lt;70%)</option>
          <option value="mastered">Mastered (≥70%)</option>
          <option value="flagged">Flagged Only</option>
        </select>
        <input id="searchInput" class="input input-sm" type="search" placeholder="Search Chapter {num} Section B..." aria-label="Search Structured Questions" />
      </div>

      <div class="toolbar-group">
        <label class="toggle-chip" title="Show all questions as a scrollable list">
          <input id="listModeChk" type="checkbox" />
          <span>List View</span>
        </label>
        <label class="toggle-chip" title="Automatically read question aloud">
          <input id="autoReadChk" type="checkbox" />
          <span><span class="mif-volume-high"></span> Auto-Read</span>
        </label>
        <select id="ttsRateSelect" class="input input-sm" aria-label="Voice speed" title="Reading speed">
          <option value="0.85">0.85×</option>
          <option value="1" selected>1.0×</option>
          <option value="1.15">1.15×</option>
          <option value="1.3">1.3×</option>
        </select>
        <button id="revealAllBtn" class="btn btn-sm btn-secondary hidden" type="button"><span class="mif-eye"></span> Reveal All</button>
        <button id="hideAllBtn" class="btn btn-sm btn-ghost hidden" type="button"><span class="mif-cancel"></span> Hide All</button>
        <button id="resetBtn" class="btn btn-sm btn-ghost" type="button"><span class="mif-refresh"></span> Reset B</button>
      </div>
    </div>

    <div id="focusNav" class="focus-nav">
      <div class="focus-nav-row">
        <button id="prevBtn" class="btn btn-sm btn-secondary" type="button"><span class="mif-chevron-left"></span> Previous</button>
        <span id="focusCounter" class="focus-counter">Question 1 of {q_count}</span>
        <button id="nextBtn" class="btn btn-sm btn-primary" type="button">Next Question <span class="mif-chevron-right"></span></button>
      </div>
      <div class="progress-track quiz-progress-track">
        <div id="quizProgressBar" class="progress-fill" style="width: 0%"></div>
      </div>
    </div>

    <div id="secBList" class="question-list"></div>
    <div id="secBCompleteCard" class="quiz-complete hidden"></div>
  </div>

  <script src="core.js"></script>
  <script src="data/section-b-{num}.js"></script>
  <script src="section-b.js"></script>
</body>
</html>
"""


def render_chapter_html(ch: dict) -> str:
    """Render a standalone interactive MCQ quiz HTML page for one chapter."""
    num = ch["chapter"]
    title = ch["title"]
    clo = ch["clo"]
    mcq_count = ch["stats"]["mcqCount"]
    prev_link = (
        f'<a class="btn btn-sm btn-ghost" href="chapter-{num - 1}.html"><span class="mif-chevron-left"></span> Ch {num - 1}</a>'
        if num > 1
        else ""
    )
    next_link = (
        f'<a class="btn btn-sm btn-ghost" href="chapter-{num + 1}.html">Ch {num + 1} <span class="mif-chevron-right"></span></a>'
        if num < 7
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>IML302 Chapter {num} MCQ Quiz — {title}</title>
{HEAD_PWA_META}
{HEAD_THEME_SNIPPET}
  <link rel="stylesheet" href="vendor/metro/css/metro-all.min.css" />
  <link rel="stylesheet" href="styles.css" />
</head>
<body data-chapter="{num}">
  <div class="quiz-page">
    <header class="quiz-topbar">
      <div class="topbar-left">
        <a class="btn btn-sm btn-secondary" href="index.html"><span class="mif-home"></span> All Chapters</a>
        {prev_link}
        {next_link}
      </div>
      <div class="topbar-right">
        <a class="btn btn-sm btn-secondary" href="section-b-{num}.html"><span class="mif-assignment"></span> Ch {num} Section B</a>
        <a class="btn btn-sm btn-ghost" href="notes.html#ch-{num}"><span class="mif-open-book"></span> Study Notes</a>
        <a class="btn btn-sm btn-ghost" href="study-bank.html"><span class="mif-magic-wand"></span> Mock Mixer</a>
        <button id="themeToggleBtn" class="btn btn-sm btn-ghost" type="button"><span class="mif-contrast"></span> Theme</button>
      </div>
    </header>

    <section class="chapter-hero">
      <div class="hero-top">
        <div>
          <div class="hero-pills">
            <span class="pill pill-primary"><span class="mif-question"></span> Chapter {num} MCQ Quiz</span>
            <span class="pill pill-neutral">{clo}</span>
            <span class="pill pill-accent"><span class="mif-list-numbered"></span> {mcq_count} Questions</span>
          </div>
          <h2>{title}</h2>
        </div>

        <div class="timer-box" aria-label="Quiz Timer">
          <span class="mif-alarm"></span>
          <span id="timerDisplay" class="timer-display">00:00</span>
          <div class="timer-controls">
            <button id="timerToggleBtn" class="btn btn-sm btn-secondary" type="button"><span class="mif-play"></span> Start</button>
            <button id="timerResetBtn" class="btn btn-sm btn-ghost" type="button"><span class="mif-refresh"></span> Reset</button>
          </div>
        </div>
      </div>

      <div class="scoreboard quiz-scoreboard">
        <div class="stat-box">
          <span class="stat-label">Score</span>
          <strong id="statScore" class="stat-value">0 / {mcq_count}</strong>
          <span id="statAnswered" class="stat-sub">0 / {mcq_count} answered</span>
        </div>
        <div class="stat-box">
          <span class="stat-label">Accuracy</span>
          <strong id="statAccuracy" class="stat-value">0%</strong>
          <span class="stat-sub">Of answered</span>
        </div>
        <div class="stat-box">
          <span class="stat-label">Not Correct</span>
          <strong id="statWrong" class="stat-value">0</strong>
          <span class="stat-sub">To review</span>
        </div>
        <div class="stat-box">
          <span class="stat-label">Mastery / Flagged</span>
          <strong id="statMastery" class="stat-value">0%</strong>
          <span class="stat-sub"><span id="statFlagged">0</span> flagged</span>
        </div>
      </div>
    </section>

    <div id="drillBanner" class="session-banner hidden"></div>

    <div class="toolbar">
      <div class="toolbar-group">
        <select id="topicFilter" class="input input-sm" aria-label="Filter by topic">
          <option value="all">All Topics</option>
        </select>
        <select id="statusFilter" class="input input-sm" aria-label="Filter by status">
          <option value="all">All Status</option>
          <option value="unanswered">Unanswered</option>
          <option value="correct">Correct</option>
          <option value="wrong">Not Correct</option>
          <option value="flagged">Flagged</option>
        </select>
        <input id="searchInput" class="input input-sm" type="search" placeholder="Search Chapter {num} MCQs..." aria-label="Search MCQs" />
      </div>

      <div class="toolbar-group">
        <label class="toggle-chip" title="Show all questions as a scrollable list">
          <input id="listModeChk" type="checkbox" />
          <span>List View</span>
        </label>
        <label class="toggle-chip" title="Automatically read question aloud when navigating">
          <input id="autoReadChk" type="checkbox" />
          <span><span class="mif-volume-high"></span> Auto-Read</span>
        </label>
        <select id="ttsRateSelect" class="input input-sm" aria-label="Voice speed" title="Reading speed">
          <option value="0.85">0.85×</option>
          <option value="1" selected>1.0×</option>
          <option value="1.15">1.15×</option>
          <option value="1.3">1.3×</option>
        </select>
        <select id="ttsVoiceSelect" class="input input-sm voice-select" aria-label="Voice" title="Select reading voice"></select>
        <button id="shuffleBtn" class="btn btn-sm btn-secondary" type="button"><span class="mif-shuffle"></span> Shuffle</button>
        <button id="resetBtn" class="btn btn-sm btn-ghost" type="button"><span class="mif-refresh"></span> Reset Quiz</button>
      </div>
    </div>

    <div id="focusNav" class="focus-nav">
      <div class="focus-nav-row">
        <button id="prevBtn" class="btn btn-sm btn-secondary" type="button"><span class="mif-chevron-left"></span> Previous</button>
        <span id="focusCounter" class="focus-counter">Question 1 of {mcq_count}</span>
        <button id="nextBtn" class="btn btn-sm btn-primary" type="button">Next Question <span class="mif-chevron-right"></span></button>
      </div>
      <div class="progress-track quiz-progress-track">
        <div id="quizProgressBar" class="progress-fill" style="width: 0%"></div>
      </div>
    </div>

    <div id="mcqList" class="question-list"></div>
    <div id="quizCompleteCard" class="quiz-complete hidden"></div>
  </div>

  <script src="core.js"></script>
  <script src="data/chapter-{num}.js"></script>
  <script src="quiz.js"></script>
</body>
</html>
"""


def main() -> None:
    data = build_all()
    run_qa_checks(data)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    docs_root = ROOT / "docs"

    # Remove stale duplicate .json files in docs/data/ (all pages load .js synchronously offline/online)
    for old_json in OUT_DIR.glob("*.json"):
        old_json.unlink()

    exams_json = json.dumps(data, ensure_ascii=False, indent=2)
    (OUT_DIR / "exams.js").write_text(
        "// Auto-generated from Test_Preparation/Chapter_01..07_Exhaustive_Exam_Paper.md\n"
        f"window.IML302_EXAMS = {exams_json};\n",
        encoding="utf-8",
    )

    hub_summary = build_hub_summary(data)
    (OUT_DIR / "hub-summary.js").write_text(
        "// Lightweight hub summary payload (auto-generated)\n"
        f"window.IML302_HUB = {json.dumps(hub_summary, ensure_ascii=False)};\n",
        encoding="utf-8",
    )

    flashcards = build_flashcards()
    (OUT_DIR / "flashcards.js").write_text(
        "// Auto-generated from Test_Preparation/Flashcards.csv\n"
        f"window.IML302_FLASHCARDS = {json.dumps(flashcards, ensure_ascii=False, indent=2)};\n",
        encoding="utf-8",
    )

    notes = build_study_notes()
    (OUT_DIR / "notes.js").write_text(
        "// Auto-generated from Test_Preparation/Study_Notes/01..08_*.md\n"
        f"window.IML302_NOTES = {json.dumps(notes, ensure_ascii=False)};\n",
        encoding="utf-8",
    )

    for ch in data["chapters"]:
        num = ch["chapter"]
        ch_payload = {
            "chapter": ch["chapter"],
            "title": ch["title"],
            "shortTitle": ch["shortTitle"],
            "clo": ch["clo"],
            "stats": {"mcqCount": ch["stats"]["mcqCount"]},
            "topics": ch["topics"],
            "sectionA": ch["sectionA"],
        }
        (OUT_DIR / f"chapter-{num}.js").write_text(
            f"// Chapter {num} Section A MCQ Quiz Data\n"
            f"window.IML302_CHAPTER = {json.dumps(ch_payload, ensure_ascii=False, indent=2)};\n",
            encoding="utf-8",
        )
        (docs_root / f"chapter-{num}.html").write_text(
            render_chapter_html(ch), encoding="utf-8"
        )

        sb_payload = {
            "chapter": ch["chapter"],
            "title": ch["title"],
            "shortTitle": ch["shortTitle"],
            "clo": ch["clo"],
            "stats": {
                "secBCount": ch["stats"]["secBCount"],
                "secBMarks": ch["stats"]["secBMarks"],
            },
            "sectionB": ch["sectionB"],
        }
        (OUT_DIR / f"section-b-{num}.js").write_text(
            f"// Chapter {num} Section B Structured Practice Data\n"
            f"window.IML302_SECTION_B = {json.dumps(sb_payload, ensure_ascii=False, indent=2)};\n",
            encoding="utf-8",
        )
        (docs_root / f"section-b-{num}.html").write_text(
            render_section_b_html(ch), encoding="utf-8"
        )

    print(
        f"Generated exams.js, hub-summary.js, flashcards.js ({flashcards['total']} cards), "
        f"notes.js ({notes['total']} notes), 7 MCQ pages, and 7 Section B pages: "
        f"{data['summary']['chapterCount']} chapters, "
        f"{data['summary']['totalMcqs']} MCQs, "
        f"{data['summary']['totalSecB']} Sec B, "
        f"{data['summary']['totalMarks']} total marks."
    )


if __name__ == "__main__":
    main()
