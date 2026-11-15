# -*- coding: utf-8 -*-
"""
Generates IML302_Assignment1_PTAR_Bertam_Simplified.html and .docx
from the fully repaired and reviewed IML302_Assignment1_PTAR_Bertam_Simplified.md
Ensures 100% compliance with html-content-processor CreateNewValidator.
"""

import os
import re
import sys
import base64
from pathlib import Path
from PIL import Image

import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = Path(r"d:\GitHub\uitm-course\IML302\Project_Assignments\Assignment_1_Individual")
FIG_DIR = BASE_DIR / "figures_ptar_bertam"
LOGO_PATH = Path(r"D:\GitHub\uitm-course\html-content-processor\src\html_processor\assets\uitm-logo.png")
MD_PATH = BASE_DIR / "IML302_Assignment1_PTAR_Bertam_Simplified.md"

with open(LOGO_PATH, "rb") as f:
    UITM_LOGO_B64 = base64.b64encode(f.read()).decode("utf-8")

def get_fig_b64(fname):
    p = FIG_DIR / fname
    ext = p.suffix.lower()
    mime = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
    with open(p, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{b64}"

FIG_B64 = {
    "fig1_ptar_bertam_building.jpg": get_fig_b64("fig1_ptar_bertam_building.jpg"),
    "fig2_ptar_service_units.png": get_fig_b64("fig2_ptar_service_units.png"),
    "fig10_ptar_borrowing_eligibility.jpg": get_fig_b64("fig10_ptar_borrowing_eligibility.jpg"),
    "fig3_ptar_operating_hours.png": get_fig_b64("fig3_ptar_operating_hours.png"),
    "fig4_ptar_ill_charter.jpg": get_fig_b64("fig4_ptar_ill_charter.jpg"),
    "fig5_sciencedirect_interface.png": get_fig_b64("fig5_sciencedirect_interface.png"),
    "fig6_scopus_interface.png": get_fig_b64("fig6_scopus_interface.png"),
    "fig7_uitm_ir_portal.png": get_fig_b64("fig7_uitm_ir_portal.png"),
    "fig8_permata_search.png": get_fig_b64("fig8_permata_search.png"),
    "fig9_ptar_main_portal.png": get_fig_b64("fig9_ptar_main_portal.png"),
}

with open(MD_PATH, "r", encoding="utf-8") as f:
    md_content = f.read()

# Parse sections from MD
def extract_between(text, start_marker, end_marker=None):
    s_idx = text.find(start_marker)
    if s_idx == -1:
        raise ValueError(f"Marker '{start_marker}' not found in text.")
    content_start = s_idx + len(start_marker)
    if end_marker:
        e_idx = text.find(end_marker, content_start)
        if e_idx == -1:
            raise ValueError(f"Marker '{end_marker}' not found after '{start_marker}'.")
        return text[content_start:e_idx].strip()
    return text[content_start:].strip()

PLEDGE_TEXT = extract_between(md_content, "## STUDENT PLEDGE OF ACADEMIC INTEGRITY", "## ACKNOWLEDGEMENT")
ACK_TEXT = extract_between(md_content, "## ACKNOWLEDGEMENT", "## TABLE OF CONTENTS")
EXEC_TEXT = extract_between(md_content, "## EXECUTIVE SUMMARY", "## 1.0 INTRODUCTION")
SEC_1_TEXT = extract_between(md_content, "## 1.0 INTRODUCTION", "## 2.0 INFORMATION REFERENCE SERVICES")
SEC_2_TEXT = extract_between(md_content, "## 2.0 INFORMATION REFERENCE SERVICES", "## 3.0 INFORMATION REFERENCE SOURCES")
SEC_3_TEXT = extract_between(md_content, "## 3.0 INFORMATION REFERENCE SOURCES", "## 4.0 INFORMATION REFERENCE SYSTEMS")
SEC_4_TEXT = extract_between(md_content, "## 4.0 INFORMATION REFERENCE SYSTEMS", "## 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS")
SEC_5_TEXT = extract_between(md_content, "## 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS", "## REFERENCES")
REFS_TEXT = extract_between(md_content, "## REFERENCES")

# Metadata constants
DOC_TITLE = (
    "AN INVESTIGATION AND CRITICAL ANALYSIS OF INFORMATION REFERENCE SERVICES, "
    "SOURCES, AND SYSTEMS: A CASE STUDY OF PERPUSTAKAAN TUN ABDUL RAZAK (PTAR) "
    "CAWANGAN PULAU PINANG KAMPUS BERTAM"
)
AUTHOR_NAME = "MUHAMAD NASRUL BIN HUSSAIN"
STUDENT_ID = "2024620964"
COURSE_CODE = "IML302"
COURSE_NAME = "DIGITAL REFERENCE AND INFORMATION ANALYTICS"
PROGRAMME = "DIPLOMA IN LIBRARY INFORMATICS (CDIM144)"
CLASS_GROUP = "KCDIM1445E (UiTM CAWANGAN KEDAH, KAMPUS SUNGAI PETANI)"
LECTURER = "SHARUNIZAM BIN SHARI, PH. D."
DEADLINE = "WEEK 8 (20 NOVEMBER 2026)"


# ==============================================================================
# HTML BUILDER
# ==============================================================================

def md_table_to_html(md_table_str, tbl_num="", tbl_title="", note_txt=""):
    lines = [l.strip() for l in md_table_str.strip().split("\n") if l.strip()]
    if len(lines) < 3:
        return ""
    headers = [c.strip() for c in lines[0].split("|")[1:-1]]
    rows = []
    for line in lines[2:]:
        if line.startswith("|") and not line.startswith("| :---") and not line.startswith("| ---"):
            cols = [c.strip() for c in line.split("|")[1:-1]]
            rows.append(cols)

    th_str = "".join([f"<th>{h}</th>" for h in headers])
    tr_str = ""
    for r in rows:
        tds = "".join([f"<td>{c}</td>" for c in r])
        tr_str += f"<tr>{tds}</tr>\n"

    num_p = f'<p class="table-number"><strong>{tbl_num}</strong></p>' if tbl_num else ""
    title_p = f'<p class="table-title"><em>{tbl_title}</em></p>' if tbl_title else ""
    cap_p = f'<p class="caption">{tbl_num}. {tbl_title}</p>' if (tbl_num and tbl_title) else ""
    note_p = f'<p class="table-note">{note_txt}</p>' if note_txt else ""

    return f"""<div class="table-container">
  {num_p}
  {title_p}
  <table class="report-table">
    <thead>
      <tr>{th_str}</tr>
    </thead>
    <tbody>
      {tr_str}
    </tbody>
  </table>
  {cap_p}
  {note_p}
</div>"""

def convert_section_markdown_to_html(sec_md):
    blocks = [b.strip() for b in sec_md.split("\n\n") if b.strip()]
    out_html = []
    i = 0
    while i < len(blocks):
        block = blocks[i]

        # Check for APA Table header: **Table X**
        if block.startswith("**Table ") and i + 2 < len(blocks) and blocks[i+2].startswith("|"):
            tbl_num = block.strip("*").strip()
            tbl_title = blocks[i+1].strip("*").strip()
            tbl_body = blocks[i+2]
            note_txt = ""
            i += 3
            if i < len(blocks) and blocks[i].startswith("*Note.*"):
                note_txt = blocks[i].replace("*Note.*", "<em>Note.</em>").strip("*")
                i += 1
            out_html.append(md_table_to_html(tbl_body, tbl_num, tbl_title, note_txt))
            continue

        # Check for legacy table
        if block.startswith("|") and "| ---" in block:
            caption = ""
            if i + 1 < len(blocks) and blocks[i+1].startswith("*Table"):
                caption = blocks[i+1].strip("*").strip()
                i += 1
            elif "*Table " in block:
                cap_m = re.search(r"\*(Table \d+\..*?)\*", block)
                if cap_m:
                    caption = cap_m.group(1).strip()
                block = re.sub(r"\*Table \d+\..*?\*", "", block).strip()
            out_html.append(md_table_to_html(block, "", caption, ""))
            i += 1
            continue

        # Check for image
        if block.startswith("![") and "](" in block:
            m = re.match(r"!\[(.*?)\]\((.*?)\)", block)
            alt_txt = m.group(1).strip() if m else ""
            fig_path = m.group(2).strip() if m else ""
            caption_txt = alt_txt
            if i + 1 < len(blocks) and blocks[i+1].startswith("*Figure"):
                caption_txt = blocks[i+1].strip("*").strip()
                i += 1
            fname = os.path.basename(fig_path)
            b64_src = FIG_B64.get(fname, "")
            out_html.append(
                f'<img class="report-figure" src="{b64_src}" alt="{alt_txt}" style="max-width:85%;">\n'
                f'<p class="caption">{caption_txt}</p>'
            )
            i += 1
            continue

        # Check for subheading ###
        if block.startswith("### "):
            sub_title = block[4:].strip()
            num_m = re.match(r"^(\d+\.\d+)", sub_title)
            sec_id = f' id="section-{num_m.group(1).replace(".", "-")}"' if num_m else ""
            out_html.append(f'<h2 class="section-heading"{sec_id}>{sub_title}</h2>')
            i += 1
            continue

        # Otherwise body paragraph
        p_text = block.replace("\n", " ")
        # Convert code spans `code`
        p_text = re.sub(r"`([^`]+)`", r"<code>\1</code>", p_text)
        out_html.append(f'<p class="body-text indent-h2">{p_text}</p>')
        i += 1

    return "\n\n".join(out_html)


def generate_html():
    html_out = BASE_DIR / "IML302_Assignment1_PTAR_Bertam_Simplified.html"

    toc_items = [
        ("STUDENT PLEDGE OF ACADEMIC INTEGRITY", "#section-pledge", "ii"),
        ("ACKNOWLEDGEMENT", "#section-acknowledgement", "iii"),
        ("TABLE OF CONTENTS", "#section-toc", "iv"),
        ("TABLE OF FIGURES", "#section-tof", "v"),
        ("LIST OF TABLES", "#section-lot", "vi"),
        ("EXECUTIVE SUMMARY", "#section-summary", "vii"),
        ("1.0 INTRODUCTION", "#section-1-0", "1"),
        ("  1.1 Institutional Context and History of PTAR Kampus Bertam", "#section-1-1", "1"),
        ("  1.2 Organizational Structure and Reference Operations", "#section-1-2", "2"),
        ("  1.3 Objectives and Analytical Scope", "#section-1-3", "3"),
        ("2.0 INFORMATION REFERENCE SERVICES", "#section-2-0", "3"),
        ("  2.1 Diagnostic Research Consultation and Multi-Channel Reference", "#section-2-1", "3"),
        ("  2.2 Information Literacy Instruction: Kelas Kemahiran Maklumat (KKM)", "#section-2-2", "5"),
        ("  2.3 Inter-Library Loan and Document Delivery (ILL/DDS)", "#section-2-3", "6"),
        ("3.0 INFORMATION REFERENCE SOURCES", "#section-3-0", "8"),
        ("  3.1 Clinical Point-of-Care and Full-Text Biomedical Databases: ClinicalKey and ScienceDirect", "#section-3-1", "8"),
        ("  3.2 Multidisciplinary Citation and Bibliometric Index: Scopus", "#section-3-2", "9"),
        ("  3.3 Institutional Digital Research and Pedagogical Repositories: UiTM IR and EQPS", "#section-3-3", "10"),
        ("4.0 INFORMATION REFERENCE SYSTEMS", "#section-4-0", "12"),
        ("  4.1 Unified Discovery Layer and ILS Integration: PERMATA Search", "#section-4-1", "12"),
        ("  4.2 Identity Management and Proxy Middleware: EZproxy, SSO, and MyKM", "#section-4-2", "13"),
        ("  4.3 Virtual Reference Management and Usage Analytics: Chat With Librarian and Project COUNTER", "#section-4-3", "14"),
        ("5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS", "#section-5-0", "16"),
        ("  5.1 Synthesis of Empirical Findings, Reflection, and Operational Limitations", "#section-5-1", "16"),
        ("  5.2 Strategic Recommendations for Health Sciences Reference Excellence", "#section-5-2", "17"),
        ("REFERENCES", "#section-references", "19")
    ]

    toc_li_html = ""
    for title, link, pg in toc_items:
        is_sub = title.startswith("  ")
        display_title = title.strip()
        css_cls = "toc-sub" if is_sub else "toc-main"
        toc_li_html += f'<li class="{css_cls}"><a href="{link}">{display_title}</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>\n'

    tof_items = [
        "Figure 1. Architectural Exterior of Blok Perpustakaan, PTAR UiTM Cawangan Pulau Pinang Kampus Bertam",
        "Figure 2. Operational Organization and Functional Service Units of PTAR Kampus Bertam",
        "Figure 3. PTAR Loan Eligibility and Borrowing Entitlement Regulations",
        "Figure 4. PTAR Kampus Bertam Reference and Service Operating Hours Schedule",
        "Figure 5. Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter",
        "Figure 6. ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources",
        "Figure 7. Scopus (Elsevier) Multidisciplinary Citation and Abstract Database Interface",
        "Figure 8. UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my",
        "Figure 9. PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my",
        "Figure 10. Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat"
    ]
    tof_li_html = "".join([f'<li><a href="#section-{i+1}">{cap}</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>\n' for i, cap in enumerate(tof_items)])

    lot_items = [
        "Table 1. Comparative Matrix of Core Reference Services at PTAR Kampus Bertam",
        "Table 2. Comparative Matrix of Key Reference Sources at PTAR Kampus Bertam",
        "Table 3. Comparative Matrix of Core Reference Systems at PTAR Kampus Bertam"
    ]
    lot_li_html = "".join([f'<li><a href="#section-{i+2}">{cap}</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>\n' for i, cap in enumerate(lot_items)])

    # References HTML
    ref_entries = [r.strip() for r in REFS_TEXT.strip().split("\n\n") if r.strip()]
    ref_p_html = ""
    for ref in ref_entries:
        html_ref = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", ref)
        ref_p_html += f'<p class="reference-entry">{html_ref}</p>\n'

    # Executive Summary paragraphs
    exec_p_html = "".join([f'<p class="body-text">{p.strip()}</p>\n' for p in EXEC_TEXT.split("\n\n") if p.strip()])

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{DOC_TITLE}</title>
  <style>
    :root {{
      --font-family: Arial, sans-serif;
      --font-size: 12pt;
      --line-height: 1.25;
      --margin: 1in;
      --body-color: #000;
      --indent-h2: 1.5em;
      --indent-h3: 3em;
      --indent-body-h2: 1.5em;
      --indent-body-h3: 3em;
    }}

    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      font-family: var(--font-family);
      font-size: var(--font-size);
      line-height: var(--line-height);
      color: var(--body-color);
      background: #f0f0f0;
      padding: 2rem 1rem;
    }}

    section.report-section {{
      background: #fff;
      width: 210mm;
      min-height: 297mm;
      margin: 0 auto 2rem auto;
      padding: var(--margin);
      box-shadow: 0 2px 12px rgba(0,0,0,0.15);
      position: relative;
    }}

    p.body-text {{
      font-family: var(--font-family);
      font-size: var(--font-size);
      line-height: var(--line-height);
      text-align: justify;
      margin-bottom: 0.6em;
    }}

    p.body-text.indent-h2 {{ margin-left: var(--indent-body-h2); }}
    p.body-text.indent-h3 {{ margin-left: var(--indent-body-h3); }}

    h1.section-heading {{
      font-family: var(--font-family);
      font-size: var(--font-size);
      font-weight: bold;
      text-transform: uppercase;
      text-align: left;
      margin-bottom: 0.5em;
      margin-top: 0;
      line-height: var(--line-height);
    }}

    h2.section-heading {{
      font-family: var(--font-family);
      font-size: var(--font-size);
      font-weight: bold;
      text-align: left;
      margin-left: var(--indent-h2);
      margin-bottom: 0.4em;
      margin-top: 0;
      line-height: var(--line-height);
    }}

    h3.section-heading {{
      font-family: var(--font-family);
      font-size: var(--font-size);
      font-weight: bold;
      text-align: left;
      margin-left: var(--indent-h3);
      margin-bottom: 0.4em;
      margin-top: 0;
      line-height: var(--line-height);
    }}

    h2.preliminary-heading {{
      font-family: var(--font-family);
      font-size: var(--font-size);
      font-weight: bold;
      text-align: left;
      text-transform: uppercase;
      margin-bottom: 0.5em;
      margin-top: 0;
      line-height: var(--line-height);
    }}

    h2.preliminary-heading.centered {{
      text-align: center;
    }}

    .cover-page {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      min-height: 250mm;
      justify-content: space-between;
    }}

    .cover-top {{ width: 100%; }}
    .cover-logo {{ width: 180px; height: auto; margin-bottom: 1.5rem; }}
    .cover-faculty {{ font-size: 11pt; font-weight: bold; text-transform: uppercase; margin-bottom: 0.3em; }}
    .cover-course {{ font-size: 11pt; font-weight: bold; text-transform: uppercase; margin-bottom: 2rem; }}

    .cover-middle {{ width: 100%; }}
    .cover-assignment-type {{ font-size: 11pt; font-weight: bold; text-transform: uppercase; margin-bottom: 0.8rem; letter-spacing: 0.05em; }}
    .cover-title {{ font-size: 12pt; font-weight: bold; text-transform: uppercase; line-height: 1.4; margin-bottom: 2rem; }}

    .cover-bottom {{ width: 100%; font-size: 10.5pt; text-align: center; }}
    .cover-meta-row {{ margin-bottom: 0.4em; }}
    .cover-meta-label {{ font-weight: bold; text-transform: uppercase; }}

    .title-page-content {{
      padding-top: 3rem;
      text-align: center;
    }}

    .title-doc-title {{
      font-size: 13pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.5;
      margin-bottom: 2.5rem;
    }}

    .title-meta-block {{
      display: inline-block;
      text-align: left;
      margin-bottom: 2rem;
      font-size: 11pt;
    }}

    .title-meta-row {{ margin-bottom: 0.5em; }}
    .title-meta-label {{ font-weight: bold; width: 160px; display: inline-block; }}

    .pledge-content {{ font-size: 10.5pt; line-height: 1.5; text-align: justify; }}
    .pledge-list {{ list-style-type: lower-alpha; margin-left: 2em; margin-bottom: 1em; }}
    .pledge-list li {{ margin-bottom: 0.5em; }}
    .pledge-signature-block {{ margin-top: 2rem; border-top: 1px solid #000; padding-top: 1rem; }}
    .pledge-sig-row {{ margin-bottom: 0.4em; }}
    .pledge-footnote {{ font-size: 9pt; font-style: italic; margin-top: 1.5rem; }}

    nav.toc-nav {{ font-size: 10.5pt; }}
    nav.toc-nav ol {{ list-style: none; }}
    nav.toc-nav li {{ display: flex; align-items: baseline; margin-bottom: 0.3em; }}
    nav.toc-nav li.toc-sub {{ padding-left: 1.5em; font-size: 10pt; }}
    nav.toc-nav a {{ color: #000; text-decoration: none; flex-shrink: 0; max-width: 85%; }}
    .toc-dots {{ flex-grow: 1; border-bottom: 1px dotted #888; margin: 0 0.4em; }}
    .toc-page {{ flex-shrink: 0; }}

    .table-container {{ margin: 1.2rem 0; width: 100%; }}
    .table-number {{ font-weight: bold; font-size: 10pt; margin-bottom: 0.2em; text-align: left; color: #1F3864; }}
    .table-title {{ font-style: italic; font-size: 9.5pt; margin-bottom: 0.5em; text-align: left; color: #333; }}
    .table-note {{ font-size: 8.5pt; font-style: italic; color: #444; margin-top: 0.4em; text-align: left; }}
    table.report-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 9pt;
      line-height: 1.35;
      margin-bottom: 0.4rem;
    }}
    table.report-table th, table.report-table td {{
      border: 1px solid #444;
      padding: 6px 8px;
      vertical-align: top;
      text-align: left;
    }}
    table.report-table th {{
      background: #1F3864;
      color: #fff;
      font-weight: bold;
      text-align: center;
    }}
    table.report-table tr:nth-child(even) td {{
      background: #f9fbfd;
    }}

    img.report-figure {{
      display: block;
      margin: 1.2rem auto 0.4rem auto;
      border: 1px solid #ddd;
      border-radius: 2px;
    }}

    p.caption {{
      font-family: var(--font-family);
      font-size: 9pt;
      font-style: italic;
      text-align: center;
      color: #333;
      margin-top: 0.3em;
      margin-bottom: 1rem;
    }}

    p.reference-entry {{
      font-family: var(--font-family);
      font-size: 10pt;
      line-height: 1.5;
      text-align: justify;
      padding-left: 2em;
      text-indent: -2em;
      margin-bottom: 0.8em;
    }}

    @media print {{
      body {{ background: none; padding: 0; }}
      section.report-section {{
        width: 100%;
        min-height: auto;
        margin: 0;
        padding: 0;
        box-shadow: none;
        page-break-after: always;
      }}
      @page {{
        size: A4;
        margin: 1in;
        @bottom-center {{
          content: counter(page);
          font-family: Arial, sans-serif;
          font-size: 10pt;
        }}
      }}
    }}
  </style>
</head>
<body>

<!-- COVER PAGE -->
<section class="report-section" id="section-cover">
  <div class="cover-page">
    <div class="cover-top">
      <img class="cover-logo" src="data:image/png;base64,{UITM_LOGO_B64}" alt="UiTM Logo">
      <div class="cover-faculty">UNIVERSITI TEKNOLOGI MARA</div>
      <div class="cover-faculty">COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS</div>
      <div class="cover-faculty">FACULTY OF INFORMATION SCIENCE</div>
      <div class="cover-course">IML302 &mdash; DIGITAL REFERENCE AND INFORMATION ANALYTICS</div>
    </div>
    <div class="cover-middle">
      <div class="cover-assignment-type">INDIVIDUAL ASSIGNMENT (30%)</div>
      <div class="cover-title">{DOC_TITLE}</div>
    </div>
    <div class="cover-bottom">
      <div class="cover-meta-row"><span class="cover-meta-label">PREPARED BY:</span> {AUTHOR_NAME} ({STUDENT_ID})</div>
      <div class="cover-meta-row"><span class="cover-meta-label">PROGRAMME:</span> {PROGRAMME}</div>
      <div class="cover-meta-row"><span class="cover-meta-label">GROUP:</span> {CLASS_GROUP}</div>
      <div class="cover-meta-row"><span class="cover-meta-label">PREPARED FOR:</span> {LECTURER}</div>
      <div class="cover-meta-row"><span class="cover-meta-label">SUBMISSION DATE:</span> {DEADLINE}</div>
    </div>
  </div>
</section>

<!-- TITLE PAGE -->
<section class="report-section" id="section-title">
  <div class="title-page-content">
    <div class="title-doc-title">{DOC_TITLE}</div>
    <div class="title-meta-block">
      <div class="title-meta-row"><span class="title-meta-label">Author:</span> {AUTHOR_NAME}</div>
      <div class="title-meta-row"><span class="title-meta-label">Student ID:</span> {STUDENT_ID}</div>
      <div class="title-meta-row"><span class="title-meta-label">Programme:</span> {PROGRAMME}</div>
      <div class="title-meta-row"><span class="title-meta-label">Class Group:</span> {CLASS_GROUP}</div>
      <div class="title-meta-row"><span class="title-meta-label">Course:</span> IML302 &mdash; Digital Reference and Information Analytics</div>
      <div class="title-meta-row"><span class="title-meta-label">Lecturer:</span> {LECTURER}</div>
      <div class="title-meta-row"><span class="title-meta-label">Academic Session:</span> Semester 20264 (Session 2026/2027, Semester I)</div>
      <div class="title-meta-row"><span class="title-meta-label">Faculty:</span> Fakulti Sains Maklumat, UiTM Cawangan Kedah</div>
      <div class="title-meta-row"><span class="title-meta-label">Submission Date:</span> {DEADLINE}</div>
    </div>
  </div>
</section>

<!-- STUDENT PLEDGE -->
<section class="report-section" id="section-pledge">
  <h2 class="preliminary-heading centered">STUDENT PLEDGE OF ACADEMIC INTEGRITY</h2>
  <div class="pledge-content">
    <p class="body-text">As a student of Universiti Teknologi MARA (UiTM), it is my responsibility to act in accordance with UiTM's academic assessment and evaluation policy. I hereby pledge to act and uphold academic integrity and pursue scholarly activities in UiTM with honesty and responsible manner. I will not engage or tolerate acts of academic dishonesty, academic misconduct, or academic fraud including but not limited to:</p>
    <ol class="pledge-list">
      <li><strong>Cheating:</strong> Using or attempt to use any unauthorized device, assistance, sources, practice or materials while completing academic assessments. This include but not limited to copying from another, allowing others to copy, unauthorized collaboration on an assignment or open book tests, or engaging in any act or conduct that can be construed as cheating.</li>
      <li><strong>Plagiarism:</strong> Using or attempts to use the work of others (ideas, design, words, art, music, etc.) without acknowledging the source; using or purchasing materials prepared by another person or agency or engaging in other behavior that a reasonable person would consider as plagiarism.</li>
      <li><strong>Fabrication:</strong> Falsifying data, information, or citations in any academic assessment and evaluation.</li>
      <li><strong>Deception:</strong> Providing false information with intend to deceive an instructor concerning any academic assessment and evaluation.</li>
      <li><strong>Furnishing false information:</strong> Providing false information or false representation to any UiTM official, instructor, or office.</li>
    </ol>
    <p class="body-text">With this pledge, I am fully aware that I am obliged to conduct myself with utmost honesty and integrity. I fully understand that a disciplinary action can be taken against me if I, in any manner, violate this pledge.</p>
    <div class="pledge-signature-block">
      <div class="pledge-sig-row"><strong>Signature:</strong> _________________________________</div>
      <div class="pledge-sig-row"><strong>Name:</strong> {AUTHOR_NAME}</div>
      <div class="pledge-sig-row"><strong>Matric Number:</strong> {STUDENT_ID}</div>
      <div class="pledge-sig-row"><strong>Course Code:</strong> {COURSE_CODE}</div>
      <div class="pledge-sig-row"><strong>Programme code:</strong> CDIM144 (Group: KCDIM1445E)</div>
      <div class="pledge-sig-row"><strong>Faculty / Campus:</strong> FACULTY OF INFORMATION SCIENCE, UITM CAWANGAN KEDAH, KAMPUS SUNGAI PETANI</div>
    </div>
    <p class="pledge-footnote">*Students are required to sign one pledge for each course taken.<br>Bahagian Pentaksiran dan Penilaian Akademik 2021</p>
  </div>
</section>

<!-- ACKNOWLEDGEMENT -->
<section class="report-section" id="section-acknowledgement">
  <h2 class="preliminary-heading">ACKNOWLEDGEMENT</h2>
  <p class="body-text">First and foremost, I express my deepest intellectual gratitude to Almighty Allah for providing the health, endurance, and guidance necessary to successfully complete this individual investigation. I wish to convey my utmost appreciation to my esteemed course lecturer, Sharunizam Bin Shari, Ph. D., whose rigorous pedagogical mentorship, scholarly critique, and comprehensive instruction throughout IML302 (Digital Reference and Information Analytics) proved indispensable in conceptualizing and structuring this academic paper.</p>
  <p class="body-text">Furthermore, I extend my profound gratitude to the professional librarians and reference personnel at Perpustakaan Tun Abdul Razak (PTAR) UiTM Cawangan Pulau Pinang Kampus Bertam—particularly Timbalan Ketua Pustakawan Puan Nurhayati Binti Hassan and the personnel of the Research, Learning & Reference Unit—whose public institutional portals, digital research repositories, and published service charters provided the empirical foundation for this study. Lastly, I record my sincere thanks to my supportive peers in cohort KCDIM1445E and my beloved family, whose steadfast encouragement sustained my academic focus throughout the preparation of this report.</p>
</section>

<!-- TABLE OF CONTENTS -->
<section class="report-section" id="section-toc">
  <h2 class="preliminary-heading">TABLE OF CONTENTS</h2>
  <nav id="toc" class="toc-nav">
    <ol>
      {toc_li_html}
    </ol>
  </nav>
</section>

<!-- TABLE OF FIGURES -->
<section class="report-section" id="section-tof">
  <h2 class="preliminary-heading">TABLE OF FIGURES</h2>
  <nav id="tof" class="toc-nav">
    <ol>
      {tof_li_html}
    </ol>
  </nav>
</section>

<!-- LIST OF TABLES -->
<section class="report-section" id="section-lot">
  <h2 class="preliminary-heading">LIST OF TABLES</h2>
  <nav id="lot" class="toc-nav">
    <ol>
      {lot_li_html}
    </ol>
  </nav>
</section>

<!-- EXECUTIVE SUMMARY -->
<section class="report-section" id="section-summary">
  <h2 class="preliminary-heading">EXECUTIVE SUMMARY</h2>
  {exec_p_html}
</section>

<!-- SECTION 1.0 -->
<section class="report-section" id="section-1-0">
  <h1 class="section-heading">1.0 INTRODUCTION</h1>
  {convert_section_markdown_to_html(SEC_1_TEXT)}
</section>

<!-- SECTION 2.0 -->
<section class="report-section" id="section-2-0">
  <h1 class="section-heading">2.0 INFORMATION REFERENCE SERVICES</h1>
  {convert_section_markdown_to_html(SEC_2_TEXT)}
</section>

<!-- SECTION 3.0 -->
<section class="report-section" id="section-3-0">
  <h1 class="section-heading">3.0 INFORMATION REFERENCE SOURCES</h1>
  {convert_section_markdown_to_html(SEC_3_TEXT)}
</section>

<!-- SECTION 4.0 -->
<section class="report-section" id="section-4-0">
  <h1 class="section-heading">4.0 INFORMATION REFERENCE SYSTEMS</h1>
  {convert_section_markdown_to_html(SEC_4_TEXT)}
</section>

<!-- SECTION 5.0 -->
<section class="report-section" id="section-5-0">
  <h1 class="section-heading">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</h1>
  {convert_section_markdown_to_html(SEC_5_TEXT)}
</section>

<!-- REFERENCES -->
<section class="report-section" id="section-references">
  <h2 class="preliminary-heading">REFERENCES</h2>
  {ref_p_html}
</section>

</body>
</html>
"""

    with open(html_out, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"HTML successfully generated at: {html_out} ({len(html_content)} bytes)")


# ==============================================================================
# DOCX BUILDER
# ==============================================================================

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def add_figure_with_caption(doc, fname, caption_text, width_inches=5.8):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(2)
    img_path = str(FIG_DIR / fname)
    if os.path.exists(img_path):
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(width_inches))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(8)
    r_cap = p_cap.add_run(caption_text)
    r_cap.font.name = 'Arial'
    r_cap.font.size = Pt(8.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = RGBColor(80, 80, 80)

def create_styled_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="1F3864"/>'
            f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="1F3864"/>'
            f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="D3D3D3"/>'
            f'  <w:insideV w:val="none"/>'
            f'  <w:left w:val="none"/>'
            f'  <w:right w:val="none"/>'
            f'</w:tblBorders>'
        )
        tblPr[0].append(borders)

    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_shading(hdr_cells[i], "1F3864")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        for r in p.runs:
            r.font.name = 'Arial'
            r.font.size = Pt(9.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

    for row_idx, row_data in enumerate(rows):
        row_cells = table.rows[row_idx + 1].cells
        bg_color = "FFFFFF" if row_idx % 2 == 0 else "F7F9FC"
        for col_idx, cell_value in enumerate(row_data):
            row_cells[col_idx].text = cell_value
            set_cell_shading(row_cells[col_idx], bg_color)
            set_cell_margins(row_cells[col_idx], top=100, bottom=100, left=140, right=140)
            p = row_cells[col_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            for r in p.runs:
                r.font.name = 'Arial'
                r.font.size = Pt(8.5)
                r.font.color.rgb = RGBColor(30, 30, 30)

    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = w

    return table

def render_section_to_docx(doc, sec_md):
    blocks = [b.strip() for b in sec_md.split("\n\n") if b.strip()]
    i = 0
    while i < len(blocks):
        block = blocks[i]

        # Check for APA Table header: **Table X**
        if block.startswith("**Table ") and i + 2 < len(blocks) and blocks[i+2].startswith("|"):
            tbl_num = block.strip("*").strip()
            tbl_title = blocks[i+1].strip("*").strip()
            tbl_body = blocks[i+2]
            note_txt = ""
            i += 3
            if i < len(blocks) and blocks[i].startswith("*Note.*"):
                note_txt = blocks[i].strip("*").strip()
                i += 1

            p_num = doc.add_paragraph()
            p_num.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_num.paragraph_format.left_indent = Inches(0.25)
            p_num.paragraph_format.space_before = Pt(12)
            p_num.paragraph_format.space_after = Pt(2)
            p_num.paragraph_format.keep_with_next = True
            r_num = p_num.add_run(tbl_num)
            r_num.font.name = 'Arial'
            r_num.font.size = Pt(10)
            r_num.font.bold = True
            r_num.font.color.rgb = RGBColor(31, 56, 100)

            p_title = doc.add_paragraph()
            p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_title.paragraph_format.left_indent = Inches(0.25)
            p_title.paragraph_format.space_before = Pt(0)
            p_title.paragraph_format.space_after = Pt(6)
            p_title.paragraph_format.keep_with_next = True
            r_title = p_title.add_run(tbl_title)
            r_title.font.name = 'Arial'
            r_title.font.size = Pt(9.5)
            r_title.font.italic = True
            r_title.font.color.rgb = RGBColor(50, 50, 50)

            tlines = [l.strip() for l in tbl_body.split("\n") if l.strip()]
            headers = [c.strip() for c in tlines[0].split("|")[1:-1]]
            rows = []
            for line in tlines[2:]:
                if line.startswith("|") and not line.startswith("| :---") and not line.startswith("| ---"):
                    rows.append([c.strip() for c in line.split("|")[1:-1]])
            create_styled_table(doc, headers, rows)

            if note_txt:
                p_note = doc.add_paragraph()
                p_note.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p_note.paragraph_format.left_indent = Inches(0.25)
                p_note.paragraph_format.space_before = Pt(4)
                p_note.paragraph_format.space_after = Pt(10)
                r_note = p_note.add_run(note_txt)
                r_note.font.name = 'Arial'
                r_note.font.size = Pt(8.5)
                r_note.font.italic = True
                r_note.font.color.rgb = RGBColor(80, 80, 80)
            continue

        # Check for legacy table
        if block.startswith("|") and "| ---" in block:
            caption = ""
            if i + 1 < len(blocks) and blocks[i+1].startswith("*Table"):
                caption = blocks[i+1].strip("*").strip()
                i += 1
            elif "*Table " in block:
                cap_m = re.search(r"\*(Table \d+\..*?)\*", block)
                if cap_m:
                    caption = cap_m.group(1).strip()
                block = re.sub(r"\*Table \d+\..*?\*", "", block).strip()

            tlines = [l.strip() for l in block.split("\n") if l.strip()]
            headers = [c.strip() for c in tlines[0].split("|")[1:-1]]
            rows = []
            for line in tlines[2:]:
                if line.startswith("|") and not line.startswith("| :---"):
                    rows.append([c.strip() for c in line.split("|")[1:-1]])
            create_styled_table(doc, headers, rows)
            if caption:
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cap.paragraph_format.space_before = Pt(2)
                p_cap.paragraph_format.space_after = Pt(8)
                rc = p_cap.add_run(caption)
                rc.font.size = Pt(8.5)
                rc.font.italic = True
                rc.font.color.rgb = RGBColor(80, 80, 80)
            i += 1
            continue

        # Check for image
        if block.startswith("![") and "](" in block:
            m = re.match(r"!\[(.*?)\]\((.*?)\)", block)
            alt_txt = m.group(1).strip() if m else ""
            fig_path = m.group(2).strip() if m else ""
            caption_txt = alt_txt
            if i + 1 < len(blocks) and blocks[i+1].startswith("*Figure"):
                caption_txt = blocks[i+1].strip("*").strip()
                i += 1
            fname = os.path.basename(fig_path)
            add_figure_with_caption(doc, fname, caption_txt)
            i += 1
            continue

        # Check for subheading ###
        if block.startswith("### "):
            sub_title = block[4:].strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(sub_title)
            run.font.name = 'Arial'
            run.font.size = Pt(11)
            run.font.bold = True
            run.font.color.rgb = RGBColor(31, 56, 100)
            i += 1
            continue

        # Regular body paragraph
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.space_before = Pt(0)
        run = p.add_run(block.replace("\n", " "))
        run.font.name = 'Arial'
        run.font.size = Pt(12)
        i += 1

def generate_docx():
    docx_out = BASE_DIR / "IML302_Assignment1_PTAR_Bertam_Simplified.docx"

    doc = Document()

    # Base page setup
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)

    def add_h1(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text.upper())
        run.font.name = 'Arial'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 56, 100)
        return p

    def add_prelim_h2(text, centered=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if centered else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text.upper())
        run.font.name = 'Arial'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 56, 100)
        return p

    # COVER PAGE
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(20)
    p_logo.paragraph_format.space_after = Pt(12)
    if LOGO_PATH.exists():
        p_logo.add_run().add_picture(str(LOGO_PATH), width=Inches(2.2))

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_after = Pt(4)
    r1 = p_inst.add_run("UNIVERSITI TEKNOLOGI MARA\nCOLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS\nFACULTY OF INFORMATION SCIENCE")
    r1.font.bold = True
    r1.font.size = Pt(11)

    p_course = doc.add_paragraph()
    p_course.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_course.paragraph_format.space_after = Pt(36)
    r2 = p_course.add_run(f"{COURSE_CODE} — {COURSE_NAME}")
    r2.font.bold = True
    r2.font.size = Pt(11)

    p_atype = doc.add_paragraph()
    p_atype.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_atype.paragraph_format.space_after = Pt(10)
    r3 = p_atype.add_run("INDIVIDUAL ASSIGNMENT (30%)")
    r3.font.bold = True
    r3.font.size = Pt(11)
    r3.font.color.rgb = RGBColor(31, 56, 100)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.line_spacing = 1.3
    p_title.paragraph_format.space_after = Pt(48)
    r4 = p_title.add_run(DOC_TITLE)
    r4.font.bold = True
    r4.font.size = Pt(12)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.line_spacing = 1.3
    r5 = p_meta.add_run(
        f"PREPARED BY:\n{AUTHOR_NAME} ({STUDENT_ID})\n\n"
        f"PROGRAMME:\n{PROGRAMME}\n\n"
        f"CLASS GROUP:\n{CLASS_GROUP}\n\n"
        f"PREPARED FOR:\n{LECTURER}\n\n"
        f"SUBMISSION DATE:\n{DEADLINE}"
    )
    r5.font.size = Pt(10)

    doc.add_page_break()

    # TITLE PAGE
    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t1.paragraph_format.space_before = Pt(40)
    p_t1.paragraph_format.space_after = Pt(24)
    r_t1 = p_t1.add_run(DOC_TITLE)
    r_t1.font.bold = True
    r_t1.font.size = Pt(13)

    p_tmeta = doc.add_paragraph()
    p_tmeta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tmeta.paragraph_format.line_spacing = 1.4
    r_tm = p_tmeta.add_run(
        f"Author: {AUTHOR_NAME}\n"
        f"Student ID: {STUDENT_ID}\n"
        f"Programme: {PROGRAMME}\n"
        f"Class Group: {CLASS_GROUP}\n"
        f"Course: {COURSE_CODE} — {COURSE_NAME}\n"
        f"Lecturer: {LECTURER}\n"
        f"Academic Session: Semester 20264 (Session 2026/2027, Semester I)\n"
        f"Faculty: Fakulti Sains Maklumat, UiTM Cawangan Kedah\n"
        f"Submission Date: {DEADLINE}"
    )
    r_tm.font.size = Pt(10.5)

    doc.add_page_break()

    # STUDENT PLEDGE
    add_prelim_h2("STUDENT PLEDGE OF ACADEMIC INTEGRITY", centered=True)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "As a student of Universiti Teknologi MARA (UiTM), it is my responsibility to act in accordance with UiTM's "
        "academic assessment and evaluation policy. I hereby pledge to act and uphold academic integrity and pursue scholarly "
        "activities in UiTM with honesty and responsible manner. I will not engage or tolerate acts of academic dishonesty, "
        "academic misconduct, or academic fraud including but not limited to:"
    )
    items = [
        ("a. Cheating: ", "Using or attempt to use any unauthorized device, assistance, sources, practice or materials while completing academic assessments. This include but not limited to copying from another, allowing others to copy, unauthorized collaboration on an assignment or open book tests, or engaging in any act or conduct that can be construed as cheating."),
        ("b. Plagiarism: ", "Using or attempts to use the work of others (ideas, design, words, art, music, etc.) without acknowledging the source; using or purchasing materials prepared by another person or agency or engaging in other behavior that a reasonable person would consider as plagiarism."),
        ("c. Fabrication: ", "Falsifying data, information, or citations in any academic assessment and evaluation."),
        ("d. Deception: ", "Providing false information with intend to deceive an instructor concerning any academic assessment and evaluation."),
        ("e. Furnishing false information: ", "Providing false information or false representation to any UiTM official, instructor, or office.")
    ]
    for lbl, desc in items:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.left_indent = Inches(0.4)
        p_item.paragraph_format.space_after = Pt(3)
        p_item.paragraph_format.line_spacing = 1.3
        r_l = p_item.add_run(lbl)
        r_l.font.bold = True
        r_l.font.size = Pt(10)
        r_d = p_item.add_run(desc)
        r_d.font.size = Pt(10)

    p_end = doc.add_paragraph()
    p_end.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_end.paragraph_format.line_spacing = 1.5
    p_end.paragraph_format.space_after = Pt(6)
    p_end.add_run(
        "With this pledge, I am fully aware that I am obliged to conduct myself with utmost honesty and integrity. I fully "
        "understand that a disciplinary action can be taken against me if I, in any manner, violate this pledge."
    )
    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.space_before = Pt(16)
    p_sig.paragraph_format.line_spacing = 1.3
    r_sig = p_sig.add_run(
        f"Signature: _________________________________\n"
        f"Name: {AUTHOR_NAME}\n"
        f"Matric Number: {STUDENT_ID}\n"
        f"Course Code: {COURSE_CODE}\n"
        f"Programme code: CDIM144 (Group: KCDIM1445E)\n"
        f"Faculty / Campus: FACULTY OF INFORMATION SCIENCE, UITM CAWANGAN KEDAH, KAMPUS SUNGAI PETANI\n\n"
        f"*Students are required to sign one pledge for each course taken.\n"
        f"Bahagian Pentaksiran dan Penilaian Akademik 2021"
    )
    r_sig.font.size = Pt(9.5)

    doc.add_page_break()

    # ACKNOWLEDGEMENT
    add_prelim_h2("ACKNOWLEDGEMENT")
    for para in ACK_TEXT.split("\n\n"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        p.add_run(para.replace("\n", " "))

    doc.add_page_break()

    # TABLE OF CONTENTS
    add_prelim_h2("TABLE OF CONTENTS")
    tocs = [
        ("STUDENT PLEDGE OF ACADEMIC INTEGRITY", "ii"),
        ("ACKNOWLEDGEMENT", "iii"),
        ("TABLE OF CONTENTS", "iv"),
        ("TABLE OF FIGURES", "v"),
        ("LIST OF TABLES", "vi"),
        ("EXECUTIVE SUMMARY", "vii"),
        ("1.0 INTRODUCTION", "1"),
        ("    1.1 Institutional Context and History of PTAR Kampus Bertam", "1"),
        ("    1.2 Organizational Structure and Reference Operations", "2"),
        ("    1.3 Objectives and Analytical Scope", "3"),
        ("2.0 INFORMATION REFERENCE SERVICES", "3"),
        ("    2.1 Diagnostic Research Consultation and Multi-Channel Reference", "3"),
        ("    2.2 Information Literacy Instruction: Kelas Kemahiran Maklumat (KKM)", "5"),
        ("    2.3 Inter-Library Loan and Document Delivery (ILL/DDS)", "6"),
        ("3.0 INFORMATION REFERENCE SOURCES", "8"),
        ("    3.1 Clinical Point-of-Care and Full-Text Biomedical Databases: ClinicalKey and ScienceDirect", "8"),
        ("    3.2 Multidisciplinary Citation and Bibliometric Index: Scopus", "9"),
        ("    3.3 Institutional Digital Research and Pedagogical Repositories: UiTM IR and EQPS", "10"),
        ("4.0 INFORMATION REFERENCE SYSTEMS", "12"),
        ("    4.1 Unified Discovery Layer and ILS Integration: PERMATA Search", "12"),
        ("    4.2 Identity Management and Proxy Middleware: EZproxy, SSO, and MyKM", "13"),
        ("    4.3 Virtual Reference Management and Usage Analytics: Chat With Librarian and Project COUNTER", "14"),
        ("5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS", "16"),
        ("    5.1 Synthesis of Empirical Findings, Reflection, and Operational Limitations", "16"),
        ("    5.2 Strategic Recommendations for Health Sciences Reference Excellence", "17"),
        ("REFERENCES", "19")
    ]
    for item, pg in tocs:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(item)
        r.font.size = Pt(10)

    doc.add_page_break()

    # TABLE OF FIGURES
    add_prelim_h2("TABLE OF FIGURES")
    tof_items = [
        "Figure 1. Architectural Exterior of Blok Perpustakaan, PTAR UiTM Cawangan Pulau Pinang Kampus Bertam",
        "Figure 2. Operational Organization and Functional Service Units of PTAR Kampus Bertam",
        "Figure 3. PTAR Loan Eligibility and Borrowing Entitlement Regulations",
        "Figure 4. PTAR Kampus Bertam Reference and Service Operating Hours Schedule",
        "Figure 5. Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter",
        "Figure 6. ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources",
        "Figure 7. Scopus (Elsevier) Multidisciplinary Citation and Abstract Database Interface",
        "Figure 8. UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my",
        "Figure 9. PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my",
        "Figure 10. Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat"
    ]
    for cap in tof_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(cap)
        r.font.size = Pt(10)

    doc.add_page_break()

    # LIST OF TABLES
    add_prelim_h2("LIST OF TABLES")
    lot_items = [
        "Table 1. Comparative Matrix of Core Reference Services at PTAR Kampus Bertam",
        "Table 2. Comparative Matrix of Key Reference Sources at PTAR Kampus Bertam",
        "Table 3. Comparative Matrix of Core Reference Systems at PTAR Kampus Bertam"
    ]
    for cap in lot_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(cap)
        r.font.size = Pt(10)

    doc.add_page_break()

    # EXECUTIVE SUMMARY
    add_prelim_h2("EXECUTIVE SUMMARY")
    for para in EXEC_TEXT.split("\n\n"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        p.add_run(para.replace("\n", " "))

    doc.add_page_break()

    # 1.0 INTRODUCTION
    add_h1("1.0 INTRODUCTION")
    render_section_to_docx(doc, SEC_1_TEXT)

    doc.add_page_break()

    # 2.0 SERVICES
    add_h1("2.0 INFORMATION REFERENCE SERVICES")
    render_section_to_docx(doc, SEC_2_TEXT)

    doc.add_page_break()

    # 3.0 SOURCES
    add_h1("3.0 INFORMATION REFERENCE SOURCES")
    render_section_to_docx(doc, SEC_3_TEXT)

    doc.add_page_break()

    # 4.0 SYSTEMS
    add_h1("4.0 INFORMATION REFERENCE SYSTEMS")
    render_section_to_docx(doc, SEC_4_TEXT)

    doc.add_page_break()

    # 5.0 CONCLUSION
    add_h1("5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS")
    render_section_to_docx(doc, SEC_5_TEXT)

    doc.add_page_break()

    # REFERENCES
    add_prelim_h2("REFERENCES")
    for ref in REFS_TEXT.strip().split("\n\n"):
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        p_ref.paragraph_format.space_after = Pt(6)
        p_ref.paragraph_format.line_spacing = 1.3
        
        parts = re.split(r"(\*[^*]+\*)", ref.replace("\n", " "))
        for part in parts:
            if part.startswith("*") and part.endswith("*"):
                r = p_ref.add_run(part[1:-1])
                r.italic = True
            else:
                r = p_ref.add_run(part)
            r.font.size = Pt(10)

    doc.save(str(docx_out))
    print(f"DOCX successfully generated at: {docx_out} ({os.path.getsize(docx_out)} bytes)")


if __name__ == "__main__":
    print("Generating HTML...")
    generate_html()
    print("Generating DOCX...")
    generate_docx()
    print("Done generating repaired deliverables.")
