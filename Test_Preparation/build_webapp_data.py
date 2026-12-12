"""Parse all Chapter 1-7 exhaustive exam markdown papers into JSON/JS for the web app."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAM_DIR = ROOT / "Test_Preparation"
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
            # Collect question stem lines until option A)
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
    # parts[0] is intro before Question 1; then triples (num, title, body)
    for idx in range(1, len(parts), 3):
        num = int(parts[idx])
        raw_title = parts[idx + 1].strip()
        body = parts[idx + 2].strip()
        # Strip trailing (10 Marks) from title for clean card display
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


def build_all() -> dict:
    """Parse all 7 chapter markdown files and return bundled dataset."""
    expl_path = EXAM_DIR / "mcq_explanations.json"
    rich_expls: dict[str, str] = {}
    if expl_path.exists():
        rich_expls = json.loads(expl_path.read_text(encoding="utf-8"))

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


def main() -> None:
    data = build_all()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    json_path = OUT_DIR / "exams.json"
    js_path = OUT_DIR / "exams.js"

    json_text = json.dumps(data, ensure_ascii=False, indent=2)
    json_path.write_text(json_text, encoding="utf-8")
    js_path.write_text(
        "// Auto-generated from Test_Preparation/Chapter_01..07_Exhaustive_Exam_Paper.md\n"
        f"window.IML302_EXAMS = {json_text};\n",
        encoding="utf-8",
    )
    print(
        f"Generated {json_path} and {js_path}: "
        f"{data['summary']['chapterCount']} chapters, "
        f"{data['summary']['totalMcqs']} MCQs, "
        f"{data['summary']['totalSecB']} Sec B, "
        f"{data['summary']['totalMarks']} total marks."
    )


if __name__ == "__main__":
    main()
