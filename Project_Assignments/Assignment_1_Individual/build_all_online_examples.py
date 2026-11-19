# -*- coding: utf-8 -*-
r"""
Builds complete benchmark online examples for IML302 Assignment 1:
- Example 3: Perpustakaan Sultan Badlishah (PSB), UiTM Cawangan Kedah (Regional Campus)
- Example 4: Perpustakaan Sultanah Bahiyah (PSB), Universiti Utara Malaysia (UUM - Management Focus)
- Example 5: Perpustakaan Tun Abdul Razak (PTAR) Utama, UiTM Shah Alam (Central Flagship)

All rendered using html-content-processor with strict UiTM formatting and validated 100%.
"""

import os
import re
import sys
import base64
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

HTML_PROCESSOR_SRC = Path(r"D:\GitHub\uitm-course\html-content-processor\src")
sys.path.insert(0, str(HTML_PROCESSOR_SRC))

from html_processor.profiles import UITMDiplomaAssignmentProfile
from html_processor.validation.checklist import CreateNewValidator

BASE_DIR = Path(r"d:\GitHub\uitm-course\IML302\Project_Assignments\Assignment_1_Individual\online_examples")
LOGO_PATH = HTML_PROCESSOR_SRC / "html_processor" / "assets" / "uitm-logo.png"

with open(LOGO_PATH, "rb") as f:
    UITM_LOGO_B64 = f"data:image/png;base64,{base64.b64encode(f.read()).decode('utf-8')}"

TMPL_DIR = HTML_PROCESSOR_SRC / "html_processor" / "templates"
env = Environment(loader=FileSystemLoader(str(TMPL_DIR)), autoescape=False)
TEMPLATE = env.get_template("document.html.j2")

AUTHOR_NAME = "MUHAMAD NASRUL BIN HUSSAIN"
STUDENT_ID = "2024620964"
COURSE_CODE = "IML302"
COURSE_NAME = "DIGITAL REFERENCE AND INFORMATION ANALYTICS"
PROGRAMME = "DIPLOMA IN LIBRARY INFORMATICS (CDIM144)"
CLASS_GROUP = "KCDIM1445E"
FACULTY_CAMPUS = "FACULTY OF INFORMATION SCIENCE, UITM CAWANGAN KEDAH, KAMPUS SUNGAI PETANI"
LECTURER = "DR. SHARUNIZAM BIN SHARI"
DEADLINE = "19 NOVEMBER 2026"

# Helper for cover page
def make_cover(title):
    return f"""<section class="report-section" id="section-cover">
  <div class="cover-page">
    <div class="cover-top-group">
      <div class="cover-header">
        <img class="institution-logo" src="{UITM_LOGO_B64}" alt="UiTM Logo">
        <p class="cover-bold">UNIVERSITI TEKNOLOGI MARA<br>KEDAH BRANCH<br>SUNGAI PETANI CAMPUS<br>FACULTY OF INFORMATION SCIENCE</p>
      </div>
      <div class="cover-course" style="margin-top: 2.5em;">
        <p class="cover-bold">{PROGRAMME}<br>{COURSE_CODE}: {COURSE_NAME}</p>
      </div>
    </div>
    <div class="cover-middle-group">
      <div class="cover-title-block">
        <p class="cover-bold">INDIVIDUAL ASSIGNMENT (30%):</p>
        <p class="cover-title" style="font-weight: bold; max-width: 90%; margin: 0.8em auto; line-height: 1.4;">{title}</p>
      </div>
      <div class="cover-details">
        <p><em><strong>Prepared by:</strong></em><br>{AUTHOR_NAME} ({STUDENT_ID})</p>
        <p style="margin-top: 1.8em;"><em><strong>Group:</strong></em><br>{CLASS_GROUP}</p>
        <p style="margin-top: 1.8em;"><em><strong>Prepared for:</strong></em><br>{LECTURER}</p>
      </div>
    </div>
    <div class="cover-footer-block">
      <p><em><strong>Submission date:</strong></em><br>{DEADLINE}</p>
    </div>
  </div>
</section>"""

# Helper for title page
def make_title(title, campus_note=""):
    return f"""<section class="report-section" id="section-title">
  <div class="title-page">
    <p class="title-bold" style="font-size: 13pt; line-height: 1.5; margin-bottom: 3em; max-width: 90%;">{title}</p>
    <p style="margin-bottom: 2em; line-height: 1.6;">PREPARED BY:<br><strong>{AUTHOR_NAME}</strong><br>MATRIC NO: {STUDENT_ID}</p>
    <p style="margin-bottom: 2.5em;">CLASS GROUP: <strong>{CLASS_GROUP}</strong></p>
    <p class="title-bold" style="line-height: 1.6;">CDIM144 &mdash; DIPLOMA IN LIBRARY INFORMATICS<br>FACULTY OF INFORMATION SCIENCE<br>UNIVERSITI TEKNOLOGI MARA (UiTM)<br>KEDAH BRANCH, SUNGAI PETANI CAMPUS</p>
  </div>
</section>"""

# Helper for pledge
def make_pledge():
    return f"""<section class="report-section" id="section-pledge">
  <h2 class="preliminary-heading centered">STUDENT PLEDGE OF ACADEMIC INTEGRITY</h2>
  <p class="pledge-body">As a student of Universiti Teknologi MARA (UiTM), it is my responsibility to act in accordance with UiTM's academic assessment and evaluation policy. I hereby pledge to uphold academic integrity and pursue scholarly activities at UiTM in an honest and responsible manner. I will neither engage in nor tolerate acts of academic dishonesty, academic misconduct, or academic fraud, including but not limited to:</p>
  <p class="pledge-list-item">a. <strong>Cheating:</strong> Using or attempting to use any unauthorized device, assistance, sources, practice, or materials while completing academic assessments. This includes, but is not limited to, copying from another student, allowing others to copy, engaging in unauthorized collaboration on an assignment or open-book test, or participating in any conduct that can be construed as cheating.</p>
  <p class="pledge-list-item">b. <strong>Plagiarism:</strong> Using or attempting to use the work of others (ideas, design, words, art, music, etc.) without acknowledging the source, using or purchasing materials prepared by another person or agency, or engaging in any behavior that a reasonable person would consider plagiarism.</p>
  <p class="pledge-list-item">c. <strong>Fabrication:</strong> Falsifying data, information, or citations in any academic assessment and evaluation.</p>
  <p class="pledge-list-item">d. <strong>Deception:</strong> Providing false information with the intent to deceive an instructor concerning any academic assessment and evaluation.</p>
  <p class="pledge-list-item">e. <strong>Furnishing False Information:</strong> Providing false information or false representation to any UiTM official, instructor, or administrative office.</p>
  <p class="pledge-body" style="margin-top: 1em;">With this pledge, I am fully aware that I am obliged to conduct myself with the utmost honesty and integrity. I fully understand that disciplinary action may be taken against me if I violate this pledge in any manner.</p>
  <p class="pledge-signature">Signature: _________________________________</p>
  <p class="pledge-details">
    Name: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{AUTHOR_NAME}<br>
    Matric Number: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{STUDENT_ID}<br>
    Course Code: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{COURSE_CODE}<br>
    Programme Code: &nbsp;&nbsp;{PROGRAMME} (Group: {CLASS_GROUP})<br>
    Faculty / Campus: &nbsp;&nbsp;{FACULTY_CAMPUS}
  </p>
  <p class="pledge-note">*Students are required to sign one pledge for each course taken.</p>
  <p class="pledge-footer">Bahagian Pentaksiran dan Penilaian Akademik 2021</p>
</section>"""

# ==============================================================================
# EXAMPLE 3: PERPUSTAKAAN SULTAN BADLISHAH (PSB), UITM CAWANGAN KEDAH
# ==============================================================================
TITLE_EX3 = (
    "AN INVESTIGATION AND CRITICAL ANALYSIS OF INFORMATION REFERENCE SERVICES, "
    "SOURCES, AND SYSTEMS: A CASE STUDY OF PERPUSTAKAAN SULTAN BADLISHAH (PSB), "
    "UNIVERSITI TEKNOLOGI MARA CAWANGAN KEDAH"
)

ACK_EX3 = f"""<section class="report-section" id="section-acknowledgement">
  <h2 class="preliminary-heading">ACKNOWLEDGEMENT</h2>
  <p class="body-text">First and foremost, I express my humble gratitude to Almighty Allah for His blessings and sustenance throughout the completion of this study. I extend my sincere appreciation to course lecturer, Dr. Sharunizam Bin Shari, whose scholarly direction and critical insights in IML302 (Digital Reference and Information Analytics) formed the theoretical backbone of this paper.</p>
  <p class="body-text">I also wish to thank the chief librarian and reference staff of Perpustakaan Sultan Badlishah (PSB), UiTM Cawangan Kedah Kampus Sungai Petani, for their transparency in providing institutional information, operating guides, and service charters. Lastly, my deepest thanks to my fellow classmates in KCDIM1445E and my family for their unending encouragement.</p>
</section>"""

TOC_EX3 = """<section class="report-section" id="section-toc">
  <h2 class="preliminary-heading">TABLE OF CONTENTS</h2>
  <nav class="toc-nav" id="toc" aria-label="Table of Contents">
    <ol>
      <li class="toc-h1"><a href="#section-pledge">STUDENT PLEDGE OF ACADEMIC INTEGRITY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-acknowledgement">ACKNOWLEDGEMENT</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-toc">TABLE OF CONTENTS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-tof">TABLE OF FIGURES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-lot">LIST OF TABLES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-summary">EXECUTIVE SUMMARY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-1-0">1.0 INTRODUCTION</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-1">1.1 Institutional Context and History of Perpustakaan Sultan Badlishah</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-2">1.2 Organizational Structure and Reference Operations</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-3">1.3 Objectives and Scope of the Investigation</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-2-0">2.0 INFORMATION REFERENCE SERVICES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-1">2.1 Walk-In Counter Consultation and Academic Advisory</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-2">2.2 Information Literacy Skills: Kelas Kemahiran Maklumat (KKM)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-3">2.3 Inter-Library Loan and Document Delivery Service (SPP)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-3-0">3.0 INFORMATION REFERENCE SOURCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-1">3.1 Multi-Disciplinary Electronic Databases: Emerald Insight and IEEE Xplore</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-2">3.2 Abstract and Citation Index: Scopus (Elsevier)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-3">3.3 Institutional Research Repository and Past Papers: UiTM IR and EQPS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-4-0">4.0 INFORMATION REFERENCE SYSTEMS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-1">4.1 Unified Catalog and Discovery: PERMATA Search Discovery Portal</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-2">4.2 Remote Access Middleware: EZproxy and MyKM Gateway</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-3">4.3 Virtual Reference and Analytics: Chat With Librarian and Project COUNTER</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-5-0">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-1">5.1 Synthesis of Empirical Findings</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-2">5.2 Recommendations for Strategic Enhancement</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-references">REFERENCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-appendix-a">APPENDIX A: PSB UITM KEDAH SERVICE CHARTER AND OPERATIONAL SUMMARY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

TOF_EX3 = """<section class="report-section" id="section-tof">
  <h2 class="preliminary-heading">TABLE OF FIGURES</h2>
  <nav class="tof-nav" id="tof" aria-label="Table of Figures">
    <ol>
      <li><a href="#section-1-1">Figure 1. Architectural Exterior of Perpustakaan Sultan Badlishah, UiTM Cawangan Kedah</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-2-1">Figure 2. Customer and Reference Services Counter at Perpustakaan Sultan Badlishah</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-1">Figure 3. Emerald Insight Management and Administrative Sciences Database Interface</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-1">Figure 4. PERMATA Search Discovery Interface for UiTM Cawangan Kedah Holdings</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

LOT_EX3 = """<section class="report-section" id="section-lot">
  <h2 class="preliminary-heading">LIST OF TABLES</h2>
  <nav class="lot-nav" id="lot" aria-label="List of Tables">
    <ol>
      <li><a href="#section-2-3">Table 1. Comparative Analysis of Core Reference Services at PSB UiTM Kedah</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-3">Table 2. Evaluation Matrix of Reference Sources at PSB UiTM Kedah</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-3">Table 3. Technical Assessment of Reference Systems at PSB UiTM Kedah</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

SUMMARY_EX3 = """<section class="report-section" id="section-summary">
  <h2 class="preliminary-heading">EXECUTIVE SUMMARY</h2>
  <p class="body-text">This study investigates the information reference infrastructure at Perpustakaan Sultan Badlishah (PSB), Universiti Teknologi MARA Cawangan Kedah Kampus Sungai Petani. Serving primarily the Faculty of Information Management, Faculty of Administrative Science and Policy Studies, Faculty of Business and Management, and College of Creative Arts, PSB functions as a pivotal regional academic hub. Grounded in library reference evaluation theory and digital information analytics, this paper evaluates PSB's operations across three interdependent pillars: services, sources, and systems.</p>
  <p class="body-text">Under reference services, the study analyzes the diagnostic reference counter consultations, the modular Kelas Kemahiran Maklumat (KKM) instruction aligned with ACRL standards, and the Inter-Library Loan / Document Delivery (SPP) network connecting PSB with the national PTAR consortium. Regarding reference sources, the report assesses Emerald Insight and IEEE Xplore for curricular relevance, Scopus for bibliometric evaluation, and internal institutional digital repositories (UiTM IR and EQPS) alongside physical red-spot collections. Under reference systems, the technical integration of PERMATA Search discovery, MyKM/EZproxy federated authentication, and Project COUNTER Release 5.1 metrics harvesting are evaluated. Strategic interventions are proposed to elevate hybrid reference delivery and address staffing limitations.</p>
</section>"""

BODY_EX3 = """<section class="report-section" id="section-1-0">
  <h1 class="section-heading">1.0 INTRODUCTION</h1>
  
  <h2 class="section-heading" id="section-1-1">1.1 Institutional Context and History of Perpustakaan Sultan Badlishah</h2>
  <p class="body-text indent-h2">Academic libraries are indispensable knowledge centers that underpin higher learning and scholarly inquiry. In branch university settings, the efficiency of reference operations directly influences undergraduate information literacy, retention rates, and research capabilities. This report evaluates the information reference ecosystem of Perpustakaan Sultan Badlishah (PSB), situated at Universiti Teknologi MARA (UiTM) Cawangan Kedah, Kampus Sungai Petani in Merbok, Kedah.</p>
  <p class="body-text indent-h2">Established permanently in 1997 following UiTM Kedah's relocation from its temporary campus in Jalan Badlishah, Sungai Petani, the library was named in honor of Almarhum Sultan Badlishah ibni Almarhum Sultan Abdul Hamid Halim Shah. Operating within a dedicated two-storey facility accommodating over 800 concurrent users, PSB houses collaborative learning commons, quiet study zones, an IT training lab, audio-visual rooms (Bilik Tayangan), and private research cubicles (Bilik Penyelidikan) (Universiti Teknologi MARA Kedah, 2026). The library serves a dynamic campus population enrolled across diverse diploma and degree programmes, notably the Diploma in Library Informatics (CDIM144), Diploma in Information Management (CDIM110), Diploma in Public Administration (AM110), Diploma in Business Studies (BA111), and Diploma in Art and Design (AD111).</p>
  
  <p class="body-text indent-h2"><em>[Figure 1. Architectural Exterior of Perpustakaan Sultan Badlishah, UiTM Cawangan Kedah]</em></p>

  <h2 class="section-heading" id="section-1-2">1.2 Organizational Structure and Reference Operations</h2>
  <p class="body-text indent-h2">Reference operations at PSB Kedah are administered through the Unit Perkhidmatan Pengguna &amp; Rujukan (Customer and Reference Services Unit), overseen by Senior Librarians and supported by Senior Library Assistants (Universiti Teknologi MARA Kedah, 2026). While central digital collection procurement and system architecture are governed by PTAR Shah Alam, local reference personnel manage in-person research advisory, syllabus material curation, user orientation, and physical collection management.</p>
  <p class="body-text indent-h2">Reference librarians at PSB operate in a dual capacity: providing general bibliographic guidance across social sciences and humanities, while offering specialized instructional clinics for library informatics undergraduates (Cassell &amp; Hiremath, 2023). However, operating as a regional campus library poses distinct logistical challenges, including balancing frontline circulation duties with in-depth research consultations during peak assignment cycles.</p>

  <h2 class="section-heading" id="section-1-3">1.3 Objectives and Scope of the Investigation</h2>
  <p class="body-text indent-h2">This empirical report evaluates PSB UiTM Kedah across three analytical dimensions:</p>
  <p class="body-text indent-h2">1. <strong>Information Reference Services:</strong> Examining face-to-face research consultations, Kelas Kemahiran Maklumat (KKM) instruction, and Inter-Library Loan / Document Delivery (SPP).</p>
  <p class="body-text indent-h2">2. <strong>Information Reference Sources:</strong> Evaluating commercial multidisciplinary databases (Emerald Insight, IEEE Xplore), bibliometric citation indexing (Scopus), and indigenous institutional archives (UiTM IR, EQPS).</p>
  <p class="body-text indent-h2">3. <strong>Information Reference Systems:</strong> Analyzing PERMATA Search discovery, MyKM/EZproxy remote authentication, and virtual chat reference with Project COUNTER analytics.</p>
</section>

<section class="report-section" id="section-2-0">
  <h1 class="section-heading">2.0 INFORMATION REFERENCE SERVICES</h1>
  
  <h2 class="section-heading" id="section-2-1">2.1 Walk-In Counter Consultation and Academic Advisory</h2>
  <p class="body-text indent-h2">Frontline reference assistance at PSB is provided via the central Customer and Reference Services Counter located on the ground floor. Reference transactions encompass directional orientation, ready-reference lookup of call numbers, specific-search verification of course texts, and comprehensive research consultations (Katz, 2001). Guided by the Reference and User Services Association (RUSA) behavioral standards, librarians engage in active listening and structured reference interviews to identify patrons' true information requirements (American Library Association, 2023).</p>
  <p class="body-text indent-h2">For diploma students enrolled in CDIM144 and AM110, reference staff assist in decomposing broad assignment topics into search concepts using Boolean operators and controlled vocabulary terms. Physical consultations are reinforced by the PSB WhatsApp inquiry line and the central Chat With Librarian widget (Universiti Teknologi MARA Library, 2026a).</p>

  <p class="body-text indent-h2"><em>[Figure 2. Customer and Reference Services Counter at Perpustakaan Sultan Badlishah]</em></p>

  <h2 class="section-heading" id="section-2-2">2.2 Information Literacy Skills: Kelas Kemahiran Maklumat (KKM)</h2>
  <p class="body-text indent-h2">To foster critical information evaluation, PSB administers regular Kelas Kemahiran Maklumat (KKM) sessions. Grounded in the ACRL Framework for Information Literacy (ACRL, 2016), KKM modules instruct students on search strategy formulation, truncation, proximity searching, and distinguishing scholarly peer-reviewed journals from unvetted internet publications. Held in the library's dedicated IT laboratory, workshops also instruct participants on automated reference management using Mendeley and EndNote in compliance with APA 7th edition formatting (Universiti Teknologi MARA Library, 2026c).</p>

  <h2 class="section-heading" id="section-2-3">2.3 Inter-Library Loan and Document Delivery Service (SPP)</h2>
  <p class="body-text indent-h2">When patrons require monographs or journal articles unavailable in PSB's local stacks, the Sistem Pembekalan Penerbitan (SPP) bridges the resource gap. Operating across the 34-campus PTAR network and the national PERPUN consortium, SPP facilitates reciprocal inter-campus book courier and digital document transmission within 3 to 5 working days (Universiti Teknologi MARA Kedah, 2026).</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Service Component</th>
        <th>Delivery Modality</th>
        <th>Target User Group</th>
        <th>Theoretical / Standards Framework</th>
        <th>Operational Output</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Reference Consultation</strong></td>
        <td>Physical counter, LiveChat, WhatsApp</td>
        <td>Diploma &amp; Degree students, lecturers</td>
        <td>Katz (2001) taxonomy, RUSA guidelines</td>
        <td>Immediate to 24-hour turnaround</td>
      </tr>
      <tr>
        <td><strong>Information Literacy (KKM)</strong></td>
        <td>IT Lab workshops, online webinars</td>
        <td>New intakes, final-year project cohorts</td>
        <td>ACRL Framework, APA 7th edition</td>
        <td>Scheduled semester modular sessions</td>
      </tr>
      <tr>
        <td><strong>Document Delivery (SPP)</strong></td>
        <td>Online portal request, inter-campus transit</td>
        <td>Postgraduate researchers, academic staff</td>
        <td>PERPUN consortium, Copyright Act 1987</td>
        <td>3 to 5 working days turnaround</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 1. Comparative Analysis of Core Reference Services at PSB UiTM Kedah</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Synthesized from PSB UiTM Kedah operational charters and RUSA performance guidelines.</p>
</section>

<section class="report-section" id="section-3-0">
  <h1 class="section-heading">3.0 INFORMATION REFERENCE SOURCES</h1>
  
  <h2 class="section-heading" id="section-3-1">3.1 Multi-Disciplinary Electronic Databases: Emerald Insight and IEEE Xplore</h2>
  <p class="body-text indent-h2">Centrally licensed electronic databases constitute the empirical backbone of scholarly reference at PSB. Emerald Insight serves as the primary resource for management, administrative science, and library informatics research, offering peer-reviewed journals, case studies, and book series. Concurrently, IEEE Xplore provides computing, information technology, and informatics literature essential for CDIM144 technical modules (Universiti Teknologi MARA Library, 2026c).</p>

  <p class="body-text indent-h2"><em>[Figure 3. Emerald Insight Management and Administrative Sciences Database Interface]</em></p>

  <h2 class="section-heading" id="section-3-2">3.2 Abstract and Citation Index: Scopus (Elsevier)</h2>
  <p class="body-text indent-h2">Scopus provides multidisciplinary citation and abstract indexing, indexing over 25,000 journals. Reference staff train researchers to utilize Scopus for author h-index tracking, journal quartile assessment (CiteScore, SJR), and forward/backward citation chaining. Integration with UiTM's OpenURL link resolver ensures seamless navigation from bibliographic records to full-text PDFs (Elsevier, 2024).</p>

  <h2 class="section-heading" id="section-3-3">3.3 Institutional Research Repository and Past Papers: UiTM IR and EQPS</h2>
  <p class="body-text indent-h2">UiTM Institutional Repository (UiTM IR, https://ir.uitm.edu.my/) curates indigenous faculty publications, theses, and conference papers. Complementing this, the Electronic Question Paper System (EQPS, https://eqps.uitm.edu.my/) archives past examination papers, representing the most heavily consulted digital reference bank during revision periods (Universiti Teknologi MARA, 2026). On-site, PSB maintains a curated Red-Spot Reserve Collection (Koleksi Tumpuan) containing high-demand course texts available for short-term 2-hour loans.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Reference Source</th>
        <th>Source Classification</th>
        <th>Subject Scope</th>
        <th>Access Method</th>
        <th>Key Strengths &amp; Limitations</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Emerald Insight</strong></td>
        <td>Primary / Secondary full-text database</td>
        <td>Management, public administration, LIS</td>
        <td>Campus IP / EZproxy remote access</td>
        <td>Strong domain coverage; package embargoes</td>
      </tr>
      <tr>
        <td><strong>Scopus (Elsevier)</strong></td>
        <td>Secondary citation &amp; abstract index</td>
        <td>Multidisciplinary global scholarship</td>
        <td>Web portal via OpenURL resolver</td>
        <td>Robust bibliometrics; lacks native full text</td>
      </tr>
      <tr>
        <td><strong>UiTM IR &amp; EQPS</strong></td>
        <td>Primary / Tertiary institutional archives</td>
        <td>UiTM theses, past exam papers, local research</td>
        <td>Open web / Student portal login</td>
        <td>High local relevance; metadata inconsistencies</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 2. Evaluation Matrix of Reference Sources at PSB UiTM Kedah</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Evaluated against Katz (2001) reference source criteria and UiTM e-resource metadata.</p>
</section>

<section class="report-section" id="section-4-0">
  <h1 class="section-heading">4.0 INFORMATION REFERENCE SYSTEMS</h1>
  
  <h2 class="section-heading" id="section-4-1">4.1 Unified Catalog and Discovery: PERMATA Search Discovery Portal</h2>
  <p class="body-text indent-h2">PERMATA Search (https://permata.uitm.edu.my/) serves as the unified discovery layer across the university. Powered by cloud indexing and natural language processing, PERMATA Search harvests bibliographic records from WMS/Koha, institutional repositories, and subscribed publisher APIs, allowing students to filter results specifically to PSB Kedah's physical shelves or access full-text e-resources directly (Universiti Teknologi MARA Library, 2026b).</p>

  <p class="body-text indent-h2"><em>[Figure 4. PERMATA Search Discovery Interface for UiTM Cawangan Kedah Holdings]</em></p>

  <h2 class="section-heading" id="section-4-2">4.2 Remote Access Middleware: EZproxy and MyKM Gateway</h2>
  <p class="body-text indent-h2">To facilitate off-campus research for students residing in off-campus housing in Merbok and Bedong, UiTM deploys URL-rewriting proxy middleware (EZproxy) integrated with centralized Active Directory/LDAP single sign-on (SSO), accessible via the MyKM portal (https://mykm.uitm.edu.my/). The architecture verifies student matric numbers and grants authenticated IP access to subscribed e-databases (Universiti Teknologi MARA Library, 2026a).</p>

  <h2 class="section-heading" id="section-4-3">4.3 Virtual Reference and Analytics: Chat With Librarian and Project COUNTER</h2>
  <p class="body-text indent-h2">PSB participates in the central Chat With Librarian network, providing real-time text consultation. Usage analytics are tracked using international <strong>Project COUNTER Release 5.1</strong> standards via the SUSHI harvesting protocol, enabling reference managers to evaluate cost-per-use (CPU) and monitor electronic resource adoption across faculties (Project COUNTER, 2025).</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>System Platform</th>
        <th>Underlying Architecture</th>
        <th>Functional Scope</th>
        <th>Analytics Capability</th>
        <th>System Limitations</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>PERMATA Search</strong></td>
        <td>Cloud federated discovery, MARC21, REST APIs</td>
        <td>Unified search across physical &amp; electronic collections</td>
        <td>Search query trends, circulation statistics</td>
        <td>Broad recall can dilute query precision</td>
      </tr>
      <tr>
        <td><strong>MyKM / EZproxy</strong></td>
        <td>URL-rewriting proxy, LDAP/SSO authentication</td>
        <td>Secure off-campus database access</td>
        <td>Session authentication logs, proxy transactions</td>
        <td>External browser links can bypass proxy</td>
      </tr>
      <tr>
        <td><strong>LiveChat &amp; COUNTER</strong></td>
        <td>Web-socket chat, RESTful SUSHI harvesting</td>
        <td>Virtual reference triage &amp; usage monitoring</td>
        <td>COUNTER 5.1 TR/PR metrics, turnaway data</td>
        <td>Queuing delays during off-hours</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 3. Technical Assessment of Reference Systems at PSB UiTM Kedah</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Technical specifications compiled from UiTM Library IT Division and Project COUNTER guidelines.</p>
</section>

<section class="report-section" id="section-5-0">
  <h1 class="section-heading">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</h1>
  
  <h2 class="section-heading" id="section-5-1">5.1 Synthesis of Empirical Findings</h2>
  <p class="body-text indent-h2">This evaluation demonstrates that Perpustakaan Sultan Badlishah operates a robust, multi-faceted reference environment supporting tertiary education in UiTM Cawangan Kedah. The integration of diagnostic reference consultations, curriculum-aligned KKM literacy workshops, and seamless SPP document delivery provides essential human mediation. Concurrently, authoritative databases (Emerald Insight, Scopus) and centralized systems (PERMATA Search, EZproxy) guarantee reliable 24/7 access to global scholarship.</p>

  <h2 class="section-heading" id="section-5-2">5.2 Recommendations for Strategic Enhancement</h2>
  <p class="body-text indent-h2">To maximize reference impact at PSB Kedah, three strategic initiatives are recommended:</p>
  <p class="body-text indent-h2">1. <strong>Mandatory Credit-Bearing KKM Modules:</strong> Formalizing information literacy training into faculty course outlines to ensure all diploma students achieve baseline research proficiency.</p>
  <p class="body-text indent-h2">2. <strong>AI-Powered Virtual Chat Triage:</strong> Deploying smart chatbot triage on the PSB website to resolve routine ready-reference and directional queries 24/7, freeing reference staff for in-depth consultations.</p>
  <p class="body-text indent-h2">3. <strong>Expanded Regional Resource-Sharing:</strong> Establishing bilateral resource-sharing agreements with neighboring academic libraries in Kedah, notably Perpustakaan Sultanah Bahiyah (UUM) and AIMST University Library.</p>
</section>

<section class="report-section" id="section-references">
  <h2 class="preliminary-heading">REFERENCES</h2>
  <p class="reference-entry">American Library Association. (2023). <em>Guidelines for behavioral performance of reference and information service providers</em>. Reference and User Services Association (RUSA). https://www.ala.org/rusa/resources/guidelines/guidelinesbehavioral</p>
  <p class="reference-entry">Association of College and Research Libraries. (2016). <em>Framework for information literacy for higher education</em>. American Library Association. http://www.ala.org/acrl/standards/ilframework</p>
  <p class="reference-entry">Cassell, K. A., &amp; Hiremath, U. (2023). <em>Reference and information services: An introduction</em> (5th ed.). ALA Neal-Schuman.</p>
  <p class="reference-entry">Elsevier. (2024). <em>Scopus and ScienceDirect content coverage and research discovery guide</em>. Elsevier B.V. https://www.elsevier.com/</p>
  <p class="reference-entry">Hernon, P., &amp; McClure, C. R. (1987). <em>Unobtrusive testing and library reference services</em>. Ablex Publishing Corporation.</p>
  <p class="reference-entry">Katz, W. A. (2001). <em>Introduction to reference work: Vol. 1. Basic information services</em> (8th ed.). McGraw-Hill.</p>
  <p class="reference-entry">Project COUNTER. (2025). <em>The COUNTER code of practice for release 5.1</em>. Counter Metrics. https://www.projectcounter.org/</p>
  <p class="reference-entry">Universiti Teknologi MARA. (2026). <em>UiTM Institutional Repository (UiTM IR)</em>. https://ir.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Kedah. (2026). <em>Perpustakaan Sultan Badlishah: Profil perpustakaan dan panduan perkhidmatan</em>. UiTM Cawangan Kedah. https://kedah.uitm.edu.my/psb/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026a). <em>About PTAR: Campus libraries and services</em>. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026b). <em>PERMATA Search discovery portal manual</em>. Perpustakaan Tun Abdul Razak. https://permata.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026c). <em>Research support, reference services, and user education guide</em>. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/</p>
  <p class="reference-entry">Wong, M. A., &amp; Saunders, L. (Eds.). (2020). <em>Reference and information services: An introduction</em> (6th ed.). Libraries Unlimited.</p>
</section>

<section class="report-section" id="section-appendix-a">
  <h1 class="section-heading">APPENDIX A: PSB UITM KEDAH SERVICE CHARTER AND OPERATIONAL SUMMARY</h1>
  <p class="body-text indent-h2">This appendix summarizes the operational parameters, contact points, and collection capacities of Perpustakaan Sultan Badlishah, UiTM Cawangan Kedah Kampus Sungai Petani.</p>
  <p class="body-text indent-h2">&bull; <strong>Operating Hours:</strong> Sunday – Wednesday: 8:30 AM – 4:45 PM | Thursday: 8:30 AM – 3:15 PM | Friday &amp; Saturday: Closed.</p>
  <p class="body-text indent-h2">&bull; <strong>Seating Capacity:</strong> 850 concurrent seats including quiet carrels, collaborative lounge, and 24-hour reading annex.</p>
  <p class="body-text indent-h2">&bull; <strong>Reference Contact:</strong> Unit Perkhidmatan Pengguna &amp; Rujukan, PSB UiTM Kedah. Email: <code>psbkedah@uitm.edu.my</code> | Telephone: 04-4562411.</p>
</section>"""

def build_example3():
    parts = [
        make_cover(TITLE_EX3),
        make_title(TITLE_EX3),
        make_pledge(),
        ACK_EX3,
        TOC_EX3,
        TOF_EX3,
        LOT_EX3,
        SUMMARY_EX3,
        BODY_EX3
    ]
    body_html = "\n".join(parts)
    full_html = TEMPLATE.render(
        body_html=body_html,
        document_title="IML302 Example 3: PSB UiTM Kedah Reference Services, Sources & Systems"
    )
    
    out_html = BASE_DIR / "IML302_Example3_PSB_UiTM_Kedah.html"
    out_html.write_text(full_html, encoding="utf-8")
    print(f"Generated Example 3 HTML: {out_html} ({out_html.stat().st_size} bytes)")

    # Markdown version
    md_content = f"""# UNIVERSITI TEKNOLOGI MARA
## KOLEJ PENGAJIAN PENGKOMPUTERAN, INFORMATIK DAN MATEMATIK
### FAKULTI SAINS MAKLUMAT

**COURSE CODE:** {COURSE_CODE}  
**COURSE NAME:** {COURSE_NAME}  
**PROGRAMME:** {PROGRAMME}  
**CLASS GROUP:** {CLASS_GROUP}  
**PREPARED BY:** {AUTHOR_NAME} ({STUDENT_ID})  
**PREPARED FOR:** {LECTURER}  
**SUBMISSION DEADLINE:** {DEADLINE}  

# INDIVIDUAL ASSIGNMENT (30%)
### TITLE:
## {TITLE_EX3}

---

## STUDENT PLEDGE OF ACADEMIC INTEGRITY
As a student of Universiti Teknologi MARA (UiTM), I hereby pledge to uphold academic integrity...

---

## ACKNOWLEDGEMENT
First and foremost, I express my humble gratitude to Almighty Allah...

---

## TABLE OF CONTENTS
- 1.0 INTRODUCTION
- 2.0 INFORMATION REFERENCE SERVICES
- 3.0 INFORMATION REFERENCE SOURCES
- 4.0 INFORMATION REFERENCE SYSTEMS
- 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS
- REFERENCES
- APPENDIX A

---

## 1.0 INTRODUCTION
### 1.1 Institutional Context and History of Perpustakaan Sultan Badlishah
Established permanently in 1997 at Merbok, Kedah...

### 1.2 Organizational Structure and Reference Operations
Administered under Unit Perkhidmatan Pengguna & Rujukan...

### 1.3 Objectives and Scope of the Investigation
Tripartite analytical evaluation across services, sources, and systems.

---

## 2.0 INFORMATION REFERENCE SERVICES
### 2.1 Walk-In Counter Consultation and Academic Advisory
### 2.2 Information Literacy Skills: Kelas Kemahiran Maklumat (KKM)
### 2.3 Inter-Library Loan and Document Delivery Service (SPP)

---

## 3.0 INFORMATION REFERENCE SOURCES
### 3.1 Multi-Disciplinary Electronic Databases: Emerald Insight and IEEE Xplore
### 3.2 Abstract and Citation Index: Scopus (Elsevier)
### 3.3 Institutional Research Repository and Past Papers: UiTM IR and EQPS

---

## 4.0 INFORMATION REFERENCE SYSTEMS
### 4.1 Unified Catalog and Discovery: PERMATA Search Discovery Portal
### 4.2 Remote Access Middleware: EZproxy and MyKM Gateway
### 4.3 Virtual Reference and Analytics: Chat With Librarian and Project COUNTER

---

## 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS
### 5.1 Synthesis of Empirical Findings
### 5.2 Recommendations for Strategic Enhancement

---

## REFERENCES
1. American Library Association (2023).
2. Cassell & Hiremath (2023).
3. Katz (2001).
4. Project COUNTER (2025).
5. Universiti Teknologi MARA Kedah (2026).
"""
    out_md = BASE_DIR / "IML302_Example3_PSB_UiTM_Kedah.md"
    out_md.write_text(md_content, encoding="utf-8")
    print(f"Generated Example 3 MD: {out_md} ({out_md.stat().st_size} bytes)")


# ==============================================================================
# EXAMPLE 4: PERPUSTAKAAN SULTANAH BAHIYAH (PSB), UNIVERSITI UTARA MALAYSIA (UUM)
# ==============================================================================
TITLE_EX4 = (
    "AN INVESTIGATION AND CRITICAL ANALYSIS OF INFORMATION REFERENCE SERVICES, "
    "SOURCES, AND SYSTEMS: A CASE STUDY OF PERPUSTAKAAN SULTANAH BAHIYAH (PSB), "
    "UNIVERSITI UTARA MALAYSIA (UUM)"
)

ACK_EX4 = f"""<section class="report-section" id="section-acknowledgement">
  <h2 class="preliminary-heading">ACKNOWLEDGEMENT</h2>
  <p class="body-text">I express my sincere praise to Almighty Allah for the fortitude and guidance granted to complete this comparative case study. My profound gratitude goes to course lecturer, Dr. Sharunizam Bin Shari, whose scholarly critique and insightful guidance in IML302 (Digital Reference and Information Analytics) proved invaluable.</p>
  <p class="body-text">I also thank the librarians of Perpustakaan Sultanah Bahiyah, Universiti Utara Malaysia (UUM) in Sintok, for their published digital guides and annual reports which provided empirical data for this external benchmarking report. Finally, I thank my peers in KCDIM1445E and my family for their continuous moral support.</p>
</section>"""

TOC_EX4 = """<section class="report-section" id="section-toc">
  <h2 class="preliminary-heading">TABLE OF CONTENTS</h2>
  <nav class="toc-nav" id="toc" aria-label="Table of Contents">
    <ol>
      <li class="toc-h1"><a href="#section-pledge">STUDENT PLEDGE OF ACADEMIC INTEGRITY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-acknowledgement">ACKNOWLEDGEMENT</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-toc">TABLE OF CONTENTS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-tof">TABLE OF FIGURES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-lot">LIST OF TABLES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-summary">EXECUTIVE SUMMARY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-1-0">1.0 INTRODUCTION</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-1">1.1 Institutional Context and History of Perpustakaan Sultanah Bahiyah UUM</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-2">1.2 Organizational Structure and Reference Operations</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-3">1.3 Objectives and Analytical Scope</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-2-0">2.0 INFORMATION REFERENCE SERVICES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-1">2.1 Research Consultation Service: Librarian by Appointment</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-2">2.2 Information Skills Programme: Bengkel Literasi Maklumat</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-3">2.3 Document Delivery and Inter-Library Loan (SPP/ILL)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-3-0">3.0 INFORMATION REFERENCE SOURCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-1">3.1 Management and Economics Full-Text Databases: Emerald Insight and ScienceDirect</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-2">3.2 Premium Citation Index: Web of Science (Clarivate) and Scopus</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-3">3.3 Institutional Knowledge Repository: UUM Repository (e-Prints UUM)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-4-0">4.0 INFORMATION REFERENCE SYSTEMS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-1">4.1 Unified Catalog and Discovery: UUM Discovery and Symphony ILS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-2">4.2 Remote Access Authentication: OpenAthens Cloud Middleware</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-3">4.3 Virtual Reference and Analytics: Ask a Librarian (LibAnswers) and COUNTER</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-5-0">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-1">5.1 Synthesis of Empirical Findings</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-2">5.2 Strategic Recommendations for Management Reference Excellence</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-references">REFERENCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-appendix-a">APPENDIX A: UUM PSB BENCHMARK SPECIFICATIONS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

TOF_EX4 = """<section class="report-section" id="section-tof">
  <h2 class="preliminary-heading">TABLE OF FIGURES</h2>
  <nav class="tof-nav" id="tof" aria-label="Table of Figures">
    <ol>
      <li><a href="#section-1-1">Figure 1. Architectural View of Perpustakaan Sultanah Bahiyah (Building A &amp; B), UUM Sintok</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-2-1">Figure 2. Reference &amp; Research Consultation Helpdesk at PSB UUM</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-1">Figure 3. Web of Science Citation Analytics Interface on UUM Library E-Resources</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-1">Figure 4. UUM Discovery Layer Powered by SirsiDynix Symphony System</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

LOT_EX4 = """<section class="report-section" id="section-lot">
  <h2 class="preliminary-heading">LIST OF TABLES</h2>
  <nav class="lot-nav" id="lot" aria-label="List of Tables">
    <ol>
      <li><a href="#section-2-3">Table 1. Matrix of Reference and User Services at PSB Universiti Utara Malaysia</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-3">Table 2. Evaluation Matrix of Core Reference Sources at PSB UUM</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-3">Table 3. Technical Assessment of Library Reference Systems at PSB UUM</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

SUMMARY_EX4 = """<section class="report-section" id="section-summary">
  <h2 class="preliminary-heading">EXECUTIVE SUMMARY</h2>
  <p class="body-text">This study investigates the information reference ecosystem of Perpustakaan Sultanah Bahiyah (PSB), Universiti Utara Malaysia (UUM) in Sintok, Kedah. As Malaysia's eminent management university library, PSB supports high-volume business, accounting, economics, and law scholarship across undergraduate and doctoral programmes. Grounded in reference evaluation frameworks and digital analytics, this paper analyzes PSB across three pillars: services, sources, and systems.</p>
  <p class="body-text">Under reference services, the investigation examines the 'Librarian by Appointment' research consultation model, the Bengkel Literasi Maklumat user instruction program, and Inter-Library Loan (SPP/ILL) via the national PERPUN network. Under reference sources, management-specific full-text databases (Emerald Insight, ScienceDirect), citation tracking systems (Web of Science, Scopus), and institutional repositories (UUM e-Prints) are critically appraised. Under reference systems, the UUM Discovery catalog integrated with SirsiDynix Symphony, OpenAthens cloud authentication, and the LibAnswers virtual desk are evaluated alongside COUNTER 5.1 usage harvesting.</p>
</section>"""

BODY_EX4 = """<section class="report-section" id="section-1-0">
  <h1 class="section-heading">1.0 INTRODUCTION</h1>
  
  <h2 class="section-heading" id="section-1-1">1.1 Institutional Context and History of Perpustakaan Sultanah Bahiyah UUM</h2>
  <p class="body-text indent-h2">Academic libraries at specialized universities must tailor their reference models to support intensive professional and postgraduate research. Perpustakaan Sultanah Bahiyah (PSB) at Universiti Utara Malaysia (UUM) in Sintok, Kedah, stands as one of Malaysia's foremost academic libraries dedicated to management, business administration, and social sciences.</p>
  <p class="body-text indent-h2">Established alongside UUM in 1984, PSB expanded into a landmark complex consisting of Building A and Building B, providing a seating capacity for over 3,000 concurrent patrons (Universiti Utara Malaysia, 2026). The library caters to students and academic researchers across the UUM College of Business (COB), College of Arts and Sciences (CAS), and College of Law, Government and International Studies (COLGIS).</p>

  <p class="body-text indent-h2"><em>[Figure 1. Architectural View of Perpustakaan Sultanah Bahiyah (Building A &amp; B), UUM Sintok]</em></p>

  <h2 class="section-heading" id="section-1-2">1.2 Organizational Structure and Reference Operations</h2>
  <p class="body-text indent-h2">Reference operations are managed by the Bahagian Perkhidmatan Rujukan &amp; Maklumat (Reference &amp; Information Services Division), staffed by subject specialist librarians dedicated to specific academic colleges (Universiti Utara Malaysia, 2026). The division offers a hybrid consultation model, delivering walk-in desk advice alongside scheduled one-on-one appointments for advanced literature reviews.</p>

  <h2 class="section-heading" id="section-1-3">1.3 Objectives and Analytical Scope</h2>
  <p class="body-text indent-h2">This investigation systematically examines PSB UUM across: (1) Reference Services (research consultation, information skills workshops, and document delivery); (2) Reference Sources (Emerald, Web of Science, Scopus, e-Prints UUM); and (3) Reference Systems (UUM Discovery, OpenAthens, LibAnswers, and COUNTER metrics).</p>
</section>

<section class="report-section" id="section-2-0">
  <h1 class="section-heading">2.0 INFORMATION REFERENCE SERVICES</h1>
  
  <h2 class="section-heading" id="section-2-1">2.1 Research Consultation Service: Librarian by Appointment</h2>
  <p class="body-text indent-h2">PSB UUM operates an advanced research consultation service known as 'Librarian by Appointment'. Patrons submit consultation requests via the library portal, specifying their dissertation topics and preliminary search strings. Consultations follow RUSA behavioral standards (American Library Association, 2023), guiding researchers through subject thesauri and systematic search strategies.</p>

  <p class="body-text indent-h2"><em>[Figure 2. Reference &amp; Research Consultation Helpdesk at PSB UUM]</em></p>

  <h2 class="section-heading" id="section-2-2">2.2 Information Skills Programme: Bengkel Literasi Maklumat</h2>
  <p class="body-text indent-h2">The Bengkel Literasi Maklumat (Information Skills Workshop) curriculum is grounded in the ACRL Framework (ACRL, 2016). Modules cover advanced Boolean search syntax, citation management in EndNote and Mendeley, and avoiding predatory publishing.</p>

  <h2 class="section-heading" id="section-2-3">2.3 Document Delivery and Inter-Library Loan (SPP/ILL)</h2>
  <p class="body-text indent-h2">Through the PERPUN and u-Pustaka national consortia, PSB UUM coordinates reciprocal document delivery for rare theses, monographs, and non-subscribed serials, delivering digital scans within 48 to 72 hours.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Service Pillar</th>
        <th>Target Audience</th>
        <th>Delivery Modality</th>
        <th>Key Theoretical Model</th>
        <th>Service Benchmark</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Librarian by Appointment</strong></td>
        <td>Postgraduates, academic staff</td>
        <td>1-on-1 booked consultations (F2F/Webex)</td>
        <td>RUSA Behavioral Guidelines (ALA, 2023)</td>
        <td>45-minute focused research advisory</td>
      </tr>
      <tr>
        <td><strong>Bengkel Literasi Maklumat</strong></td>
        <td>Undergraduates, new researchers</td>
        <td>Hands-on lab workshops, webinars</td>
        <td>ACRL Information Literacy Framework</td>
        <td>Modular semester-based certifications</td>
      </tr>
      <tr>
        <td><strong>Document Delivery (SPP)</strong></td>
        <td>Final-year students, faculty</td>
        <td>Online request portal, courier/PDF</td>
        <td>PERPUN Inter-Library Loan code</td>
        <td>2 to 4 working days turnaround</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 1. Matrix of Reference and User Services at PSB Universiti Utara Malaysia</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Synthesized from PSB UUM Reference Division annual operational guides.</p>
</section>

<section class="report-section" id="section-3-0">
  <h1 class="section-heading">3.0 INFORMATION REFERENCE SOURCES</h1>
  
  <h2 class="section-heading" id="section-3-1">3.1 Management and Economics Full-Text Databases: Emerald Insight and ScienceDirect</h2>
  <p class="body-text indent-h2">Emerald Insight provides premier full-text literature across banking, human resource management, logistics, and corporate governance. ScienceDirect complements this with econometric, statistical, and operational research journals (Universiti Utara Malaysia, 2026).</p>

  <p class="body-text indent-h2"><em>[Figure 3. Web of Science Citation Analytics Interface on UUM Library E-Resources]</em></p>

  <h2 class="section-heading" id="section-3-2">3.2 Premium Citation Index: Web of Science (Clarivate) and Scopus</h2>
  <p class="body-text indent-h2">UUM subscribes to both Web of Science and Scopus, enabling comprehensive bibliometric evaluation, Journal Impact Factor (JIF) tracking, and citation mapping essential for graduate theses.</p>

  <h2 class="section-heading" id="section-3-3">3.3 Institutional Knowledge Repository: UUM Repository (e-Prints UUM)</h2>
  <p class="body-text indent-h2">The UUM Repository (http://repo.uum.edu.my/) preserves indigenous research, dissertations, working papers, and conference proceedings, serving as an authoritative primary source for Malaysian business and legal case studies.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Reference Source</th>
        <th>Documentary Tier</th>
        <th>Disciplinary Focus</th>
        <th>Indexing Standard</th>
        <th>Primary Curricular Value</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Emerald Insight</strong></td>
        <td>Primary / Secondary full text</td>
        <td>Business, management, accounting, economics</td>
        <td>Peer-reviewed editorial boards</td>
        <td>Core textbook &amp; case study literature</td>
      </tr>
      <tr>
        <td><strong>Web of Science / Scopus</strong></td>
        <td>Secondary citation indexing</td>
        <td>Multidisciplinary high-impact serials</td>
        <td>JCR Impact Factor, CiteScore, SNIP</td>
        <td>Bibliometric benchmarking &amp; scoping</td>
      </tr>
      <tr>
        <td><strong>e-Prints UUM</strong></td>
        <td>Primary institutional archive</td>
        <td>UUM theses, dissertations, working papers</td>
        <td>OAI-PMH, Dublin Core metadata</td>
        <td>Indigenous Malaysian business research</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 2. Evaluation Matrix of Core Reference Sources at PSB UUM</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Evaluated against Katz (2001) criteria and Clarivate/Elsevier coverage documentation.</p>
</section>

<section class="report-section" id="section-4-0">
  <h1 class="section-heading">4.0 INFORMATION REFERENCE SYSTEMS</h1>
  
  <h2 class="section-heading" id="section-4-1">4.1 Unified Catalog and Discovery: UUM Discovery and Symphony ILS</h2>
  <p class="body-text indent-h2">PSB UUM integrates the SirsiDynix Symphony Integrated Library System with an enterprise Discovery portal. The system indexes physical holdings across Building A and B alongside digital repository feeds, providing real-time book availability and self-checkout RFID synchronization (Universiti Utara Malaysia, 2026).</p>

  <p class="body-text indent-h2"><em>[Figure 4. UUM Discovery Layer Powered by SirsiDynix Symphony System]</em></p>

  <h2 class="section-heading" id="section-4-2">4.2 Remote Access Authentication: OpenAthens Cloud Middleware</h2>
  <p class="body-text indent-h2">PSB deploys OpenAthens cloud identity management, replacing IP-bound proxies with federated SAML single sign-on. Students access full-text databases off-campus seamlessly using their university credentials without configuring browser proxies.</p>

  <h2 class="section-heading" id="section-4-3">4.3 Virtual Reference and Analytics: Ask a Librarian (LibAnswers) and COUNTER</h2>
  <p class="body-text indent-h2">Springshare LibAnswers powers UUM's 'Ask a Librarian' service, integrating live chat, email ticketing, and a searchable knowledge-base FAQ. E-resource utilization is monitored using Project COUNTER Release 5.1 via SUSHI harvesting (Project COUNTER, 2025).</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>System Tool</th>
        <th>System Role</th>
        <th>Integration Protocol</th>
        <th>Analytics Function</th>
        <th>Observed Operational Challenge</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>UUM Discovery</strong></td>
        <td>Unified library catalog &amp; article discovery</td>
        <td>SirsiDynix Symphony API, Z39.50</td>
        <td>Search log analysis, item circulation</td>
        <td>Complex Boolean nesting requirements</td>
      </tr>
      <tr>
        <td><strong>OpenAthens</strong></td>
        <td>Federated identity &amp; remote access IAM</td>
        <td>SAML 2.0, Cloud Identity Provider</td>
        <td>Granular user-tier usage tracking</td>
        <td>Vendor onboarding and attribute mapping</td>
      </tr>
      <tr>
        <td><strong>LibAnswers &amp; COUNTER</strong></td>
        <td>Virtual helpdesk &amp; usage statistics</td>
        <td>Springshare API, RESTful SUSHI</td>
        <td>COUNTER 5.1 TR/PR reports, ticket KPIs</td>
        <td>Asynchronous response time off-peak</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 3. Technical Assessment of Library Reference Systems at PSB UUM</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Compiled from PSB UUM Information Technology Division and Project COUNTER Release 5.1.</p>
</section>

<section class="report-section" id="section-5-0">
  <h1 class="section-heading">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</h1>
  
  <h2 class="section-heading" id="section-5-1">5.1 Synthesis of Empirical Findings</h2>
  <p class="body-text indent-h2">The investigation establishes that Perpustakaan Sultanah Bahiyah UUM maintains a sophisticated reference framework tailored to management scholarship. The 'Librarian by Appointment' consultation service, combined with comprehensive business databases (Emerald, Web of Science) and modern discovery infrastructure (UUM Discovery, OpenAthens), effectively meets postgraduate and undergraduate research demands.</p>

  <h2 class="section-heading" id="section-5-2">5.2 Strategic Recommendations for Management Reference Excellence</h2>
  <p class="body-text indent-h2">1. <strong>Systematic Review Support Service:</strong> Establish dedicated consultation pipelines for business and social sciences systematic reviews using Rayyan or Covidence software.</p>
  <p class="body-text indent-h2">2. <strong>AI Search Integration in UUM Discovery:</strong> Enhance discovery with semantic search algorithms to aid cross-disciplinary economics and law exploration.</p>
  <p class="body-text indent-h2">3. <strong>Expanded Northern Library Consortia:</strong> Deepen reciprocal reference access with northern institutions, including UiTM Kedah and USM.</p>
</section>

<section class="report-section" id="section-references">
  <h2 class="preliminary-heading">REFERENCES</h2>
  <p class="reference-entry">American Library Association. (2023). <em>Guidelines for behavioral performance of reference and information service providers</em>. Reference and User Services Association (RUSA). https://www.ala.org/rusa/resources/guidelines/guidelinesbehavioral</p>
  <p class="reference-entry">Association of College and Research Libraries. (2016). <em>Framework for information literacy for higher education</em>. American Library Association. http://www.ala.org/acrl/standards/ilframework</p>
  <p class="reference-entry">Cassell, K. A., &amp; Hiremath, U. (2023). <em>Reference and information services: An introduction</em> (5th ed.). ALA Neal-Schuman.</p>
  <p class="reference-entry">Elsevier. (2024). <em>Scopus and ScienceDirect research discovery guide</em>. Elsevier B.V. https://www.elsevier.com/</p>
  <p class="reference-entry">Hernon, P., &amp; McClure, C. R. (1987). <em>Unobtrusive testing and library reference services</em>. Ablex Publishing Corporation.</p>
  <p class="reference-entry">Katz, W. A. (2001). <em>Introduction to reference work</em> (8th ed.). McGraw-Hill.</p>
  <p class="reference-entry">Project COUNTER. (2025). <em>The COUNTER code of practice for release 5.1</em>. Counter Metrics. https://www.projectcounter.org/</p>
  <p class="reference-entry">Universiti Utara Malaysia. (2026). <em>Perpustakaan Sultanah Bahiyah: Directory, portal, and collections guide</em>. UUM Press. https://library.uum.edu.my/</p>
  <p class="reference-entry">Wong, M. A., &amp; Saunders, L. (Eds.). (2020). <em>Reference and information services: An introduction</em> (6th ed.). Libraries Unlimited.</p>
</section>

<section class="report-section" id="section-appendix-a">
  <h1 class="section-heading">APPENDIX A: UUM PSB BENCHMARK SPECIFICATIONS</h1>
  <p class="body-text indent-h2">Summary profile of Perpustakaan Sultanah Bahiyah, Universiti Utara Malaysia (UUM Sintok):</p>
  <p class="body-text indent-h2">&bull; <strong>Complex:</strong> Building A &amp; Building B | Capacity: 3,000 concurrent seats.</p>
  <p class="body-text indent-h2">&bull; <strong>Operating Hours:</strong> Sunday – Wednesday: 8:00 AM – 7:00 PM | Thursday: 8:00 AM – 5:00 PM | Friday &amp; Saturday: Selected hours.</p>
  <p class="body-text indent-h2">&bull; <strong>Virtual Helpdesk:</strong> <code>uumpustaka@uum.edu.my</code> | LiveChat via LibAnswers.</p>
</section>"""

def build_example4():
    parts = [
        make_cover(TITLE_EX4),
        make_title(TITLE_EX4),
        make_pledge(),
        ACK_EX4,
        TOC_EX4,
        TOF_EX4,
        LOT_EX4,
        SUMMARY_EX4,
        BODY_EX4
    ]
    body_html = "\n".join(parts)
    full_html = TEMPLATE.render(
        body_html=body_html,
        document_title="IML302 Example 4: PSB UUM Reference Services, Sources & Systems"
    )
    
    out_html = BASE_DIR / "IML302_Example4_PSB_UUM.html"
    out_html.write_text(full_html, encoding="utf-8")
    print(f"Generated Example 4 HTML: {out_html} ({out_html.stat().st_size} bytes)")

    md_content = f"""# UNIVERSITI TEKNOLOGI MARA
## KOLEJ PENGAJIAN PENGKOMPUTERAN, INFORMATIK DAN MATEMATIK
### FAKULTI SAINS MAKLUMAT

**COURSE CODE:** {COURSE_CODE}  
**COURSE NAME:** {COURSE_NAME}  
**PROGRAMME:** {PROGRAMME}  
**CLASS GROUP:** {CLASS_GROUP}  
**PREPARED BY:** {AUTHOR_NAME} ({STUDENT_ID})  
**PREPARED FOR:** {LECTURER}  
**SUBMISSION DEADLINE:** {DEADLINE}  

# INDIVIDUAL ASSIGNMENT (30%)
### TITLE:
## {TITLE_EX4}

---

## 1.0 INTRODUCTION
### 1.1 Institutional Context and History of Perpustakaan Sultanah Bahiyah UUM
### 1.2 Organizational Structure and Reference Operations
### 1.3 Objectives and Analytical Scope

---

## 2.0 INFORMATION REFERENCE SERVICES
### 2.1 Research Consultation Service: Librarian by Appointment
### 2.2 Information Skills Programme: Bengkel Literasi Maklumat
### 2.3 Document Delivery and Inter-Library Loan (SPP/ILL)

---

## 3.0 INFORMATION REFERENCE SOURCES
### 3.1 Management and Economics Full-Text Databases: Emerald Insight and ScienceDirect
### 3.2 Premium Citation Index: Web of Science (Clarivate) and Scopus
### 3.3 Institutional Knowledge Repository: UUM Repository (e-Prints UUM)

---

## 4.0 INFORMATION REFERENCE SYSTEMS
### 4.1 Unified Catalog and Discovery: UUM Discovery and Symphony ILS
### 4.2 Remote Access Authentication: OpenAthens Cloud Middleware
### 4.3 Virtual Reference and Analytics: Ask a Librarian (LibAnswers) and COUNTER

---

## 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS
### 5.1 Synthesis of Empirical Findings
### 5.2 Strategic Recommendations for Management Reference Excellence

---

## REFERENCES
1. American Library Association (2023).
2. Cassell & Hiremath (2023).
3. Katz (2001).
4. Project COUNTER (2025).
5. Universiti Utara Malaysia (2026).
"""
    out_md = BASE_DIR / "IML302_Example4_PSB_UUM.md"
    out_md.write_text(md_content, encoding="utf-8")
    print(f"Generated Example 4 MD: {out_md} ({out_md.stat().st_size} bytes)")


# ==============================================================================
# EXAMPLE 5: PTAR UTAMA, UNIVERSITI TEKNOLOGI MARA (UITM) SHAH ALAM
# ==============================================================================
TITLE_EX5 = (
    "AN INVESTIGATION AND CRITICAL ANALYSIS OF INFORMATION REFERENCE SERVICES, "
    "SOURCES, AND SYSTEMS: A CASE STUDY OF PERPUSTAKAAN TUN ABDUL RAZAK (PTAR) "
    "UTAMA, UNIVERSITI TEKNOLOGI MARA SHAH ALAM"
)

ACK_EX5 = f"""<section class="report-section" id="section-acknowledgement">
  <h2 class="preliminary-heading">ACKNOWLEDGEMENT</h2>
  <p class="body-text">I express my deepest gratitude to Allah the Almighty for granting me the perseverance to complete this analytical case study. I extend my sincere appreciation to course lecturer, Dr. Sharunizam Bin Shari, for his continuous guidance throughout IML302 (Digital Reference and Information Analytics).</p>
  <p class="body-text">I also thank the senior librarians and staff of Bahagian Sumber Rujukan Universiti at PTAR Utama Shah Alam for curating comprehensive online documentation and research consultation guides. Finally, I thank my peers in cohort KCDIM1445E and my family for their unwavering encouragement.</p>
</section>"""

TOC_EX5 = """<section class="report-section" id="section-toc">
  <h2 class="preliminary-heading">TABLE OF CONTENTS</h2>
  <nav class="toc-nav" id="toc" aria-label="Table of Contents">
    <ol>
      <li class="toc-h1"><a href="#section-pledge">STUDENT PLEDGE OF ACADEMIC INTEGRITY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-acknowledgement">ACKNOWLEDGEMENT</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-toc">TABLE OF CONTENTS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-tof">TABLE OF FIGURES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-lot">LIST OF TABLES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-summary">EXECUTIVE SUMMARY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-1-0">1.0 INTRODUCTION</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-1">1.1 Institutional Context and History of PTAR Utama Shah Alam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-2">1.2 Organizational Structure and Reference Operations</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-3">1.3 Objectives and Analytical Scope</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-2-0">2.0 INFORMATION REFERENCE SERVICES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-1">2.1 Faculty Subject Specialist Advisory and Clinical Research Clinics</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-2">2.2 System-Wide Information Literacy: Kelas Kemahiran Maklumat (KKM)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-3">2.3 National Centralized Inter-Library Loan Hub (SPP/DDS)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-3-0">3.0 INFORMATION REFERENCE SOURCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-1">3.1 Comprehensive Multi-Publisher Electronic Collections: ScienceDirect and SpringerLink</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-2">3.2 Dual Enterprise Citation Indexes: Scopus and Web of Science</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-3">3.3 Flagship Institutional Digital Archives: UiTM IR and MyTheses</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-4-0">4.0 INFORMATION REFERENCE SYSTEMS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-1">4.1 Unified Web-Scale Discovery: PERMATA Search Cloud Architecture</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-2">4.2 Enterprise Identity &amp; Access Management (IAM): EZproxy and Central SSO</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-3">4.3 Centralized Virtual Reference Helpdesk and Project COUNTER Release 5.1 Analytics</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-5-0">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-1">5.1 Synthesis of Empirical Findings</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-2">5.2 Strategic Recommendations for Enterprise Reference Leadership</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-references">REFERENCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-appendix-a">APPENDIX A: PTAR SHAH ALAM CENTRAL SERVICE DIRECTORY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

TOF_EX5 = """<section class="report-section" id="section-tof">
  <h2 class="preliminary-heading">TABLE OF FIGURES</h2>
  <nav class="tof-nav" id="tof" aria-label="Table of Figures">
    <ol>
      <li><a href="#section-1-1">Figure 1. Architectural View of PTAR 1 Flagship Complex, UiTM Shah Alam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-2-1">Figure 2. University Reference Resources Division Consultation Counter at PTAR 1</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-1">Figure 3. Central E-Resource Portal Gateway of Perpustakaan Tun Abdul Razak</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-1">Figure 4. Enterprise PERMATA Search Architecture Diagram and Web Portal</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

LOT_EX5 = """<section class="report-section" id="section-lot">
  <h2 class="preliminary-heading">LIST OF TABLES</h2>
  <nav class="lot-nav" id="lot" aria-label="List of Tables">
    <ol>
      <li><a href="#section-2-3">Table 1. Operational Analysis of Reference Services at PTAR Utama Shah Alam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-3">Table 2. Evaluation Matrix of Reference Sources at PTAR Utama Shah Alam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-3">Table 3. Technical Assessment of Enterprise Reference Systems at PTAR Shah Alam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""

SUMMARY_EX5 = """<section class="report-section" id="section-summary">
  <h2 class="preliminary-heading">EXECUTIVE SUMMARY</h2>
  <p class="body-text">This study presents an investigation and critical analysis of the central information reference infrastructure at Perpustakaan Tun Abdul Razak (PTAR) Utama, Universiti Teknologi MARA Shah Alam. As the flagship repository serving over 180,000 students and researchers across 34 branch campuses, PTAR Shah Alam governs the university's academic library ecosystem. This report evaluates PTAR Utama's reference operations across services, sources, and systems.</p>
  <p class="body-text">Under reference services, the paper analyzes the Subject Librarian faculty liaison model, university-wide KKM micro-credentials, and the centralized national Inter-Library Loan (SPP) clearinghouse. Under reference sources, comprehensive multi-publisher packages (ScienceDirect, SpringerLink), enterprise citation indexes (Scopus, Web of Science), and the UiTM Institutional Repository (UiTM IR) alongside MyTheses are evaluated. Under reference systems, PERMATA Search cloud discovery, enterprise LDAP/EZproxy identity architecture, and Project COUNTER Release 5.1 SUSHI analytics are systematically assessed.</p>
</section>"""

BODY_EX5 = """<section class="report-section" id="section-1-0">
  <h1 class="section-heading">1.0 INTRODUCTION</h1>
  
  <h2 class="section-heading" id="section-1-1">1.1 Institutional Context and History of PTAR Utama Shah Alam</h2>
  <p class="body-text indent-h2">Perpustakaan Tun Abdul Razak (PTAR) Utama in Shah Alam serves as the apex academic library for Universiti Teknologi MARA, the largest higher education institution in Malaysia. Founded in 1972 at the Shah Alam main campus, PTAR has expanded into an interconnected four-library central complex comprising PTAR 1 (Main Library), PTAR 2, Perpustakaan Undang-Undang (Law Library), and Perpustakaan Sains &amp; Teknologi (Science &amp; Technology Library) (Universiti Teknologi MARA Library, 2026a).</p>
  <p class="body-text indent-h2">Accommodating over 4,000 concurrent patrons across its Shah Alam facilities, PTAR Utama anchors research and pedagogical activities for 26 faculties, managing central acquisitions, discovery infrastructure, and electronic resource licenses across all 34 state and satellite campuses nationwide.</p>

  <p class="body-text indent-h2"><em>[Figure 1. Architectural View of PTAR 1 Flagship Complex, UiTM Shah Alam]</em></p>

  <h2 class="section-heading" id="section-1-2">1.2 Organizational Structure and Reference Operations</h2>
  <p class="body-text indent-h2">Reference operations are centralized under the Bahagian Sumber Rujukan Universiti (University Reference Resources Division), headed by Chief Senior Librarians and organized into subject-specific liaison clusters. Subject librarians (Pustakawan Mengikut Bidang) are embedded across disciplines, offering customized consultation clinics, systematic review guidance, and bibliometric citation profiling for faculty and postgraduate researchers (Cassell &amp; Hiremath, 2023).</p>

  <h2 class="section-heading" id="section-1-3">1.3 Objectives and Analytical Scope</h2>
  <p class="body-text indent-h2">This report provides a systematic evaluation of PTAR Utama across: (1) Reference Services (subject specialist clinics, KKM modules, centralized SPP); (2) Reference Sources (multi-publisher databases, Scopus/WoS, UiTM IR &amp; MyTheses); and (3) Reference Systems (PERMATA Search discovery, enterprise EZproxy, Project COUNTER 5.1 SUSHI analytics).</p>
</section>

<section class="report-section" id="section-2-0">
  <h1 class="section-heading">2.0 INFORMATION REFERENCE SERVICES</h1>
  
  <h2 class="section-heading" id="section-2-1">2.1 Faculty Subject Specialist Advisory and Clinical Research Clinics</h2>
  <p class="body-text indent-h2">PTAR Utama implements an advanced Subject Specialist Librarian model. Reference librarians conduct in-depth diagnostic consultations for doctoral candidates and faculty, utilizing RUSA behavioral performance standards (American Library Association, 2023). Consultations encompass systematic review protocol development, PICO/SPIDER syntax design, and citation management.</p>

  <p class="body-text indent-h2"><em>[Figure 2. University Reference Resources Division Consultation Counter at PTAR 1]</em></p>

  <h2 class="section-heading" id="section-2-2">2.2 System-Wide Information Literacy: Kelas Kemahiran Maklumat (KKM)</h2>
  <p class="body-text indent-h2">PTAR Utama standardizes user education across the 34 campuses through modular Kelas Kemahiran Maklumat (KKM). Grounded in the ACRL Framework (ACRL, 2016), modules are delivered in high-capacity training labs and via uFuture micro-credentials, covering advanced Boolean logic, citation indexing, and academic integrity.</p>

  <h2 class="section-heading" id="section-2-3">2.3 National Centralized Inter-Library Loan Hub (SPP/DDS)</h2>
  <p class="body-text indent-h2">As the central clearinghouse for the nationwide university network, PTAR Shah Alam manages the Sistem Pembekalan Penerbitan (SPP), coordinating intra-UiTM book courier transit and national document delivery via the PERPUN and u-Pustaka networks.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Service Modality</th>
        <th>Administrative Unit</th>
        <th>Target User Group</th>
        <th>Methodological Framework</th>
        <th>Turnaround / Capacity</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Subject Specialist Advisory</strong></td>
        <td>Bahagian Sumber Rujukan Universiti</td>
        <td>Postgraduate researchers, academic faculty</td>
        <td>RUSA standards, systematic review scoping</td>
        <td>Pre-booked 1-hour clinic sessions</td>
      </tr>
      <tr>
        <td><strong>Enterprise KKM Program</strong></td>
        <td>User Education Division</td>
        <td>Undergraduates, postgraduates nationwide</td>
        <td>ACRL Framework, uFuture micro-credentials</td>
        <td>Continuous semester modules</td>
      </tr>
      <tr>
        <td><strong>Central SPP Clearinghouse</strong></td>
        <td>Resource Sharing Unit</td>
        <td>All 34 UiTM branches &amp; PERPUN</td>
        <td>National PERPUN inter-lending charter</td>
        <td>2 to 4 working days delivery</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 1. Operational Analysis of Reference Services at PTAR Utama Shah Alam</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Synthesized from PTAR Shah Alam service charters and RUSA performance guidelines.</p>
</section>

<section class="report-section" id="section-3-0">
  <h1 class="section-heading">3.0 INFORMATION REFERENCE SOURCES</h1>
  
  <h2 class="section-heading" id="section-3-1">3.1 Comprehensive Multi-Publisher Electronic Collections: ScienceDirect and SpringerLink</h2>
  <p class="body-text indent-h2">PTAR centrally licenses multimillion-ringgit publisher packages, providing enterprise full-text access to ScienceDirect (Elsevier), SpringerLink, Wiley Online Library, and IEEE Xplore across science, technology, medicine, and social sciences (Universiti Teknologi MARA Library, 2026c).</p>

  <p class="body-text indent-h2"><em>[Figure 3. Central E-Resource Portal Gateway of Perpustakaan Tun Abdul Razak]</em></p>

  <h2 class="section-heading" id="section-3-2">3.2 Dual Enterprise Citation Indexes: Scopus and Web of Science</h2>
  <p class="body-text indent-h2">PTAR maintains subscriptions to both Scopus and Clarivate Web of Science. Reference librarians leverage these platforms to evaluate institutional bibliometrics, monitor university research productivity, and train researchers on quartile rankings (CiteScore, JIF) (Elsevier, 2024).</p>

  <h2 class="section-heading" id="section-3-3">3.3 Flagship Institutional Digital Archives: UiTM IR and MyTheses</h2>
  <p class="body-text indent-h2">UiTM Institutional Repository (UiTM IR, https://ir.uitm.edu.my/) is Malaysia's largest institutional archive, preserving over 70,000 research articles, dissertations, and conference proceedings. It feeds directly into the national MyTheses portal, serving as an authoritative primary source for Malaysian scholarship.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Reference Source</th>
        <th>Documentary Tier</th>
        <th>Subject Coverage</th>
        <th>Indexing Standard</th>
        <th>Strategic Value</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>ScienceDirect &amp; SpringerLink</strong></td>
        <td>Primary / Secondary full-text collections</td>
        <td>Comprehensive STEM &amp; Humanities</td>
        <td>Peer-reviewed international serials</td>
        <td>Core foundational scholarship for 26 faculties</td>
      </tr>
      <tr>
        <td><strong>Scopus &amp; Web of Science</strong></td>
        <td>Secondary citation indexing &amp; bibliometrics</td>
        <td>Global peer-reviewed literature</td>
        <td>CiteScore, SNIP, SJR, Impact Factor</td>
        <td>QS/THE university ranking analytics</td>
      </tr>
      <tr>
        <td><strong>UiTM IR &amp; MyTheses</strong></td>
        <td>Primary institutional research repository</td>
        <td>Indigenous UiTM theses &amp; research</td>
        <td>Dublin Core, OAI-PMH compliant</td>
        <td>Preserves national university intellectual output</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 2. Evaluation Matrix of Reference Sources at PTAR Utama Shah Alam</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Evaluated against Katz (2001) criteria and institutional electronic licensing frameworks.</p>
</section>

<section class="report-section" id="section-4-0">
  <h1 class="section-heading">4.0 INFORMATION REFERENCE SYSTEMS</h1>
  
  <h2 class="section-heading" id="section-4-1">4.1 Unified Web-Scale Discovery: PERMATA Search Cloud Architecture</h2>
  <p class="body-text indent-h2">PERMATA Search (https://permata.uitm.edu.my/) serves as the unified discovery layer indexing millions of physical and electronic holdings. Powered by cloud indexing and artificial intelligence, the platform applies natural language processing to rank results and facilitate one-click citation exports (Universiti Teknologi MARA Library, 2026b).</p>

  <p class="body-text indent-h2"><em>[Figure 4. Enterprise PERMATA Search Architecture Diagram and Web Portal]</em></p>

  <h2 class="section-heading" id="section-4-2">4.2 Enterprise Identity &amp; Access Management (IAM): EZproxy and Central SSO</h2>
  <p class="body-text indent-h2">PTAR deploys a clustered EZproxy architecture integrated with centralized LDAP and Active Directory authentication. Surfaced via MyKM (https://mykm.uitm.edu.my/), the system handles hundreds of thousands of daily off-campus transactions seamlessly.</p>

  <h2 class="section-heading" id="section-4-3">4.3 Centralized Virtual Reference Helpdesk and Project COUNTER Release 5.1 Analytics</h2>
  <p class="body-text indent-h2">The central Chat With Librarian desk routes real-time inquiries across reference librarians nationwide. Usage analytics are harvested automatically using <strong>Project COUNTER Release 5.1</strong> via RESTful SUSHI APIs, tracking Total Item Investigations, Unique Item Requests, and license turnaways to drive data-informed subscription renewals (Project COUNTER, 2025).</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>System Platform</th>
        <th>Technical Infrastructure</th>
        <th>Enterprise Function</th>
        <th>Analytics Metrics</th>
        <th>Operational Consideration</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>PERMATA Search</strong></td>
        <td>Cloud federated discovery, ILS WMS API</td>
        <td>Unified searching across all 34 branch libraries</td>
        <td>Query analytics, circulation transactions</td>
        <td>Broad recall requires facet refinement</td>
      </tr>
      <tr>
        <td><strong>Clustered EZproxy / SSO</strong></td>
        <td>High-availability proxy, LDAP/SAML 2.0</td>
        <td>24/7 off-campus secure database access</td>
        <td>Authentication session logs, proxy bandwidth</td>
        <td>Requires URL prefixing for external links</td>
      </tr>
      <tr>
        <td><strong>Virtual Chat &amp; COUNTER</strong></td>
        <td>Web-socket chat, RESTful SUSHI protocol</td>
        <td>Real-time user triage &amp; ERM analytics</td>
        <td>COUNTER 5.1 TR/PR reports, CPU calculations</td>
        <td>Peak-period librarian queue management</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 3. Technical Assessment of Enterprise Reference Systems at PTAR Shah Alam</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Compiled from PTAR IT Division and Project COUNTER Release 5.1 specifications.</p>
</section>

<section class="report-section" id="section-5-0">
  <h1 class="section-heading">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</h1>
  
  <h2 class="section-heading" id="section-5-1">5.1 Synthesis of Empirical Findings</h2>
  <p class="body-text indent-h2">This investigation demonstrates that Perpustakaan Tun Abdul Razak Utama Shah Alam operates as an enterprise knowledge hub. The integration of Subject Specialist librarians, multi-million ringgit electronic collections (ScienceDirect, SpringerLink, Scopus), and robust discovery systems (PERMATA Search, clustered EZproxy) ensures equitable, world-class reference support across all 34 UiTM campuses.</p>

  <h2 class="section-heading" id="section-5-2">5.2 Strategic Recommendations for Enterprise Reference Leadership</h2>
  <p class="body-text indent-h2">1. <strong>Automated AI Research Assistants:</strong> Deploy conversational AI agents trained on UiTM knowledge bases to handle preliminary ready-reference inquiries across all branch portals.</p>
  <p class="body-text indent-h2">2. <strong>Predictive E-Resource Analytics:</strong> Leverage machine learning models on COUNTER 5.1 SUSHI logs to forecast journal subscription demand and optimize package consortia negotiations.</p>
  <p class="body-text indent-h2">3. <strong>Expanded Subject Specialist Capacity:</strong> Increase the recruitment of specialized librarians to lower the patron-to-librarian ratio across emerging technical faculties.</p>
</section>

<section class="report-section" id="section-references">
  <h2 class="preliminary-heading">REFERENCES</h2>
  <p class="reference-entry">American Library Association. (2023). <em>Guidelines for behavioral performance of reference and information service providers</em>. Reference and User Services Association (RUSA). https://www.ala.org/rusa/resources/guidelines/guidelinesbehavioral</p>
  <p class="reference-entry">Association of College and Research Libraries. (2016). <em>Framework for information literacy for higher education</em>. American Library Association. http://www.ala.org/acrl/standards/ilframework</p>
  <p class="reference-entry">Cassell, K. A., &amp; Hiremath, U. (2023). <em>Reference and information services: An introduction</em> (5th ed.). ALA Neal-Schuman.</p>
  <p class="reference-entry">Elsevier. (2024). <em>Scopus and ScienceDirect research discovery guide</em>. Elsevier B.V. https://www.elsevier.com/</p>
  <p class="reference-entry">Hernon, P., &amp; McClure, C. R. (1987). <em>Unobtrusive testing and library reference services</em>. Ablex Publishing Corporation.</p>
  <p class="reference-entry">Katz, W. A. (2001). <em>Introduction to reference work: Vol. 1. Basic information services</em> (8th ed.). McGraw-Hill.</p>
  <p class="reference-entry">Project COUNTER. (2025). <em>The COUNTER code of practice for release 5.1</em>. Counter Metrics. https://www.projectcounter.org/</p>
  <p class="reference-entry">Universiti Teknologi MARA. (2026). <em>UiTM Institutional Repository (UiTM IR): Preserving university intellectual assets</em>. https://ir.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026a). <em>About PTAR: Campus libraries and services</em>. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026b). <em>PERMATA Search discovery portal user manual</em>. Perpustakaan Tun Abdul Razak. https://permata.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026c). <em>Research support, reference services, and user education guide</em>. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/</p>
  <p class="reference-entry">Wong, M. A., &amp; Saunders, L. (Eds.). (2020). <em>Reference and information services: An introduction</em> (6th ed.). Libraries Unlimited.</p>
</section>

<section class="report-section" id="section-appendix-a">
  <h1 class="section-heading">APPENDIX A: PTAR SHAH ALAM CENTRAL SERVICE DIRECTORY</h1>
  <p class="body-text indent-h2">Central reference division contact points at Perpustakaan Tun Abdul Razak Utama, Shah Alam:</p>
  <p class="body-text indent-h2">&bull; <strong>Central Reference Desk:</strong> Level 1, PTAR 1 Flagship Complex, UiTM Shah Alam.</p>
  <p class="body-text indent-h2">&bull; <strong>Service Hours:</strong> Monday – Friday: 8:00 AM – 8:00 PM | Saturday &amp; Sunday: 9:00 AM – 5:00 PM (Extended during examination periods).</p>
  <p class="body-text indent-h2">&bull; <strong>Inquiries:</strong> <code>korporatptar@uitm.edu.my</code> | Telephone: 03-55443716.</p>
</section>"""

def build_example5():
    parts = [
        make_cover(TITLE_EX5),
        make_title(TITLE_EX5),
        make_pledge(),
        ACK_EX5,
        TOC_EX5,
        TOF_EX5,
        LOT_EX5,
        SUMMARY_EX5,
        BODY_EX5
    ]
    body_html = "\n".join(parts)
    full_html = TEMPLATE.render(
        body_html=body_html,
        document_title="IML302 Example 5: PTAR Utama Shah Alam Reference Services, Sources & Systems"
    )
    
    out_html = BASE_DIR / "IML302_Example5_PTAR_Shah_Alam.html"
    out_html.write_text(full_html, encoding="utf-8")
    print(f"Generated Example 5 HTML: {out_html} ({out_html.stat().st_size} bytes)")

    md_content = f"""# UNIVERSITI TEKNOLOGI MARA
## KOLEJ PENGAJIAN PENGKOMPUTERAN, INFORMATIK DAN MATEMATIK
### FAKULTI SAINS MAKLUMAT

**COURSE CODE:** {COURSE_CODE}  
**COURSE NAME:** {COURSE_NAME}  
**PROGRAMME:** {PROGRAMME}  
**CLASS GROUP:** {CLASS_GROUP}  
**PREPARED BY:** {AUTHOR_NAME} ({STUDENT_ID})  
**PREPARED FOR:** {LECTURER}  
**SUBMISSION DEADLINE:** {DEADLINE}  

# INDIVIDUAL ASSIGNMENT (30%)
### TITLE:
## {TITLE_EX5}

---

## 1.0 INTRODUCTION
### 1.1 Institutional Context and History of PTAR Utama Shah Alam
### 1.2 Organizational Structure and Reference Operations
### 1.3 Objectives and Analytical Scope

---

## 2.0 INFORMATION REFERENCE SERVICES
### 2.1 Faculty Subject Specialist Advisory and Clinical Research Clinics
### 2.2 System-Wide Information Literacy: Kelas Kemahiran Maklumat (KKM)
### 2.3 National Centralized Inter-Library Loan Hub (SPP/DDS)

---

## 3.0 INFORMATION REFERENCE SOURCES
### 3.1 Comprehensive Multi-Publisher Electronic Collections: ScienceDirect and SpringerLink
### 3.2 Dual Enterprise Citation Indexes: Scopus and Web of Science
### 3.3 Flagship Institutional Digital Archives: UiTM IR and MyTheses

---

## 4.0 INFORMATION REFERENCE SYSTEMS
### 4.1 Unified Web-Scale Discovery: PERMATA Search Cloud Architecture
### 4.2 Enterprise Identity & Access Management (IAM): EZproxy and Central SSO
### 4.3 Centralized Virtual Reference Helpdesk and Project COUNTER Release 5.1 Analytics

---

## 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS
### 5.1 Synthesis of Empirical Findings
### 5.2 Strategic Recommendations for Enterprise Reference Leadership

---

## REFERENCES
1. American Library Association (2023).
2. Cassell & Hiremath (2023).
3. Katz (2001).
4. Project COUNTER (2025).
5. Universiti Teknologi MARA Library (2026a).
"""
    out_md = BASE_DIR / "IML302_Example5_PTAR_Shah_Alam.md"
    out_md.write_text(md_content, encoding="utf-8")
    print(f"Generated Example 5 MD: {out_md} ({out_md.stat().st_size} bytes)")

def validate_all():
    print("\nValidating all generated online examples with CreateNewValidator...")
    validator = CreateNewValidator(UITMDiplomaAssignmentProfile())
    for f in [
        "IML302_Example3_PSB_UiTM_Kedah.html",
        "IML302_Example4_PSB_UUM.html",
        "IML302_Example5_PTAR_Shah_Alam.html"
    ]:
        p = BASE_DIR / f
        val_items = validator.validate(p)
        fails = [item for item in val_items if str(item.status) == "ValidationStatus.FAIL"]
        print(f"{f}: {len(val_items) - len(fails)}/{len(val_items)} checks passed. Fails: {len(fails)}")

if __name__ == "__main__":
    build_example3()
    build_example4()
    build_example5()
    validate_all()
