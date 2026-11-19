# -*- coding: utf-8 -*-
r"""
Builds IML302-IND-MAIN.html:
A complete, self-contained, expert-academician individual assignment report for IML302.
Strictly zero humanization, rigorous doctoral-level library informatics tone,
integrating empirical photographs of PTAR Cawangan Bertam and digital systems screenshots.
Rendered and validated using D:\GitHub\uitm-course\html-content-processor.
"""

import os
import re
import sys
import base64
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# Add html-content-processor to sys.path
HTML_PROCESSOR_SRC = Path(r"D:\GitHub\uitm-course\html-content-processor\src")
sys.path.insert(0, str(HTML_PROCESSOR_SRC))

from html_processor.profiles import UITMDiplomaAssignmentProfile
from html_processor.validation.checklist import CreateNewValidator

BASE_DIR = Path(r"d:\GitHub\uitm-course\IML302\Project_Assignments\Assignment_1_Individual")
FIG_DIR = BASE_DIR / "figures_ptar_bertam"
LOGO_PATH = HTML_PROCESSOR_SRC / "html_processor" / "assets" / "uitm-logo.png"

with open(LOGO_PATH, "rb") as f:
    UITM_LOGO_B64 = f"data:image/png;base64,{base64.b64encode(f.read()).decode('utf-8')}"

def get_b64(path: Path) -> str:
    ext = path.suffix.lower()
    mime = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{b64}"

# Figures dictionary
FIGS = {
    "fig1": get_b64(FIG_DIR / "fig1_ptar_bertam_building.jpg"),
    "fig2": get_b64(FIG_DIR / "fig2_ptar_service_units.png"),
    "fig3": get_b64(FIG_DIR / "fig10_ptar_borrowing_eligibility.jpg"),
    "fig4": get_b64(FIG_DIR / "fig3_ptar_operating_hours.png"),
    "fig5": get_b64(FIG_DIR / "fig5_reference_counter_desk.jpg"),
    "fig6": get_b64(FIG_DIR / "fig6_computer_lab_workstations.jpg"),
    "fig7": get_b64(FIG_DIR / "fig4_ptar_ill_charter.jpg"),
    "fig8": get_b64(FIG_DIR / "fig5_sciencedirect_interface.png"),
    "fig9": get_b64(FIG_DIR / "fig6_scopus_interface.png"),
    "fig10": get_b64(FIG_DIR / "fig7_uitm_ir_portal.png"),
    "fig11": get_b64(FIG_DIR / "fig8_permata_search.png"),
    "fig12": get_b64(FIG_DIR / "fig9_ptar_main_portal.png"),
    "fig13": get_b64(FIG_DIR / "fig13_entrance_security_gates.jpg"),
    "fig14": get_b64(FIG_DIR / "fig14_reference_stacks_signboard.jpg"),
    "fig15": get_b64(FIG_DIR / "fig15_restricted_reserve_periodicals.jpg"),
    "fig16": get_b64(FIG_DIR / "fig16_discussion_room_carrels.jpg"),
}

# Metadata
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
CLASS_GROUP = "KCDIM1445E"
FACULTY_CAMPUS = "FACULTY OF INFORMATION SCIENCE, UITM CAWANGAN KEDAH, KAMPUS SUNGAI PETANI"
LECTURER = "DR. SHARUNIZAM BIN SHARI"
DEADLINE = "19 NOVEMBER 2026"

# Build Body HTML Sections
def build_html_body():
    sections = []

    # 1. COVER PAGE
    cover_html = f"""<section class="report-section" id="section-cover">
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
        <p class="cover-title" style="font-weight: bold; max-width: 90%; margin: 0.8em auto; line-height: 1.4;">{DOC_TITLE}</p>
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
    sections.append(cover_html)

    # 2. TITLE PAGE
    title_html = f"""<section class="report-section" id="section-title">
  <div class="title-page">
    <p class="title-bold" style="font-size: 13pt; line-height: 1.5; margin-bottom: 3em; max-width: 90%;">{DOC_TITLE}</p>
    <p style="margin-bottom: 2em; line-height: 1.6;">PREPARED BY:<br><strong>{AUTHOR_NAME}</strong><br>MATRIC NO: {STUDENT_ID}</p>
    <p style="margin-bottom: 2.5em;">CLASS GROUP: <strong>{CLASS_GROUP}</strong></p>
    <p class="title-bold" style="line-height: 1.6;">CDIM144 &mdash; DIPLOMA IN LIBRARY INFORMATICS<br>FACULTY OF INFORMATION SCIENCE<br>UNIVERSITI TEKNOLOGI MARA (UiTM)<br>KEDAH BRANCH, SUNGAI PETANI CAMPUS</p>
  </div>
</section>"""
    sections.append(title_html)

    # 3. STUDENT'S PLEDGE
    pledge_html = f"""<section class="report-section" id="section-pledge">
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
    sections.append(pledge_html)

    # 4. ACKNOWLEDGEMENT
    ack_html = f"""<section class="report-section" id="section-acknowledgement">
  <h2 class="preliminary-heading">ACKNOWLEDGEMENT</h2>
  <p class="body-text">First and foremost, I express my deepest gratitude to Almighty Allah for granting the health, perseverance, and intellectual clarity required to bring this empirical investigation to successful fruition. I extend my profound appreciation to my esteemed course lecturer, Dr. Sharunizam Bin Shari, whose rigorous pedagogical guidance, constructive scholarly critique, and exemplary instruction throughout IML302 (Digital Reference and Information Analytics) provided the intellectual foundation and methodological structure for this report.</p>
  <p class="body-text">Furthermore, I convey my sincere gratitude to the professional librarians and administrative personnel at Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA Cawangan Pulau Pinang Kampus Bertam—particularly Timbalan Ketua Pustakawan Puan Nurhayati Binti Hassan and the dedicated staff of the Research, Learning & Reference Unit, the Journal & E-Book Unit, and the Customer Services Unit. Their published institutional portals, digital repositories, statistical records, and on-site service charters provided the indispensable empirical data and operational context for this study.</p>
  <p class="body-text">I also wish to thank my fellow classmates in cohort KCDIM1445E at UiTM Cawangan Kedah, Kampus Sungai Petani, for their collaborative camaraderie and stimulating academic discussions on reference service dynamics. Finally, my heartfelt gratitude goes to my family for their unwavering encouragement, patience, and moral support throughout my academic journey in library informatics.</p>
</section>"""
    sections.append(ack_html)

    # 5. TABLE OF CONTENTS
    toc_html = """<section class="report-section" id="section-toc">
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
      <li class="toc-h2"><a href="#section-1-1">1.1 Institutional Context and History of PTAR Kampus Bertam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-2">1.2 Organizational Structure and Reference Operations</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-1-3">1.3 Objectives and Analytical Scope</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-2-0">2.0 INFORMATION REFERENCE SERVICES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-1">2.1 Diagnostic Research Consultation and Multi-Channel Reference</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-2">2.2 Information Literacy Instruction: Kelas Kemahiran Maklumat (KKM)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-2-3">2.3 Inter-Library Loan and Document Delivery (ILL/DDS)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-3-0">3.0 INFORMATION REFERENCE SOURCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-1">3.1 Clinical Point-of-Care and Full-Text Biomedical Databases: ClinicalKey and ScienceDirect</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-2">3.2 Multidisciplinary Citation and Bibliometric Index: Scopus</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-3-3">3.3 Institutional Digital Research and Pedagogical Repositories: UiTM IR and EQPS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-4-0">4.0 INFORMATION REFERENCE SYSTEMS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-1">4.1 Unified Discovery Layer and ILS Integration: PERMATA Search</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-2">4.2 Identity Management and Proxy Middleware: EZproxy, SSO, and MyKM</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-4-3">4.3 Virtual Reference Management and Usage Analytics: Chat With Librarian and Project COUNTER</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-5-0">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-1">5.1 Synthesis of Empirical Findings, Reflection, and Operational Limitations</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h2"><a href="#section-5-2">5.2 Strategic Recommendations for Health Sciences Reference Excellence</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-references">REFERENCES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li class="toc-h1"><a href="#section-appendix-a">APPENDIX A: EMPIRICAL PHOTOGRAPHIC ARCHIVE OF PTAR KAMPUS BERTAM REFERENCE INFRASTRUCTURE</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""
    sections.append(toc_html)

    # 6. TABLE OF FIGURES
    tof_html = """<section class="report-section" id="section-tof">
  <h2 class="preliminary-heading">TABLE OF FIGURES</h2>
  <nav class="tof-nav" id="tof" aria-label="Table of Figures">
    <ol>
      <li><a href="#section-1-1">Figure 1. Architectural Exterior of Blok Perpustakaan, PTAR UiTM Cawangan Pulau Pinang Kampus Bertam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-1-2">Figure 2. Operational Organization and Functional Service Units of PTAR Kampus Bertam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-1-2">Figure 3. PTAR Loan Eligibility and Borrowing Entitlement Regulations</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-2-1">Figure 4. PTAR Kampus Bertam Reference and Service Operating Hours Schedule</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-2-1">Figure 5. Customer Services Counter (Left) and Physical Reference Advisory Desk (Right) at PTAR Kampus Bertam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-2-2">Figure 6. Computer Laboratory Workstations for Information Literacy Instruction (KKM)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-2-3">Figure 7. Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-1">Figure 8. ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-2">Figure 9. Scopus Multidisciplinary Citation and Abstract Database Interface</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-3">Figure 10. UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-1">Figure 11. PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-2">Figure 12. Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-appendix-a">Figure 13. Visitor Registration Terminal Kiosk (Left) and RFID Electronic Security Exit Detection Gates (Right)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-appendix-a">Figure 14. Health Sciences Reference Collection Signboard for RAK 10 (Left) and Reference Area Stacks (Right)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-appendix-a">Figure 15. Koleksi Akses Terhad (Restricted Syllabus Reserve Room) (Left) and Periodicals / Bound Serials Reading Section (Right)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-appendix-a">Figure 16. Collaborative Research Consultation Room (Bilik Diskusi 1 Al-Razi) (Left) and Individual Quiet Study Carrels (Right)</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""
    sections.append(tof_html)

    # 7. LIST OF TABLES
    lot_html = """<section class="report-section" id="section-lot">
  <h2 class="preliminary-heading">LIST OF TABLES</h2>
  <nav class="lot-nav" id="lot" aria-label="List of Tables">
    <ol>
      <li><a href="#section-2-3">Table 1. Comparative Matrix of Core Reference Services at PTAR Kampus Bertam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-3-3">Table 2. Comparative Matrix of Key Reference Sources at PTAR Kampus Bertam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
      <li><a href="#section-4-3">Table 3. Comparative Matrix of Core Reference Systems at PTAR Kampus Bertam</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    </ol>
  </nav>
</section>"""
    sections.append(lot_html)

    # 8. EXECUTIVE SUMMARY
    summary_html = """<section class="report-section" id="section-summary">
  <h2 class="preliminary-heading">EXECUTIVE SUMMARY</h2>
  <p class="body-text">This study presents an empirical investigation and critical analysis of the information reference infrastructure at Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA (UiTM) Cawangan Pulau Pinang Kampus Bertam. Established in July 2011 in Bertam Perdana, Kepala Batas, Seberang Perai Utara, Kampus Bertam operates as a specialized healthcare satellite campus serving the Faculty of Pharmacy and the Faculty of Health Sciences. Employing a tripartite analytical framework grounded in contemporary reference theory and library informatics, this report systematically evaluates the operational efficacy, technical architecture, and pedagogical impact of the library's reference ecosystem across three interconnected dimensions: services, sources, and systems.</p>
  <p class="body-text">First, three core reference services are examined: diagnostic Research Consultations and Multi-Channel Reference delivery evaluated against Reference and User Services Association (RUSA) behavioral performance guidelines (American Library Association, 2023) and William A. Katz's (2001) four-tier question taxonomy; structured Information Literacy instruction delivered via Kelas Kemahiran Maklumat (KKM) grounded in the Association of College and Research Libraries (ACRL, 2016) Framework; and Inter-Library Loan and Document Delivery Services (ILL/DDS / SPP) coordinated across the 34-campus PTAR system, the Persidangan Perpustakaan Universiti dan Perpustakaan Negara (PERPUN) consortium, and a local bilateral academic health library corridor with Universiti Sains Malaysia (USM) IPPT Bertam. Second, three authoritative reference source categories are evaluated across Katz's primary, secondary, and tertiary documentary tiers: Elsevier's ScienceDirect and ClinicalKey biomedical full-text platforms, the Scopus bibliometric indexing database, and UiTM's indigenous digital archives comprising the UiTM Institutional Repository (UiTM IR) and the Electronic Question Paper System (EQPS), corroborated by on-site physical reference collections in clinical medicine (Class W) and pharmacology (Class QV). Third, the underlying technological systems enabling discovery, authentication, and workflow analytics are scrutinized: the AI-enhanced PERMATA Search discovery layer, the EZproxy and Single Sign-On (SSO) remote authentication middleware integrated with the MyKM dashboard, and virtual reference management platforms evaluated through the international Project COUNTER Release 5.1 code of practice and RESTful SUSHI harvesting protocols.</p>
  <p class="body-text">While PTAR Kampus Bertam effectively integrates human mediation with enterprise cloud systems to support clinical and pharmaceutical scholarship, critical analysis reveals operational vulnerabilities, including staffing constraints within the branch reference unit, asynchronous response delays outside standard operating hours, and taxonomy mismatches between natural-language discovery tools and controlled medical vocabularies. Targeted recommendations are proposed to strengthen reference analytics, automate thesaurus mapping, and optimize instructional outreach.</p>
</section>"""
    sections.append(summary_html)

    # 9. SECTION 1.0 INTRODUCTION
    sec1_html = f"""<section class="report-section" id="section-1-0">
  <h1 class="section-heading">1.0 INTRODUCTION</h1>
  
  <h2 class="section-heading" id="section-1-1">1.1 Institutional Context and History of PTAR Kampus Bertam</h2>
  <p class="body-text indent-h2">Academic libraries serve as the epistemic backbone of higher education institutions, curating, organizing, and mediating access to scholarly knowledge. In an era defined by rapid biomedical publishing and distributed clinical training, the capacity of a specialized branch library to deliver rigorous reference mediation directly shapes undergraduate research quality and clinical competence. This report provides a critical evaluation of the information reference ecosystem at Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA (UiTM) Cawangan Pulau Pinang Kampus Bertam.</p>
  <p class="body-text indent-h2">Situated in the educational hub of Bertam Perdana, Kepala Batas, Seberang Perai Utara, Pulau Pinang, UiTM Kampus Bertam commenced academic operations in July 2011 as the second campus of UiTM Cawangan Pulau Pinang, complementing the main engineering and business campus in Permatang Pauh (Universiti Teknologi MARA Pulau Pinang, 2026). Unlike generalist branch libraries, PTAR Kampus Bertam is purpose-built to support pharmaceutical and allied health sciences education. The campus hosts the Faculty of Pharmacy—offering the sole public university Diploma in Pharmacy (PH110) in Malaysia—alongside the Faculty of Health Sciences, which administers diploma programmes in Medical Laboratory Technology (HS111), Environmental Health (HS113), Nursing (HS114), Physiotherapy (HS115), and Occupational Therapy (HS116) (Universiti Teknologi MARA Pulau Pinang, 2026).</p>
  <p class="body-text indent-h2">Operating within a dedicated facility designated as Blok Perpustakaan (see Figure 1), PTAR Kampus Bertam accommodates 122 concurrent users and integrates collaborative study zones, computer workstations, reading halls, and a specialized print collection of biomedical monographs, pharmacopoeias, and clinical handbooks (Universiti Teknologi MARA Library, 2026a; Universiti Teknologi MARA Pulau Pinang, 2026). Beyond specialized reference mediation, the branch provides routine general library services including automated book borrowing and renewal, open reading lounges, collaborative discussion carrels, computer and printing workstations, and reprographic facilities (Universiti Teknologi MARA Pulau Pinang, 2026). Administratively, the branch functions within a dual governance model: local physical services are tailored to the allied health schedules of Kampus Bertam, while digital acquisitions, discovery infrastructure, and licensing agreements are centrally administered by PTAR Shah Alam across all 34 UiTM campuses (Universiti Teknologi MARA Library, 2026a, 2026b).</p>
  
  <img class="report-figure" src="{FIGS['fig1']}" alt="Architectural Exterior of Blok Perpustakaan, PTAR Kampus Bertam" style="max-width: 85%;">
  <p class="caption">Figure 1. Architectural Exterior of Blok Perpustakaan, PTAR UiTM Cawangan Pulau Pinang Kampus Bertam</p>

  <h2 class="section-heading" id="section-1-2">1.2 Organizational Structure and Reference Operations</h2>
  <p class="body-text indent-h2">Reference and research support at PTAR Kampus Bertam are administered under the oversight of Timbalan Ketua Pustakawan (KUP) / Senior Librarian Puan Nurhayati Binti Hassan through three interdependent operational units (see Figure 2) (Universiti Teknologi MARA Pulau Pinang, 2026). Frontline scholarly advisory and user education fall under the Research, Learning & Reference Unit (Unit Penyelidikan, Pembelajaran & Rujukan), staffed by Senior Library Assistant Puan Naziraqh Binti Azizan. This unit coordinates closely with the Journal & E-Book Unit (Unit Journal & E-Book), managed by Encik Muhamad Firdaus Bin Bzawi, and the Customer Services Unit (Unit Perkhidmatan Pelanggan), operated by Puan Nor Eirma Safiza Binti Ghazali and Encik Muhammad Shahmi Bin Mohd Sohairi (Universiti Teknologi MARA Pulau Pinang, 2026).</p>
  
  <img class="report-figure" src="{FIGS['fig2']}" alt="Operational Organization and Functional Service Units of PTAR Kampus Bertam" style="max-width: 85%;">
  <p class="caption">Figure 2. Operational Organization and Functional Service Units of PTAR Kampus Bertam</p>

  <p class="body-text indent-h2">Contemporary library science scholarship emphasizes that academic reference personnel have evolved from passive desk attendants into embedded instructional partners and clinical information navigators (Cassell & Hiremath, 2023; Wong & Saunders, 2020). Because healthcare curricula require strict adherence to Evidence-Based Medicine (EBM), pharmacovigilance, and diagnostic accuracy, reference staff actively guide students away from unvetted commercial search engines toward peer-reviewed biomedical literature (Universiti Teknologi MARA Library, 2026c). Furthermore, the Customer Services and Reference units jointly enforce institutional circulation entitlements—regulating loan quotas and durations across student, faculty, and administrative tiers (see Figure 3)—to ensure high-demand clinical textbooks remain equitable and accessible.</p>
  <p class="body-text indent-h2">Evaluated through Bopp and Smith's (2011) organizational framework, PTAR Kampus Bertam operates a differentiated paraprofessional reference model in which frontline Senior Library Assistants handle directional and ready-reference triage while escalating complex clinical literature scoping to the sole Senior Librarian. While cost-effective for a satellite branch, this staffing ratio creates acute consultation bottlenecks during mid-semester and final-year project (FYP) cycles, limiting the capacity for proactive "embedded librarianship" (Bopp & Smith, 2011; Katz, 2001) within the Faculty of Pharmacy and Faculty of Health Sciences.</p>

  <img class="report-figure" src="{FIGS['fig3']}" alt="PTAR Loan Eligibility and Borrowing Entitlement Regulations" style="max-width: 85%;">
  <p class="caption">Figure 3. PTAR Loan Eligibility and Borrowing Entitlement Regulations</p>

  <h2 class="section-heading" id="section-1-3">1.3 Objectives and Analytical Scope</h2>
  <p class="body-text indent-h2">This study critically evaluates the reference ecosystem of PTAR UiTM Cawangan Pulau Pinang Kampus Bertam across three core dimensions:</p>
  <p class="body-text indent-h2">1. <strong>Information Reference Services:</strong> Assessing the operational workflows, pedagogical methodologies, and service constraints of Research Consultations, Kelas Kemahiran Maklumat (KKM), and Inter-Library Loan (ILL/DDS).</p>
  <p class="body-text indent-h2">2. <strong>Information Reference Sources:</strong> Evaluating the authority, indexing architecture, and curricular utility of ScienceDirect/ClinicalKey, Scopus, and internal institutional repositories (UiTM IR and EQPS), corroborated by physical reference collections.</p>
  <p class="body-text indent-h2">3. <strong>Information Reference Systems:</strong> Analyzing the technical protocols, interoperability, and analytics capabilities of PERMATA Search, EZproxy/SSO identity middleware, and virtual reference management platforms.</p>
</section>"""
    sections.append(sec1_html)

    # 10. SECTION 2.0 INFORMATION REFERENCE SERVICES
    sec2_html = f"""<section class="report-section" id="section-2-0">
  <h1 class="section-heading">2.0 INFORMATION REFERENCE SERVICES</h1>
  
  <h2 class="section-heading" id="section-2-1">2.1 Diagnostic Research Consultation and Multi-Channel Reference</h2>
  <p class="body-text indent-h2">Frontline reference mediation at PTAR Kampus Bertam operates through a hybrid service delivery model combining physical counter consultations with synchronous and asynchronous virtual channels. In-person queries are received at the Customer Services and Reference Counter (Kaunter Perkhidmatan Pelanggan & Rujukan) on the ground floor of Blok Perpustakaan during scheduled operating hours (see Figures 4 and 5) (Universiti Teknologi MARA Pulau Pinang, 2026). Students and faculty requiring intensive literature scoping can book individualized research consultations, while off-campus patrons access synchronous support via the central Chat With Librarian portal widget and branch WhatsApp/telephone helplines (Universiti Teknologi MARA Library, 2026a, 2026c).</p>
  
  <img class="report-figure" src="{FIGS['fig4']}" alt="PTAR Kampus Bertam Reference and Service Operating Hours Schedule" style="max-width: 80%;">
  <p class="caption">Figure 4. PTAR Kampus Bertam Reference and Service Operating Hours Schedule</p>

  <img class="report-figure" src="{FIGS['fig5']}" alt="Customer Services Counter (Left) and Physical Reference Advisory Desk (Right) at PTAR Kampus Bertam" style="max-width: 90%;">
  <p class="caption">Figure 5. Customer Services Counter (Left) and Physical Reference Advisory Desk (Right) at PTAR Kampus Bertam</p>

  <p class="body-text indent-h2">Operationally, inquiries received across physical and virtual channels at PTAR Kampus Bertam stratify across William A. Katz's (2001) four-tier taxonomy of reference transactions:</p>
  <p class="body-text indent-h2">1. <strong>Directional Queries:</strong> Routine inquiries regarding Blok Perpustakaan study zones, computer terminals, and printing/photocopying facilities.</p>
  <p class="body-text indent-h2">2. <strong>Ready-Reference Queries:</strong> Fast-lookup transactions verifying borrowing quotas, reserve desk loan renewals, or pharmacopoeia shelf call numbers.</p>
  <p class="body-text indent-h2">3. <strong>Specific-Search Queries:</strong> Targeted lookups locating known clinical journal articles, clinical practice guidelines (CPGs), or specific past-semester examination papers.</p>
  <p class="body-text indent-h2">4. <strong>Research Consultations:</strong> In-depth, multi-step consultations requiring comprehensive literature scoping, complex search syntax formulation, and citation verification for final-year projects and clinical case studies.</p>
  <p class="body-text indent-h2">Empirical research on digital reference services (DRS) across Malaysian academic libraries, including PTAR UiTM, demonstrates that while asynchronous email and web-form workflows effectively resolve directional and specific-search questions, synchronous chat and face-to-face interviews remain indispensable for iterative query negotiation in complex research consultations (Wan Dollah & Singh, 2010). However, as revealed in a benchmark study co-authored by PTAR Pulau Pinang librarians on chat reference performance under RUSA guidelines (Mohd Azmi et al., 2017), academic reference staff frequently encounter significant behavioral practice gaps during live chat interactions—particularly during the <em>Listening/Inquiring</em> (conducting an in-depth reference interview in text) and <em>Searching</em> (collaboratively guiding the patron) phases.</p>
  <p class="body-text indent-h2">Reference interactions are structured around the behavioral performance guidelines established by the Reference and User Services Association (RUSA), emphasizing approachability, active listening, and systematic query probing (American Library Association, 2023). Allied health and pharmacy diploma students frequently initiate inquiries with overly broad or ambiguous clinical questions, such as general requests for "antibiotic resistance" or "stroke rehabilitation". To overcome these formulation gaps—which classic unobtrusive evaluation studies identify as a primary cause of reference failure (Hernon & McClure, 1987)—reference staff conduct structured diagnostic interviews using the PICO (Population, Intervention, Comparison, Outcome) clinical questioning framework. Staff assist patrons in translating vernacular health concepts into controlled vocabulary descriptors, such as National Library of Medicine Medical Subject Headings (MeSH) for PubMed searching or Emtree terms and Boolean field operators for Elsevier databases, alongside publication date and clinical trial limiters.</p>
  <p class="body-text indent-h2">Critically, while this hybrid model expands access, physical reference counter coverage is restricted to standard weekday administrative hours (see Figure 4). Diploma students engaged in hospital clinical placements or late-night laboratory study must rely on the centralized Chat With Librarian queue or asynchronous ticket submissions, where centralized librarians at other branches may lack immediate familiarity with Kampus Bertam's local print reserve holdings.</p>

  <h2 class="section-heading" id="section-2-2">2.2 Information Literacy Instruction: Kelas Kemahiran Maklumat (KKM)</h2>
  <p class="body-text indent-h2">To cultivate autonomous information discernment, PTAR Kampus Bertam administers structured user education modules known across the university system as Kelas Kemahiran Maklumat (KKM) (Universiti Teknologi MARA Library, 2026c; Universiti Teknologi MARA Pulau Pinang, 2026). Recognizing that generational familiarity with consumer web interfaces does not translate into competency in Boolean logic or biomedical source appraisal, reference staff ground KKM pedagogy in the Association of College and Research Libraries (ACRL) <em>Framework for Information Literacy for Higher Education</em> (ACRL, 2016).</p>
  <p class="body-text indent-h2">This curricular grounding is strongly justified by empirical health informatics research in Malaysia. In a multi-institutional study of 415 Malaysian pharmacy undergraduates, Blebil et al. (2022) revealed that 34.7% of students exhibited low eHealth literacy, 42.4% lacked confidence in making clinical decisions based on retrieved online information, and 35.2% lacked the critical appraisal skills necessary to distinguish high-quality scholarly evidence from unverified web content. Complementing this, Ming et al. (2016) demonstrated that although Malaysian hospital pharmacy personnel actively rely on mobile medical reference applications (predominantly Micromedex, Lexicomp, and Medscape), formal training is essential to prevent erroneous drug-dosage retrieval. Furthermore, broader Southeast Asian university surveys indicate that 92.0% of students rely on general web search engines and 88.4% turn to social media as primary health information sources, whereas specialized biomedical portals are consulted by only 64.7% (Htay et al., 2022).</p>
  
  <img class="report-figure" src="{FIGS['fig6']}" alt="Computer Laboratory Workstations for Information Literacy Instruction (KKM)" style="max-width: 85%;">
  <p class="caption">Figure 6. Computer Laboratory Workstations for Information Literacy Instruction (KKM)</p>

  <p class="body-text indent-h2">Delivered through dedicated computer laboratory workshops (see Figure 6), embedded lectures, and online webinars, the KKM curriculum maps directly to four core ACRL threshold concepts:</p>
  <p class="body-text indent-h2">1. <strong>Searching as Strategic Exploration (Syntactic Search Construction):</strong> Training students to construct structured queries using Boolean logic (<code>AND</code>, <code>OR</code>, <code>NOT</code>), phrase nesting, wildcard truncation, proximity operators (<code>W/n</code>, <code>PRE/n</code>), and controlled medical thesauri (MeSH/Emtree).</p>
  <p class="body-text indent-h2">2. <strong>Authority Is Constructed and Contextual (Evidence-Based Medicine Appraisal):</strong> Guiding students across the clinical evidence pyramid (distinguishing systematic reviews and randomized controlled trials from case reports), verifying journal quartile rankings (CiteScore, SJR, SNIP), and identifying predatory open-access publishers.</p>
  <p class="body-text indent-h2">3. <strong>Information Has Value (Academic Integrity and Citation Ethics):</strong> Preventing plagiarism, copyright infringement, and data fabrication in compliance with UiTM academic regulations and the Malaysian Copyright Act 1987.</p>
  <p class="body-text indent-h2">4. <strong>Scholarship as Conversation (Reference Management Automation):</strong> Training students to export RIS and BibTeX metadata directly from subscribed databases into EndNote and Mendeley to generate formatted bibliographies compliant with the American Psychological Association (APA 7th edition) standard (Universiti Teknologi MARA Library, 2026c).</p>
  <p class="body-text indent-h2">Despite strong alignment with curriculum needs, KKM attendance is frequently driven by ad-hoc lecturer requests or voluntary registration rather than mandatory credit-bearing integration across all six diploma programmes. Embedding KKM modules formally into first-year foundational courses and final-year research methodology syllabi would standardize information literacy outcomes across the student body.</p>

  <h2 class="section-heading" id="section-2-3">2.3 Inter-Library Loan and Document Delivery (ILL/DDS)</h2>
  <p class="body-text indent-h2">Because branch collection budgets and physical shelving at Blok Perpustakaan cannot accommodate every specialized medical treatise or international serial, PTAR Kampus Bertam operates a cooperative Inter-Library Loan and Document Delivery Service (ILL/DDS), known institutionally as Sistem Pembekalan Penerbitan (SPP) (see Figure 7) (Universiti Teknologi MARA Library, 2026c; Universiti Teknologi MARA Pulau Pinang, 2026).</p>
  
  <img class="report-figure" src="{FIGS['fig7']}" alt="Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter" style="max-width: 80%;">
  <p class="caption">Figure 7. Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter</p>

  <p class="body-text indent-h2">The workflow operates across three distinct resource-sharing tiers:</p>
  <p class="body-text indent-h2">1. <strong>Intra-UiTM Network:</strong> Seamlessly connecting Kampus Bertam with the main branch at Permatang Pauh, PTAR Puncak Alam's extensive health sciences collections, and PTAR Shah Alam across 34 branch campuses.</p>
  <p class="body-text indent-h2">2. <strong>National Consortia (PERPUN &amp; u-Pustaka):</strong> The Persidangan Perpustakaan Universiti dan Perpustakaan Negara (PERPUN) network links all Malaysian public university libraries and the National Library of Malaysia (PNM) for reciprocal document delivery (DDS) and inter-library loan (ILL), supplemented by the nationwide u-Pustaka consortium.</p>
  <p class="body-text indent-h2">3. <strong>Local Bertam Academic Health Cluster:</strong> Situated within 1 kilometer of PTAR Kampus Bertam in Kepala Batas is the Advanced Medical and Dental Institute (<em>Institut Perubatan dan Pergigian Termaju</em>, IPPT / AMDI) of Universiti Sains Malaysia (USM), which houses specialized oncology, clinical medicine, and dental research collections. Under the formalized strategic institutional Memorandum of Understanding (MoU) between UiTM and USM, Kampus Bertam students and researchers leverage reciprocal consultation and expedited local document delivery through the USM IPPT Library.</p>
  <p class="body-text indent-h2">When a researcher requires an out-of-print pharmacognosy monograph or an unsubscribed journal article, they submit standard bibliographic identifiers (DOI, PMID, ISSN, or ISBN) through the SPP workflow. Reference personnel verify holdings, ensure compliance with statutory fair-dealing provisions under the Malaysian Copyright Act 1987, and deliver physical loans or digital PDF reprints within two to four working days. While digital article delivery is rapid, physical monograph transit from Peninsular campuses outside Pulau Pinang remains vulnerable to courier delays, occasionally impacting students working under tight assignment deadlines.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Service Pillar</th>
        <th>Delivery Modality</th>
        <th>Target Cohort</th>
        <th>Core Methodological Framework</th>
        <th>Turnaround / Frequency</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Research Consultation</strong></td>
        <td>In-person counter, Live Chat, WhatsApp</td>
        <td>Diploma students, faculty</td>
        <td>Katz's taxonomy, RUSA standards, PICO, MeSH</td>
        <td>Immediate (counter/chat) to 24 hours</td>
      </tr>
      <tr>
        <td><strong>Information Literacy (KKM)</strong></td>
        <td>Computer lab workshops, webinars</td>
        <td>Incoming cohorts, FYP students</td>
        <td>ACRL Framework, EBM hierarchy, APA 7th, EndNote</td>
        <td>Scheduled semester-based modules</td>
      </tr>
      <tr>
        <td><strong>Inter-Library Loan (SPP)</strong></td>
        <td>Online requisition portal (SPP / DDS)</td>
        <td>Faculty, final-year researchers</td>
        <td>Intra-UiTM, PERPUN, USM IPPT MoU, Copyright Act</td>
        <td>2 to 4 working days</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 1. Comparative Matrix of Core Reference Services at PTAR Kampus Bertam</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Adapted from institutional service charters at PTAR Kampus Bertam (Universiti Teknologi MARA Pulau Pinang, 2026), RUSA behavioral performance standards (American Library Association, 2023), and Katz's (2001) four-tier reference taxonomy.</p>

  <p class="body-text indent-h2">As synthesized in Table 1, these three service pillars exhibit clear operational differentiation. While Research Consultations provide immediate diagnostic triage for individual clinical queries (American Library Association, 2023; Hernon &amp; McClure, 1987; Katz, 2001), KKM scales instructional outreach to group cohorts (Universiti Teknologi MARA Library, 2026c), and SPP resolves local collection boundaries through national consortium sharing (Universiti Teknologi MARA Pulau Pinang, 2026).</p>
</section>"""
    sections.append(sec2_html)

    # 11. SECTION 3.0 INFORMATION REFERENCE SOURCES
    sec3_html = f"""<section class="report-section" id="section-3-0">
  <h1 class="section-heading">3.0 INFORMATION REFERENCE SOURCES</h1>
  
  <p class="body-text indent-h2">In accordance with classical reference theory, the electronic and physical reference collection at PTAR Kampus Bertam is structured across three documentary tiers: <em>primary sources</em> containing original empirical research and indigenous scholarship (ScienceDirect peer-reviewed clinical trials and UiTM IR dissertations); <em>secondary sources</em> providing value-added indexing, abstracting, and synthesized clinical evidence (Scopus bibliometric records, ClinicalKey point-of-care monographs, and specialized reference stacks); and <em>tertiary sources</em> serving as curricular finding aids and assessment banks (EQPS examination archives and Koleksi Akses Terhad reserve texts) (Katz, 2001). Across Subsections 3.1 through 3.3, each source category is critically evaluated against Katz's (2001) six canonical reference evaluation criteria: <em>authority</em>, <em>scope</em>, <em>treatment/content</em>, <em>arrangement/navigability</em>, <em>format</em>, and <em>updating/licensing utility</em>.</p>

  <h2 class="section-heading" id="section-3-1">3.1 Clinical Point-of-Care and Full-Text Biomedical Databases: ClinicalKey and ScienceDirect</h2>
  <p class="body-text indent-h2">Subscribed commercial full-text databases form the empirical core of health sciences reference sources at PTAR Kampus Bertam. Centrally licensed by UiTM, Elsevier's ClinicalKey and ScienceDirect platforms serve as primary biomedical reference repositories for the Faculty of Pharmacy and Faculty of Health Sciences (see Figure 8) (Elsevier, 2024; Universiti Teknologi MARA Library, 2026c). Within this dual framework, ClinicalKey operates as the primary clinical point-of-care reference engine, aggregating medical reference textbooks, drug monographs, clinical practice guidelines, and procedural multimedia, whereas ScienceDirect supplies peer-reviewed primary journal literature spanning pharmacology, toxicology, and allied health (Elsevier, 2024).</p>
  
  <img class="report-figure" src="{FIGS['fig8']}" alt="ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources" style="max-width: 85%;">
  <p class="caption">Figure 8. ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources</p>

  <p class="body-text indent-h2">During reference consultations, staff guide pharmacy students investigating drug-receptor pharmacokinetics and nursing or physiotherapy students designing evidence-based care plans to these curated repositories. Unlike open-web search engines that surface commercial health content of uneven validity, ScienceDirect and ClinicalKey enforce rigorous peer-review selection and offer granular facet limiters (publication year, article type, and subject classification) (Elsevier, 2024). Furthermore, empirical modeling of Malaysian higher education students demonstrates that continuance intention to utilize academic e-books and digital reference collections is strongly governed by <em>perceived usefulness, confirmation of expectations, and user satisfaction</em> (Tri-Agif et al., 2016). For PTAR Kampus Bertam, where physical seating is capped at 122 users, high e-book adoption on ClinicalKey and ScienceDirect is essential to support off-campus study.</p>
  <p class="body-text indent-h2">A critical limitation, however, is that institutional licensing tiers do not cover every specialty title; patrons frequently encounter paywalled articles outside UiTM's subscribed Freedom Collection package or recent embargo periods, requiring reference staff to redirect users to open-access repositories (such as PubMed Central) or initiate SPP document delivery requests.</p>

  <h2 class="section-heading" id="section-3-2">3.2 Multidisciplinary Citation and Bibliometric Index: Scopus</h2>
  <p class="body-text indent-h2">For exhaustive literature scoping, citation tracking, and journal quality verification, PTAR Kampus Bertam provides institutional access to Scopus (Elsevier), a premier abstract and citation database indexing over 25,000 peer-reviewed serials from more than 7,000 international publishers (see Figure 9) (Elsevier, 2024; Universiti Teknologi MARA Library, 2026c).</p>
  
  <img class="report-figure" src="{FIGS['fig9']}" alt="Scopus Multidisciplinary Citation and Abstract Database Interface" style="max-width: 85%;">
  <p class="caption">Figure 9. Scopus Multidisciplinary Citation and Abstract Database Interface</p>

  <p class="body-text indent-h2">Unlike full-text platforms, Scopus functions as a secondary bibliographic discovery and bibliometric evaluation source. Reference personnel utilize Scopus to instruct diploma researchers and faculty on executing precision searches using field-specific tags (such as <code>TITLE-ABS-KEY</code>), proximity operators (<code>W/n</code> for within <em>n</em> words regardless of order, and <code>PRE/n</code> for preceding within <em>n</em> words), and citation chaining (forward and backward snowballing from seminal clinical studies). Crucially, Scopus incorporates standardized journal impact metrics—including CiteScore, SCImago Journal Rank (SJR), and Source Normalized Impact per Paper (SNIP)—alongside author <em>h</em>-index profiles (Elsevier, 2024). These indicators enable Kampus Bertam researchers to verify journal standing and avoid citing predatory publications.</p>
  <p class="body-text indent-h2">Because Scopus is an abstract-only secondary index, novices frequently mistake bibliographic metadata records for full-text availability; reference instruction is essential to teach patrons how to trigger UiTM's ANSI/NISO Z39.88 OpenURL link resolver, which cross-references Knowledge Bases And Related Tools (KBART) holdings data to route users seamlessly from Scopus citations to subscribed full-text PDFs.</p>

  <h2 class="section-heading" id="section-3-3">3.3 Institutional Digital Research and Pedagogical Repositories: UiTM IR and EQPS</h2>
  <p class="body-text indent-h2">To complement external commercial databases with localized scholarly output and curricular assessment records, PTAR Kampus Bertam relies on two internal digital reference sources: the UiTM Institutional Repository (UiTM IR, at https://ir.uitm.edu.my/) as its flagship open research repository, supported by the Electronic Question Paper System (EQPS, at https://eqps.uitm.edu.my/) as a specialized assessment archive (see Figure 10) (Universiti Teknologi MARA, 2026; Universiti Teknologi MARA Library, 2026d).</p>
  
  <img class="report-figure" src="{FIGS['fig10']}" alt="UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my" style="max-width: 85%;">
  <p class="caption">Figure 10. UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my</p>

  <p class="body-text indent-h2">UiTM IR archives the university's indigenous intellectual output, including postgraduate theses, dissertations, faculty journal preprints, conference proceedings, and research reports across all faculties (Universiti Teknologi MARA, 2026). For Kampus Bertam diploma students, UiTM IR serves as an authoritative primary reference model for local epidemiological data, research methodology formatting, and Malaysian healthcare case studies. Complementing this research archive, EQPS functions as a specialized tertiary pedagogical reference bank containing past-semester final examination papers across all UiTM diploma and degree programmes (Universiti Teknologi MARA Library, 2026d). During examination revision weeks, EQPS represents the single most heavily consulted reference source among Bertam students, allowing learners to analyze historical assessment structures in pharmacology, anatomy, and medical laboratory diagnostics.</p>
  <p class="body-text indent-h2">These digital repositories are anchored on-site by specialized physical reference collections at Blok Perpustakaan. Specifically, RAK 10 and RAK 11 house non-circulating reference works classified under Library of Congress Class W (General Medicine), Class QV (Pharmacology), and Class WY (Nursing) (see Appendix A, Figure 14). Prescribed core textbooks and syllabus materials are secured within the Koleksi Akses Terhad (Restricted Access Collection) room (see Appendix A, Figure 15), ensuring that high-demand clinical references remain available for continuous in-library consultation.</p>
  <p class="body-text indent-h2">A recurring limitation of both internal repositories is metadata inconsistency: older deposits in UiTM IR sometimes provide only abstracts or restricted embargoes rather than full theses, while newly revised syllabus codes in EQPS may lack historical paper continuity.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>Source Title</th>
        <th>Documentary Tier</th>
        <th>Indexing / Curation Standard</th>
        <th>Primary Curricular Utility</th>
        <th>Access / Content Limitation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>ClinicalKey &amp; ScienceDirect</strong></td>
        <td>Primary &amp; Secondary full-text databases</td>
        <td>Peer-reviewed journals, Emtree thesaurus</td>
        <td>Point-of-care guidelines, pharmacokinetics</td>
        <td>Subscription package embargoes, paywalls</td>
      </tr>
      <tr>
        <td><strong>Scopus (Elsevier)</strong></td>
        <td>Secondary abstract and citation index</td>
        <td>CiteScore, SJR, SNIP bibliometrics</td>
        <td>Citation chaining, journal quality verification</td>
        <td>Metadata only; requires OpenURL link resolver</td>
      </tr>
      <tr>
        <td><strong>UiTM IR &amp; EQPS Archives</strong></td>
        <td>Primary &amp; Tertiary institutional repositories</td>
        <td>Dublin Core, course-code taxonomy</td>
        <td>Local Malaysian clinical research, exam revision</td>
        <td>Embargoed full-text theses, syllabus code shifts</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 2. Comparative Matrix of Key Reference Sources at PTAR Kampus Bertam</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Evaluated against Katz's (2001) documentary typology and evaluation criteria, alongside Elsevier (2024) and Universiti Teknologi MARA (2026) technical standards.</p>

  <p class="body-text indent-h2">As synthesized in Table 2, these three source categories establish a balanced evidentiary ecosystem. ScienceDirect and ClinicalKey supply validated international full-text clinical evidence (Elsevier, 2024), Scopus provides macroscopic citation mapping and journal quality control (Elsevier, 2024), and UiTM IR alongside EQPS anchors student learning in local institutional scholarship and assessment benchmarks (Universiti Teknologi MARA, 2026; Universiti Teknologi MARA Library, 2026d).</p>
</section>"""
    sections.append(sec3_html)

    # 12. SECTION 4.0 INFORMATION REFERENCE SYSTEMS
    sec4_html = f"""<section class="report-section" id="section-4-0">
  <h1 class="section-heading">4.0 INFORMATION REFERENCE SYSTEMS</h1>
  
  <h2 class="section-heading" id="section-4-1">4.1 Unified Discovery Layer and ILS Integration: PERMATA Search</h2>
  <p class="body-text indent-h2">The technological backbone of bibliographic retrieval at PTAR Kampus Bertam is PERMATA Search (https://permata.uitm.edu.my/), UiTM Library's cloud-hosted, AI-assisted unified discovery service (see Figure 11) (Universiti Teknologi MARA Library, 2026b). Architecturally, PERMATA Search operates as a centralized discovery layer sitting atop UiTM's Integrated Library System (ILS), institutional repositories, and commercial electronic resource knowledge bases, federating metadata across all 34 UiTM branch libraries into a single search index (Universiti Teknologi MARA Library, 2026b; Universiti Teknologi MARA Pulau Pinang, 2026).</p>
  
  <img class="report-figure" src="{FIGS['fig11']}" alt="PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my" style="max-width: 85%;">
  <p class="caption">Figure 11. PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my</p>

  <p class="body-text indent-h2">Unlike legacy Online Public Access Catalogs (OPACs) that queried only local MARC21 bibliographic tables, PERMATA Search harvests local catalog records, OAI-PMH institutional repository feeds, and central publisher APIs. It applies natural language processing (NLP) and relevance-ranking algorithms to interpret student search queries and suggest contextually related literature (Universiti Teknologi MARA Library, 2026b). Through real-time API integration with the back-end ILS circulation module, patrons can filter holdings specifically to PTAR Kampus Bertam, verify live shelf status and Library of Congress classification call numbers at Blok Perpustakaan, place holds, renew loans, and export citations in RIS or BibTeX formats (Universiti Teknologi MARA Library, 2026b).</p>
  <p class="body-text indent-h2">From a technical systems perspective, however, unified web-scale discovery layers present trade-offs for specialized health sciences retrieval. Because PERMATA Search aggregates multidisciplinary records across millions of electronic articles and books, broad keyword searches can generate massive recall with diluted clinical precision, and the interface lacks native hierarchical MeSH tree browsing. Consequently, reference librarians must train health sciences students when to use PERMATA Search for known-item monograph look-ups and cross-disciplinary scoping versus when to query native database interfaces (such as ClinicalKey or PubMed) directly.</p>

  <h2 class="section-heading" id="section-4-2">4.2 Identity Management and Proxy Middleware: EZproxy, SSO, and MyKM</h2>
  <p class="body-text indent-h2">Because pharmacy and health sciences students frequently conduct literature searches from residential hostels or off-campus hospital clinical attachments, PTAR relies on an enterprise Identity and Access Management (IAM) architecture combining URL-rewriting proxy middleware (EZproxy) with federated Single Sign-On (SSO) authentication, surfaced through the MyKM (My Knowledge Management) portal at https://mykm.uitm.edu.my/ and the central library gateway at https://library.uitm.edu.my/ (see Figure 12) (Universiti Teknologi MARA Library, 2026a, 2026c).</p>
  
  <img class="report-figure" src="{FIGS['fig12']}" alt="Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat" style="max-width: 85%;">
  <p class="caption">Figure 12. Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat</p>

  <p class="body-text indent-h2">Technically, this remote access architecture operates through two complementary mechanisms. When an off-campus patron selects a subscribed database link via MyKM, the system authenticates their institutional credentials (<code>@student.uitm.edu.my</code> or <code>@uitm.edu.my</code>) against UiTM's central Lightweight Directory Access Protocol (LDAP) and Active Directory servers (Universiti Teknologi MARA Library, 2026a). For IP-authenticated publisher platforms, the EZproxy server acts as an intermediary network relay, rewriting target URLs so that external publisher servers recognize the incoming request as originating from UiTM's authorized institutional IP range. Concurrently, for platforms supporting SAML 2.0 federated identity (such as OpenAthens-enabled publishers), the SSO identity provider exchanges encrypted authentication assertions directly with the service provider without exposing personal user data. While this dual middleware provides seamless 24/7 off-campus access, users occasionally encounter broken proxy redirects when accessing direct publisher URLs found via external search engines (such as Google Scholar) unless they have configured institutional library links in their browser settings.</p>

  <h2 class="section-heading" id="section-4-3">4.3 Virtual Reference Management and Usage Analytics: Chat With Librarian and Project COUNTER</h2>
  <p class="body-text indent-h2">Beyond discovery and authentication, PTAR deploys specialized workflow and transaction-management systems that power virtual reference triage, digital interaction delivery, and information analytics across the university network (Universiti Teknologi MARA Library, 2026a, 2026c).</p>
  <p class="body-text indent-h2">First, the Chat With Librarian platform functions as a synchronous web-socket communication widget embedded across PTAR web properties, routing real-time patron queries to on-duty reference librarians and automatically converting off-hours inquiries into asynchronous helpdesk tickets (Universiti Teknologi MARA Library, 2026a, 2026c). Rather than operating as an isolated counter, the virtual reference desk generates detailed chat transcripts, response-time logs, and question categorization data that enable reference coordinators to analyze peak inquiry hours and frequently queried clinical topics.</p>
  <p class="body-text indent-h2">Crucially for digital reference and information analytics (IML302), PTAR integrates internal transaction logs with international standardized usage harvesting under the <strong>COUNTER Code of Practice Release 5.1</strong> (Project COUNTER, 2025). Rather than relying on raw web-server hits that inflate usage through double-clicks and web crawlers, PTAR's Electronic Resource Management (ERM) workflow harvests standardized JSON usage reports automatically from publisher platforms via the RESTful <strong>COUNTER API (SUSHI)</strong> protocol. Reference and acquisition librarians analyze four core COUNTER Master Reports—specifically the <em>Title Master Report (TR)</em> and <em>Platform Master Report (PR)</em>—tracking deduplicated metrics including:</p>
  <p class="body-text indent-h2">&bull; <code>Total_Item_Investigations</code>: Total interactions with an item, including abstract views, citation exports, and link clicks.</p>
  <p class="body-text indent-h2">&bull; <code>Unique_Item_Requests</code>: Deduplicated full-text HTML views or PDF downloads of an individual journal article or report.</p>
  <p class="body-text indent-h2">&bull; <code>Unique_Title_Requests</code>: Deduplicated interactions with a book or monograph, normalizing multi-chapter e-book downloads on ClinicalKey into a single title use.</p>
  <p class="body-text indent-h2">&bull; <code>No_License</code> Access Denials (Turnaways): Empirically quantifying how frequently pharmacy and health sciences patrons attempt to access unsubscribed specialty journals—providing hard data to justify annual subscription renewals, cost-per-use (CPU) calculations, and targeted SPP resource-sharing budgets.</p>

  <table class="report-table">
    <thead>
      <tr>
        <th>System Platform</th>
        <th>Core Technical Architecture</th>
        <th>Primary System Function</th>
        <th>Analytics / Data Output</th>
        <th>Technical Bottleneck</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>PERMATA Search</strong></td>
        <td>Cloud discovery index, MARC21, REST APIs</td>
        <td>Unified catalog and article discovery</td>
        <td>Search query logs, hold counts</td>
        <td>Lacks native MeSH tree explosion</td>
      </tr>
      <tr>
        <td><strong>EZproxy / SSO &amp; MyKM</strong></td>
        <td>URL-rewriting proxy, LDAP, SAML 2.0</td>
        <td>Off-campus authentication and IAM</td>
        <td>Session logins, remote proxy logs</td>
        <td>Direct external URLs bypass proxy</td>
      </tr>
      <tr>
        <td><strong>Chat &amp; Project COUNTER (SUSHI)</strong></td>
        <td>Web-socket chat, RESTful SUSHI protocol</td>
        <td>Virtual triage, usage analytics &amp; ERM</td>
        <td>COUNTER 5.1 metrics (TR/PR, CPU)</td>
        <td>Asynchronous off-hours queuing</td>
      </tr>
    </tbody>
  </table>
  <p class="caption">Table 3. Comparative Matrix of Core Reference Systems at PTAR Kampus Bertam</p>
  <p class="body-text indent-h2" style="font-size: 9pt; font-style: italic; color: #444;"><em>Note.</em> Architectural and analytics specifications synthesized from Universiti Teknologi MARA Library (2026a, 2026b, 2026c) and Project COUNTER (2025).</p>

  <p class="body-text indent-h2">Table 3 illustrates the technical specialization of each system layer. PERMATA Search resolves bibliographic fragmentation through unified cloud indexing (Universiti Teknologi MARA Library, 2026b), EZproxy and MyKM enforce license-compliant remote authentication (Universiti Teknologi MARA Library, 2026a, 2026c), and the Chat With Librarian platform alongside Project COUNTER automates frontline service workflows while generating empirical usage analytics for administrative decision-making (Project COUNTER, 2025; Universiti Teknologi MARA Library, 2026c).</p>
</section>"""
    sections.append(sec4_html)

    # 13. SECTION 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS
    sec5_html = """<section class="report-section" id="section-5-0">
  <h1 class="section-heading">5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS</h1>
  
  <h2 class="section-heading" id="section-5-1">5.1 Synthesis of Empirical Findings, Reflection, and Operational Limitations</h2>
  <p class="body-text indent-h2">This investigation demonstrates that Perpustakaan Tun Abdul Razak (PTAR) UiTM Cawangan Pulau Pinang Kampus Bertam operates as an integrated socio-technical knowledge ecosystem purpose-built for allied health sciences and pharmacy education. Rather than functioning in isolation, the library's reference services, sources, and systems operate symbiotically:</p>
  <p class="body-text indent-h2">&bull; <strong>Reference Services</strong> provide essential human diagnostic mediation, translating ambiguous student clinical inquiries into structured search strategies through consultations, KKM instruction, and SPP document supply.</p>
  <p class="body-text indent-h2">&bull; <strong>Reference Sources</strong> supply a multi-tiered evidentiary base across primary, secondary, and tertiary tiers, combining peer-reviewed clinical databases (ScienceDirect, ClinicalKey), bibliometric citation indexes (Scopus), and localized institutional repositories (UiTM IR, EQPS), complemented by specialized on-site medical reference collections.</p>
  <p class="body-text indent-h2">&bull; <strong>Reference Systems</strong> deliver the technical retrieval, authentication, and analytics infrastructure (PERMATA Search, EZproxy/SSO, MyKM, and automated ticketing) required to sustain 24/7 scholarly access across physical and clinical environments.</p>
  <p class="body-text indent-h2">Reflecting on the overarching role of the Reference Department, PTAR Kampus Bertam demonstrates that reference personnel are indispensable catalysts for student academic success and equitable library accessibility. By bridging the gap between complex biomedical databases and undergraduate information literacy skills—and by extending physical counter advisory into 24/7 cloud-authenticated digital channels—the Reference Unit ensures that diploma students in clinical hospital attachments, laboratory rotations, and campus hostels enjoy uninterrupted, equitable access to validated scholarly evidence.</p>
  <p class="body-text indent-h2">Simultaneously, critical evaluation identifies three structural constraints at the Bertam branch:</p>
  <p class="body-text indent-h2">1. <strong>Specialist Staffing Bottlenecks:</strong> Operating under a differentiated model with a single Senior Librarian and Senior Library Assistants serving over a thousand students across six healthcare diploma programmes limits embedded clinical librarianship.</p>
  <p class="body-text indent-h2">2. <strong>Voluntary User Education Participation:</strong> Despite evidence of low eHealth literacy (Blebil et al., 2022) and high reliance on consumer search engines (Htay et al., 2022), KKM attendance remains largely voluntary.</p>
  <p class="body-text indent-h2">3. <strong>Discovery Friction in Clinical Searching:</strong> Web-scale discovery tools (PERMATA Search) lack hierarchical MeSH tree browsing, leading to high recall but low precision in clinical scoping.</p>
  <p class="body-text indent-h2">Quarterly statistical records from the <em>e-Pocket Statistik Perpustakaan UiTM</em> show that PTAR Kampus Bertam recorded 818 tracked service/instructional units in Quarter 1 (Q1) of 2024 and increased to 930 units in Quarter 2 (Q2) of 2025, demonstrating active demand that justifies systemic operational upgrades (Universiti Teknologi MARA Library, 2025).</p>

  <h2 class="section-heading" id="section-5-2">5.2 Strategic Recommendations for Health Sciences Reference Excellence</h2>
  <p class="body-text indent-h2">To address these operational gaps and elevate reference performance at PTAR Kampus Bertam, three evidence-driven interventions are recommended:</p>
  <p class="body-text indent-h2">1. <strong>Curriculum-Embedded KKM Micro-Credentials:</strong> In response to empirical data showing 34.7% low eHealth literacy among Malaysian pharmacy students (Blebil et al., 2022) and 92.0% reliance on general search engines (Htay et al., 2022), PTAR should collaborate with the Deans of the Faculty of Pharmacy and Faculty of Health Sciences to integrate KKM micro-credentials as mandatory, credit-bearing components within first-year foundational courses and final-year research modules.</p>
  <p class="body-text indent-h2">2. <strong>Formalizing the Bertam Academic Health Library Consortium Corridor:</strong> Leveraging the existing Memorandum of Understanding (MoU) between UiTM and USM, PTAR Kampus Bertam should establish an expedited local document delivery and reciprocal consultation corridor with the USM IPPT (AMDI / PKTAAB) Library (located 1 km away), expanding access to high-cost oncology and biomedical serials while mitigating PTAR's 122-seat capacity limit.</p>
  <p class="body-text indent-h2">3. <strong>Closing the RUSA Behavioral Gap via AI-Assisted Clinical Triage:</strong> Addressing the chat reference gaps identified in Malaysian academic libraries (Mohd Azmi et al., 2017), PTAR should implement structured PICO-based clinical interview prompt templates within the AskLibrarian / Chat With Librarian interface and deploy browser extension link resolvers (such as LibKey Nomad) to eliminate off-campus proxy bypass errors.</p>
  <p class="body-text indent-h2">By implementing these evidence-driven enhancements, PTAR Kampus Bertam will further solidify its position as an indispensable catalyst for clinical scholarship, academic integrity, and healthcare workforce readiness within the UiTM system.</p>
</section>"""
    sections.append(sec5_html)

    # 14. REFERENCES
    refs_html = """<section class="report-section" id="section-references">
  <h2 class="preliminary-heading">REFERENCES</h2>
  <p class="reference-entry">American Library Association. (2023). <em>Guidelines for behavioral performance of reference and information service providers</em> (Version 2023). Reference and User Services Association (RUSA). https://www.ala.org/rusa/resources/guidelines/guidelinesbehavioral</p>
  <p class="reference-entry">Association of College and Research Libraries. (2016). <em>Framework for information literacy for higher education</em>. American Library Association. http://www.ala.org/acrl/standards/ilframework</p>
  <p class="reference-entry">Blebil, A. Q., Dujaili, J. A., Mohammed, A. H., Saghir, S. A. M., Al-Hassany, M., &amp; Teoh, K. W. (2022). Exploring the eHealth literacy and mobile health application utilisation amongst Malaysian pharmacy students. <em>Journal of Telemedicine and Telecare</em>, <em>29</em>(1), 58–71. https://doi.org/10.1177/1357633x221077869</p>
  <p class="reference-entry">Bopp, R. E., &amp; Smith, L. C. (Eds.). (2011). <em>Reference and information services: An introduction</em> (4th ed.). Libraries Unlimited.</p>
  <p class="reference-entry">Cassell, K. A., &amp; Hiremath, U. (2023). <em>Reference and information services: An introduction</em> (5th ed.). ALA Neal-Schuman.</p>
  <p class="reference-entry">Elsevier. (2024). <em>Scopus and ScienceDirect content coverage and research discovery guide</em>. Elsevier B.V. https://www.elsevier.com/</p>
  <p class="reference-entry">Hernon, P., &amp; McClure, C. R. (1987). <em>Unobtrusive testing and library reference services</em>. Ablex Publishing Corporation.</p>
  <p class="reference-entry">Htay, M. N. N., Parial, L. L., Tolabing, M. C., Dadaczynski, K., Okan, O., Leung, A. Y. M., &amp; Su, T. T. (2022). Digital health literacy, online information-seeking behaviour, and satisfaction of Covid-19 information among the university students of East and South-East Asia. <em>PLOS ONE</em>, <em>17</em>(4), e0266276. https://doi.org/10.1371/journal.pone.0266276</p>
  <p class="reference-entry">Katz, W. A. (2001). <em>Introduction to reference work: Vol. 1. Basic information services &amp; Vol. 2. Reference services and reference processes</em> (8th ed.). McGraw-Hill.</p>
  <p class="reference-entry">Ming, L. C., Hameed, M. A., Lee, D. D., Aow, C. W., Goh, H. P., Hadi, M. A., &amp; Khan, T. M. (2016). Use of medical mobile applications among hospital pharmacists in Malaysia. <em>Therapeutic Innovation &amp; Regulatory Science</em>, <em>50</em>(4), 419–426. https://doi.org/10.1177/2168479015624732</p>
  <p class="reference-entry">Mohd Azmi, N. A., Noorhidawati, A., &amp; Yanti Idaya Aspura, M. K. (2017). Librarians' behavioral performance on chat reference service in academic libraries: Perceived importance vs actual practices. <em>Malaysian Journal of Library &amp; Information Science</em>, <em>22</em>(3), 19–33. https://doi.org/10.22452/mjlis.vol22no3.2</p>
  <p class="reference-entry">Project COUNTER. (2025). <em>The COUNTER code of practice for release 5.0.1 / 5.1</em>. Counter Metrics. https://www.projectcounter.org/</p>
  <p class="reference-entry">Tri-Agif, I., Noorhidawati, A., &amp; Ghalebandi, S. G. (2016). Continuance intention of using ebook among higher education students. <em>Malaysian Journal of Library &amp; Information Science</em>, <em>21</em>(1), 19–33. https://doi.org/10.22452/mjlis.vol21no1.2</p>
  <p class="reference-entry">Universiti Teknologi MARA. (2026). <em>UiTM Institutional Repository (UiTM IR): Preserving university intellectual assets</em>. https://ir.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2025). <em>e-Pocket statistik Perpustakaan UiTM (Suku Pertama 2024 – Suku Kedua 2025)</em>. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026a). <em>About PTAR: History, campus libraries, and operational profile</em>. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026b). <em>PERMATA Search: Next-generation discovery platform user manual</em>. Perpustakaan Tun Abdul Razak. https://permata.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026c). <em>Research support, reference services, and user education guide</em>. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Library. (2026d). <em>Electronic Question Paper System (EQPS) portal user guide</em>. Perpustakaan Tun Abdul Razak. https://eqps.uitm.edu.my/</p>
  <p class="reference-entry">Universiti Teknologi MARA Pulau Pinang. (2026). <em>Perpustakaan Tun Abdul Razak (PTAR) Kampus Bertam: Profil perpustakaan dan direktori perkhidmatan</em>. https://penang.uitm.edu.my/bertam/index.php/ptar</p>
  <p class="reference-entry">Wan Dollah, W. A. K., &amp; Singh, D. (2010). Determining the effectiveness of digital reference services in Malaysian academic libraries. <em>The Reference Librarian</em>, <em>51</em>(4), 329–354. https://doi.org/10.1080/02763877.2010.501432</p>
  <p class="reference-entry">Wong, M. A., &amp; Saunders, L. (Eds.). (2020). <em>Reference and information services: An introduction</em> (6th ed.). Libraries Unlimited.</p>
</section>"""
    sections.append(refs_html)

    # 15. APPENDIX A
    app_html = f"""<section class="report-section" id="section-appendix-a">
  <h1 class="section-heading">APPENDIX A: EMPIRICAL PHOTOGRAPHIC ARCHIVE OF PTAR KAMPUS BERTAM REFERENCE INFRASTRUCTURE</h1>
  <p class="body-text indent-h2">This appendix documents the physical, spatial, and technical reference environment of Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA Cawangan Pulau Pinang Kampus Bertam, through on-site empirical field photography conducted at Blok Perpustakaan. The plates substantiate the operational realities discussed across Sections 1.0 through 4.0 of this report.</p>

  <img class="report-figure" src="{FIGS['fig13']}" alt="Visitor Registration Terminal Kiosk (Left) and RFID Electronic Security Exit Detection Gates (Right)" style="max-width: 90%;">
  <p class="caption">Figure 13. Visitor Registration Terminal Kiosk (Left) and RFID Electronic Security Exit Detection Gates (Right)</p>

  <img class="report-figure" src="{FIGS['fig14']}" alt="Health Sciences Reference Collection Signboard for RAK 10 (Left) and Reference Area Stacks (Right)" style="max-width: 90%;">
  <p class="caption">Figure 14. Health Sciences Reference Collection Signboard for RAK 10 (Left) and Reference Area Stacks (Right)</p>

  <img class="report-figure" src="{FIGS['fig15']}" alt="Koleksi Akses Terhad (Restricted Syllabus Reserve Room) (Left) and Periodicals / Bound Serials Reading Section (Right)" style="max-width: 90%;">
  <p class="caption">Figure 15. Koleksi Akses Terhad (Restricted Syllabus Reserve Room) (Left) and Periodicals / Bound Serials Reading Section (Right)</p>

  <img class="report-figure" src="{FIGS['fig16']}" alt="Collaborative Research Consultation Room (Bilik Diskusi 1 Al-Razi) (Left) and Individual Quiet Study Carrels (Right)" style="max-width: 90%;">
  <p class="caption">Figure 16. Collaborative Research Consultation Room (Bilik Diskusi 1 Al-Razi) (Left) and Individual Quiet Study Carrels (Right)</p>
</section>"""
    sections.append(app_html)

    return "\n".join(sections)

def build_markdown():
    md_content = f"""# UNIVERSITI TEKNOLOGI MARA
## KOLEJ PENGAJIAN PENGKOMPUTERAN, INFORMATIK DAN MATEMATIK
### FAKULTI SAINS MAKLUMAT

**COURSE CODE:** {COURSE_CODE}  
**COURSE NAME:** {COURSE_NAME}  
**SEMESTER:** SEMESTER 20264 (SESSION 2026/2027, SEMESTER I)  
**PROGRAMME:** {PROGRAMME}  
**CLASS GROUP:** {CLASS_GROUP} ({FACULTY_CAMPUS})  

# INDIVIDUAL ASSIGNMENT (30%)

### TITLE:
## {DOC_TITLE}

**PREPARED BY:** {AUTHOR_NAME} ({STUDENT_ID})  
**PREPARED FOR:** {LECTURER}  
**SUBMISSION DEADLINE:** {DEADLINE}  

---

## STUDENT PLEDGE OF ACADEMIC INTEGRITY

As a student of Universiti Teknologi MARA (UiTM), it is my responsibility to act in accordance with UiTM's academic assessment and evaluation policy. I hereby pledge to uphold academic integrity and pursue scholarly activities at UiTM in an honest and responsible manner. I will neither engage in nor tolerate acts of academic dishonesty, academic misconduct, or academic fraud, including but not limited to:

a. **Cheating:** Using or attempting to use any unauthorized device, assistance, sources, practice, or materials while completing academic assessments. This includes, but is not limited to, copying from another student, allowing others to copy, engaging in unauthorized collaboration on an assignment or open-book test, or participating in any conduct that can be construed as cheating.

b. **Plagiarism:** Using or attempting to use the work of others (ideas, design, words, art, music, etc.) without acknowledging the source, using or purchasing materials prepared by another person or agency, or engaging in any behavior that a reasonable person would consider plagiarism.

c. **Fabrication:** Falsifying data, information, or citations in any academic assessment and evaluation.

d. **Deception:** Providing false information with the intent to deceive an instructor concerning any academic assessment and evaluation.

e. **Furnishing False Information:** Providing false information or false representation to any UiTM official, instructor, or administrative office.

With this pledge, I am fully aware that I am obliged to conduct myself with the utmost honesty and integrity. I fully understand that disciplinary action may be taken against me if I violate this pledge in any manner.

**Signature:** _________________________________  
**Name:** {AUTHOR_NAME}  
**Matric Number:** {STUDENT_ID}  
**Course Code:** {COURSE_CODE}  
**Programme Code:** CDIM144 (Group: {CLASS_GROUP})  
**Faculty / Campus:** {FACULTY_CAMPUS}  

*Students are required to sign one pledge for each course taken. Bahagian Pentaksiran dan Penilaian Akademik 2021*

---

## ACKNOWLEDGEMENT

First and foremost, I express my deepest gratitude to Almighty Allah for granting the health, perseverance, and intellectual clarity required to bring this empirical investigation to successful fruition. I extend my profound appreciation to my esteemed course lecturer, Dr. Sharunizam Bin Shari, whose rigorous pedagogical guidance, constructive scholarly critique, and exemplary instruction throughout IML302 (Digital Reference and Information Analytics) provided the intellectual foundation and methodological structure for this report.

Furthermore, I convey my sincere gratitude to the professional librarians and administrative personnel at Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA Cawangan Pulau Pinang Kampus Bertam—particularly Timbalan Ketua Pustakawan Puan Nurhayati Binti Hassan and the dedicated staff of the Research, Learning & Reference Unit, the Journal & E-Book Unit, and the Customer Services Unit. Their published institutional portals, digital repositories, statistical records, and on-site service charters provided the indispensable empirical data and operational context for this study.

I also wish to thank my fellow classmates in cohort KCDIM1445E at UiTM Cawangan Kedah, Kampus Sungai Petani, for their collaborative camaraderie and stimulating academic discussions on reference service dynamics. Finally, my heartfelt gratitude goes to my family for their unwavering encouragement, patience, and moral support throughout my academic journey in library informatics.

---

## TABLE OF CONTENTS

- **STUDENT PLEDGE OF ACADEMIC INTEGRITY** ..................................................... ii
- **ACKNOWLEDGEMENT** .......................................................................................... iii
- **TABLE OF CONTENTS** .......................................................................................... iv
- **TABLE OF FIGURES** ................................................................................................ v
- **LIST OF TABLES** .................................................................................................... vi
- **EXECUTIVE SUMMARY** .......................................................................................... vii
- **1.0 INTRODUCTION** ............................................................................................ 1
  - 1.1 Institutional Context and History of PTAR Kampus Bertam ........................ 1
  - 1.2 Organizational Structure and Reference Operations .................................... 2
  - 1.3 Objectives and Analytical Scope .................................................................... 3
- **2.0 INFORMATION REFERENCE SERVICES** .................................................... 3
  - 2.1 Diagnostic Research Consultation and Multi-Channel Reference ............... 3
  - 2.2 Information Literacy Instruction: Kelas Kemahiran Maklumat (KKM) ......... 5
  - 2.3 Inter-Library Loan and Document Delivery (ILL/DDS) ................................. 6
- **3.0 INFORMATION REFERENCE SOURCES** ..................................................... 8
  - 3.1 Clinical Point-of-Care and Full-Text Biomedical Databases: ClinicalKey and ScienceDirect .. 8
  - 3.2 Multidisciplinary Citation and Bibliometric Index: Scopus .......................... 9
  - 3.3 Institutional Digital Research and Pedagogical Repositories: UiTM IR and EQPS .. 10
- **4.0 INFORMATION REFERENCE SYSTEMS** ...................................................... 12
  - 4.1 Unified Discovery Layer and ILS Integration: PERMATA Search .................. 12
  - 4.2 Identity Management and Proxy Middleware: EZproxy, SSO, and MyKM ... 13
  - 4.3 Virtual Reference Management and Usage Analytics: Chat With Librarian and Project COUNTER .. 14
- **5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS** ........................ 16
  - 5.1 Synthesis of Empirical Findings, Reflection, and Operational Limitations .. 16
  - 5.2 Strategic Recommendations for Health Sciences Reference Excellence ... 17
- **REFERENCES** ........................................................................................................ 19
- **APPENDIX A: EMPIRICAL PHOTOGRAPHIC ARCHIVE OF PTAR KAMPUS BERTAM REFERENCE INFRASTRUCTURE** .. 21

---

## TABLE OF FIGURES

- **Figure 1:** Architectural Exterior of Blok Perpustakaan, PTAR UiTM Cawangan Pulau Pinang Kampus Bertam
- **Figure 2:** Operational Organization and Functional Service Units of PTAR Kampus Bertam
- **Figure 3:** PTAR Loan Eligibility and Borrowing Entitlement Regulations
- **Figure 4:** PTAR Kampus Bertam Reference and Service Operating Hours Schedule
- **Figure 5:** Customer Services Counter (Left) and Physical Reference Advisory Desk (Right) at PTAR Kampus Bertam
- **Figure 6:** Computer Laboratory Workstations for Information Literacy Instruction (KKM)
- **Figure 7:** Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter
- **Figure 8:** ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources
- **Figure 9:** Scopus Multidisciplinary Citation and Abstract Database Interface
- **Figure 10:** UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my
- **Figure 11:** PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my
- **Figure 12:** Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat
- **Figure 13:** Visitor Registration Terminal Kiosk (Left) and RFID Electronic Security Exit Detection Gates (Right)
- **Figure 14:** Health Sciences Reference Collection Signboard for RAK 10 (Left) and Reference Area Stacks (Right)
- **Figure 15:** Koleksi Akses Terhad (Restricted Syllabus Reserve Room) (Left) and Periodicals / Bound Serials Reading Section (Right)
- **Figure 16:** Collaborative Research Consultation Room (Bilik Diskusi 1 Al-Razi) (Left) and Individual Quiet Study Carrels (Right)

---

## LIST OF TABLES

- **Table 1:** Comparative Matrix of Core Reference Services at PTAR Kampus Bertam
- **Table 2:** Comparative Matrix of Key Reference Sources at PTAR Kampus Bertam
- **Table 3:** Comparative Matrix of Core Reference Systems at PTAR Kampus Bertam

---

## EXECUTIVE SUMMARY

This study presents an empirical investigation and critical analysis of the information reference infrastructure at Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA (UiTM) Cawangan Pulau Pinang Kampus Bertam. Established in July 2011 in Bertam Perdana, Kepala Batas, Seberang Perai Utara, Kampus Bertam operates as a specialized healthcare satellite campus serving the Faculty of Pharmacy and the Faculty of Health Sciences. Employing a tripartite analytical framework grounded in contemporary reference theory and library informatics, this report systematically evaluates the operational efficacy, technical architecture, and pedagogical impact of the library's reference ecosystem across three interconnected dimensions: services, sources, and systems.

First, three core reference services are examined: diagnostic Research Consultations and Multi-Channel Reference delivery evaluated against Reference and User Services Association (RUSA) behavioral performance guidelines (American Library Association, 2023) and William A. Katz's (2001) four-tier question taxonomy; structured Information Literacy instruction delivered via Kelas Kemahiran Maklumat (KKM) grounded in the Association of College and Research Libraries (ACRL, 2016) Framework; and Inter-Library Loan and Document Delivery Services (ILL/DDS / SPP) coordinated across the 34-campus PTAR system, the Persidangan Perpustakaan Universiti dan Perpustakaan Negara (PERPUN) consortium, and a local bilateral academic health library corridor with Universiti Sains Malaysia (USM) IPPT Bertam. Second, three authoritative reference source categories are evaluated across Katz's primary, secondary, and tertiary documentary tiers: Elsevier's ScienceDirect and ClinicalKey biomedical full-text platforms, the Scopus bibliometric indexing database, and UiTM's indigenous digital archives comprising the UiTM Institutional Repository (UiTM IR) and the Electronic Question Paper System (EQPS), corroborated by on-site physical reference collections in clinical medicine (Class W) and pharmacology (Class QV). Third, the underlying technological systems enabling discovery, authentication, and workflow analytics are scrutinized: the AI-enhanced PERMATA Search discovery layer, the EZproxy and Single Sign-On (SSO) remote authentication middleware integrated with the MyKM dashboard, and virtual reference management platforms evaluated through the international Project COUNTER Release 5.1 code of practice and RESTful SUSHI harvesting protocols.

While PTAR Kampus Bertam effectively integrates human mediation with enterprise cloud systems to support clinical and pharmaceutical scholarship, critical analysis reveals operational vulnerabilities, including staffing constraints within the branch reference unit, asynchronous response delays outside standard operating hours, and taxonomy mismatches between natural-language discovery tools and controlled medical vocabularies. Targeted recommendations are proposed to strengthen reference analytics, automate thesaurus mapping, and optimize instructional outreach.

---

## 1.0 INTRODUCTION

### 1.1 Institutional Context and History of PTAR Kampus Bertam

Academic libraries serve as the epistemic backbone of higher education institutions, curating, organizing, and mediating access to scholarly knowledge. In an era defined by rapid biomedical publishing and distributed clinical training, the capacity of a specialized branch library to deliver rigorous reference mediation directly shapes undergraduate research quality and clinical competence. This report provides a critical evaluation of the information reference ecosystem at Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA (UiTM) Cawangan Pulau Pinang Kampus Bertam.

Situated in the educational hub of Bertam Perdana, Kepala Batas, Seberang Perai Utara, Pulau Pinang, UiTM Kampus Bertam commenced academic operations in July 2011 as the second campus of UiTM Cawangan Pulau Pinang, complementing the main engineering and business campus in Permatang Pauh (Universiti Teknologi MARA Pulau Pinang, 2026). Unlike generalist branch libraries, PTAR Kampus Bertam is purpose-built to support pharmaceutical and allied health sciences education. The campus hosts the Faculty of Pharmacy—offering the sole public university Diploma in Pharmacy (PH110) in Malaysia—alongside the Faculty of Health Sciences, which administers diploma programmes in Medical Laboratory Technology (HS111), Environmental Health (HS113), Nursing (HS114), Physiotherapy (HS115), and Occupational Therapy (HS116) (Universiti Teknologi MARA Pulau Pinang, 2026).

Operating within a dedicated facility designated as Blok Perpustakaan (see Figure 1), PTAR Kampus Bertam accommodates 122 concurrent users and integrates collaborative study zones, computer workstations, reading halls, and a specialized print collection of biomedical monographs, pharmacopoeias, and clinical handbooks (Universiti Teknologi MARA Library, 2026a; Universiti Teknologi MARA Pulau Pinang, 2026). Beyond specialized reference mediation, the branch provides routine general library services including automated book borrowing and renewal, open reading lounges, collaborative discussion carrels, computer and printing workstations, and reprographic facilities (Universiti Teknologi MARA Pulau Pinang, 2026). Administratively, the branch functions within a dual governance model: local physical services are tailored to the allied health schedules of Kampus Bertam, while digital acquisitions, discovery infrastructure, and licensing agreements are centrally administered by PTAR Shah Alam across all 34 UiTM campuses (Universiti Teknologi MARA Library, 2026a, 2026b).

![Figure 1. Architectural Exterior of Blok Perpustakaan, PTAR UiTM Cawangan Pulau Pinang Kampus Bertam](figures_ptar_bertam/fig1_ptar_bertam_building.jpg)

*Figure 1. Architectural Exterior of Blok Perpustakaan, PTAR UiTM Cawangan Pulau Pinang Kampus Bertam*

### 1.2 Organizational Structure and Reference Operations

Reference and research support at PTAR Kampus Bertam are administered under the oversight of Timbalan Ketua Pustakawan (KUP) / Senior Librarian Puan Nurhayati Binti Hassan through three interdependent operational units (see Figure 2) (Universiti Teknologi MARA Pulau Pinang, 2026). Frontline scholarly advisory and user education fall under the Research, Learning & Reference Unit (Unit Penyelidikan, Pembelajaran & Rujukan), staffed by Senior Library Assistant Puan Naziraqh Binti Azizan. This unit coordinates closely with the Journal & E-Book Unit (Unit Journal & E-Book), managed by Encik Muhamad Firdaus Bin Bzawi, and the Customer Services Unit (Unit Perkhidmatan Pelanggan), operated by Puan Nor Eirma Safiza Binti Ghazali and Encik Muhammad Shahmi Bin Mohd Sohairi (Universiti Teknologi MARA Pulau Pinang, 2026).

![Figure 2. Operational Organization and Functional Service Units of PTAR Kampus Bertam](figures_ptar_bertam/fig2_ptar_service_units.png)

*Figure 2. Operational Organization and Functional Service Units of PTAR Kampus Bertam*

Contemporary library science scholarship emphasizes that academic reference personnel have evolved from passive desk attendants into embedded instructional partners and clinical information navigators (Cassell & Hiremath, 2023; Wong & Saunders, 2020). Because healthcare curricula require strict adherence to Evidence-Based Medicine (EBM), pharmacovigilance, and diagnostic accuracy, reference staff actively guide students away from unvetted commercial search engines toward peer-reviewed biomedical literature (Universiti Teknologi MARA Library, 2026c). Furthermore, the Customer Services and Reference units jointly enforce institutional circulation entitlements—regulating loan quotas and durations across student, faculty, and administrative tiers (see Figure 3)—to ensure high-demand clinical textbooks remain equitable and accessible.

Evaluated through Bopp and Smith's (2011) organizational framework, PTAR Kampus Bertam operates a differentiated paraprofessional reference model in which frontline Senior Library Assistants handle directional and ready-reference triage while escalating complex clinical literature scoping to the sole Senior Librarian. While cost-effective for a satellite branch, this staffing ratio creates acute consultation bottlenecks during mid-semester and final-year project (FYP) cycles, limiting the capacity for proactive "embedded librarianship" (Bopp & Smith, 2011; Katz, 2001) within the Faculty of Pharmacy and Faculty of Health Sciences.

![Figure 3. PTAR Loan Eligibility and Borrowing Entitlement Regulations](figures_ptar_bertam/fig10_ptar_borrowing_eligibility.jpg)

*Figure 3. PTAR Loan Eligibility and Borrowing Entitlement Regulations*

### 1.3 Objectives and Analytical Scope

This study critically evaluates the reference ecosystem of PTAR UiTM Cawangan Pulau Pinang Kampus Bertam across three core dimensions:

1. **Information Reference Services:** Assessing the operational workflows, pedagogical methodologies, and service constraints of Research Consultations, Kelas Kemahiran Maklumat (KKM), and Inter-Library Loan (ILL/DDS).
2. **Information Reference Sources:** Evaluating the authority, indexing architecture, and curricular utility of ScienceDirect/ClinicalKey, Scopus, and internal institutional repositories (UiTM IR and EQPS), corroborated by physical reference collections.
3. **Information Reference Systems:** Analyzing the technical protocols, interoperability, and analytics capabilities of PERMATA Search, EZproxy/SSO identity middleware, and virtual reference management platforms.

---

## 2.0 INFORMATION REFERENCE SERVICES

### 2.1 Diagnostic Research Consultation and Multi-Channel Reference

Frontline reference mediation at PTAR Kampus Bertam operates through a hybrid service delivery model combining physical counter consultations with synchronous and asynchronous virtual channels. In-person queries are received at the Customer Services and Reference Counter (Kaunter Perkhidmatan Pelanggan & Rujukan) on the ground floor of Blok Perpustakaan during scheduled operating hours (see Figures 4 and 5) (Universiti Teknologi MARA Pulau Pinang, 2026). Students and faculty requiring intensive literature scoping can book individualized research consultations, while off-campus patrons access synchronous support via the central Chat With Librarian portal widget and branch WhatsApp/telephone helplines (Universiti Teknologi MARA Library, 2026a, 2026c).

![Figure 4. PTAR Kampus Bertam Reference and Service Operating Hours Schedule](figures_ptar_bertam/fig3_ptar_operating_hours.png)

*Figure 4. PTAR Kampus Bertam Reference and Service Operating Hours Schedule*

![Figure 5. Customer Services Counter (Left) and Physical Reference Advisory Desk (Right) at PTAR Kampus Bertam](figures_ptar_bertam/fig5_reference_counter_desk.jpg)

*Figure 5. Customer Services Counter (Left) and Physical Reference Advisory Desk (Right) at PTAR Kampus Bertam*

Operationally, inquiries received across physical and virtual channels at PTAR Kampus Bertam stratify across William A. Katz's (2001) four-tier taxonomy of reference transactions:
1. **Directional Queries:** Routine inquiries regarding Blok Perpustakaan study zones, computer terminals, and printing/photocopying facilities.
2. **Ready-Reference Queries:** Fast-lookup transactions verifying borrowing quotas, reserve desk loan renewals, or pharmacopoeia shelf call numbers.
3. **Specific-Search Queries:** Targeted lookups locating known clinical journal articles, clinical practice guidelines (CPGs), or specific past-semester examination papers.
4. **Research Consultations:** In-depth, multi-step consultations requiring comprehensive literature scoping, complex search syntax formulation, and citation verification for final-year projects and clinical case studies.

Empirical research on digital reference services (DRS) across Malaysian academic libraries, including PTAR UiTM, demonstrates that while asynchronous email and web-form workflows effectively resolve directional and specific-search questions, synchronous chat and face-to-face interviews remain indispensable for iterative query negotiation in complex research consultations (Wan Dollah & Singh, 2010). However, as revealed in a benchmark study co-authored by PTAR Pulau Pinang librarians on chat reference performance under RUSA guidelines (Mohd Azmi et al., 2017), academic reference staff frequently encounter significant behavioral practice gaps during live chat interactions—particularly during the *Listening/Inquiring* (conducting an in-depth reference interview in text) and *Searching* (collaboratively guiding the patron) phases.

Reference interactions are structured around the behavioral performance guidelines established by the Reference and User Services Association (RUSA), emphasizing approachability, active listening, and systematic query probing (American Library Association, 2023). Allied health and pharmacy diploma students frequently initiate inquiries with overly broad or ambiguous clinical questions, such as general requests for "antibiotic resistance" or "stroke rehabilitation". To overcome these formulation gaps—which classic unobtrusive evaluation studies identify as a primary cause of reference failure (Hernon & McClure, 1987)—reference staff conduct structured diagnostic interviews using the PICO (Population, Intervention, Comparison, Outcome) clinical questioning framework. Staff assist patrons in translating vernacular health concepts into controlled vocabulary descriptors, such as National Library of Medicine Medical Subject Headings (MeSH) for PubMed searching or Emtree terms and Boolean field operators for Elsevier databases, alongside publication date and clinical trial limiters.

Critically, while this hybrid model expands access, physical reference counter coverage is restricted to standard weekday administrative hours (see Figure 4). Diploma students engaged in hospital clinical placements or late-night laboratory study must rely on the centralized Chat With Librarian queue or asynchronous ticket submissions, where centralized librarians at other branches may lack immediate familiarity with Kampus Bertam's local print reserve holdings.

### 2.2 Information Literacy Instruction: Kelas Kemahiran Maklumat (KKM)

To cultivate autonomous information discernment, PTAR Kampus Bertam administers structured user education modules known across the university system as Kelas Kemahiran Maklumat (KKM) (Universiti Teknologi MARA Library, 2026c; Universiti Teknologi MARA Pulau Pinang, 2026). Recognizing that generational familiarity with consumer web interfaces does not translate into competency in Boolean logic or biomedical source appraisal, reference staff ground KKM pedagogy in the Association of College and Research Libraries (ACRL) *Framework for Information Literacy for Higher Education* (ACRL, 2016).

This curricular grounding is strongly justified by empirical health informatics research in Malaysia. In a multi-institutional study of 415 Malaysian pharmacy undergraduates, Blebil et al. (2022) revealed that 34.7% of students exhibited low eHealth literacy, 42.4% lacked confidence in making clinical decisions based on retrieved online information, and 35.2% lacked the critical appraisal skills necessary to distinguish high-quality scholarly evidence from unverified web content. Complementing this, Ming et al. (2016) demonstrated that although Malaysian hospital pharmacy personnel actively rely on mobile medical reference applications (predominantly Micromedex, Lexicomp, and Medscape), formal training is essential to prevent erroneous drug-dosage retrieval. Furthermore, broader Southeast Asian university surveys indicate that 92.0% of students rely on general web search engines and 88.4% turn to social media as primary health information sources, whereas specialized biomedical portals are consulted by only 64.7% (Htay et al., 2022).

![Figure 6. Computer Laboratory Workstations for Information Literacy Instruction (KKM)](figures_ptar_bertam/fig6_computer_lab_workstations.jpg)

*Figure 6. Computer Laboratory Workstations for Information Literacy Instruction (KKM)*

Delivered through dedicated computer laboratory workshops (see Figure 6), embedded lectures, and online webinars, the KKM curriculum maps directly to four core ACRL threshold concepts:

1. **Searching as Strategic Exploration (Syntactic Search Construction):** Training students to construct structured queries using Boolean logic (`AND`, `OR`, `NOT`), phrase nesting, wildcard truncation, proximity operators (`W/n`, `PRE/n`), and controlled medical thesauri (MeSH/Emtree).
2. **Authority Is Constructed and Contextual (Evidence-Based Medicine Appraisal):** Guiding students across the clinical evidence pyramid (distinguishing systematic reviews and randomized controlled trials from case reports), verifying journal quartile rankings (CiteScore, SJR, SNIP), and identifying predatory open-access publishers.
3. **Information Has Value (Academic Integrity and Citation Ethics):** Preventing plagiarism, copyright infringement, and data fabrication in compliance with UiTM academic regulations and the Malaysian Copyright Act 1987.
4. **Scholarship as Conversation (Reference Management Automation):** Training students to export RIS and BibTeX metadata directly from subscribed databases into EndNote and Mendeley to generate formatted bibliographies compliant with the American Psychological Association (APA 7th edition) standard (Universiti Teknologi MARA Library, 2026c).

Despite strong alignment with curriculum needs, KKM attendance is frequently driven by ad-hoc lecturer requests or voluntary registration rather than mandatory credit-bearing integration across all six diploma programmes. Embedding KKM modules formally into first-year foundational courses and final-year research methodology syllabi would standardize information literacy outcomes across the student body.

### 2.3 Inter-Library Loan and Document Delivery (ILL/DDS)

Because branch collection budgets and physical shelving at Blok Perpustakaan cannot accommodate every specialized medical treatise or international serial, PTAR Kampus Bertam operates a cooperative Inter-Library Loan and Document Delivery Service (ILL/DDS), known institutionally as Sistem Pembekalan Penerbitan (SPP) (see Figure 7) (Universiti Teknologi MARA Library, 2026c; Universiti Teknologi MARA Pulau Pinang, 2026).

![Figure 7. Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter](figures_ptar_bertam/fig4_ptar_ill_charter.jpg)

*Figure 7. Inter-Library Loan (ILL / SPP) Resource Sharing Banner and Service Charter*

The workflow operates across three distinct resource-sharing tiers:
1. **Intra-UiTM Network:** Seamlessly connecting Kampus Bertam with the main branch at Permatang Pauh, PTAR Puncak Alam's extensive health sciences collections, and PTAR Shah Alam across 34 branch campuses.
2. **National Consortia (PERPUN & u-Pustaka):** The Persidangan Perpustakaan Universiti dan Perpustakaan Negara (PERPUN) network links all Malaysian public university libraries and the National Library of Malaysia (PNM) for reciprocal document delivery (DDS) and inter-library loan (ILL), supplemented by the nationwide u-Pustaka consortium.
3. **Local Bertam Academic Health Cluster:** Situated within 1 kilometer of PTAR Kampus Bertam in Kepala Batas is the Advanced Medical and Dental Institute (*Institut Perubatan dan Pergigian Termaju*, IPPT / AMDI) of Universiti Sains Malaysia (USM), which houses specialized oncology, clinical medicine, and dental research collections. Under the formalized strategic institutional Memorandum of Understanding (MoU) between UiTM and USM, Kampus Bertam students and researchers leverage reciprocal consultation and expedited local document delivery through the USM IPPT Library.

When a researcher requires an out-of-print pharmacognosy monograph or an unsubscribed journal article, they submit standard bibliographic identifiers (DOI, PMID, ISSN, or ISBN) through the SPP workflow. Reference personnel verify holdings, ensure compliance with statutory fair-dealing provisions under the Malaysian Copyright Act 1987, and deliver physical loans or digital PDF reprints within two to four working days. While digital article delivery is rapid, physical monograph transit from Peninsular campuses outside Pulau Pinang remains vulnerable to courier delays, occasionally impacting students working under tight assignment deadlines.

**Table 1**

*Comparative Matrix of Core Reference Services at PTAR Kampus Bertam*

| Service Pillar | Delivery Modality | Target Cohort | Core Methodological Framework | Turnaround / Frequency |
| :--- | :--- | :--- | :--- | :--- |
| **Research Consultation** | In-person counter, Live Chat, WhatsApp | Diploma students, faculty | Katz's taxonomy, RUSA standards, PICO, MeSH | Immediate (counter/chat) to 24 hours |
| **Information Literacy (KKM)** | Computer lab workshops, webinars | Incoming cohorts, FYP students | ACRL Framework, EBM hierarchy, APA 7th, EndNote | Scheduled semester-based modules |
| **Inter-Library Loan (SPP)** | Online requisition portal (SPP / DDS) | Faculty, final-year researchers | Intra-UiTM, PERPUN, USM IPPT MoU, Copyright Act | 2 to 4 working days |

*Note.* Adapted from institutional service charters at PTAR Kampus Bertam (Universiti Teknologi MARA Pulau Pinang, 2026), RUSA behavioral performance standards (American Library Association, 2023), and Katz's (2001) four-tier reference taxonomy.

As synthesized in Table 1, these three service pillars exhibit clear operational differentiation. While Research Consultations provide immediate diagnostic triage for individual clinical queries (American Library Association, 2023; Hernon & McClure, 1987; Katz, 2001), KKM scales instructional outreach to group cohorts (Universiti Teknologi MARA Library, 2026c), and SPP resolves local collection boundaries through national consortium sharing (Universiti Teknologi MARA Pulau Pinang, 2026).

---

## 3.0 INFORMATION REFERENCE SOURCES

In accordance with classical reference theory, the electronic and physical reference collection at PTAR Kampus Bertam is structured across three documentary tiers: *primary sources* containing original empirical research and indigenous scholarship (ScienceDirect peer-reviewed clinical trials and UiTM IR dissertations); *secondary sources* providing value-added indexing, abstracting, and synthesized clinical evidence (Scopus bibliometric records, ClinicalKey point-of-care monographs, and specialized reference stacks); and *tertiary sources* serving as curricular finding aids and assessment banks (EQPS examination archives and Koleksi Akses Terhad reserve texts) (Katz, 2001). Across Subsections 3.1 through 3.3, each source category is critically evaluated against Katz's (2001) six canonical reference evaluation criteria: *authority*, *scope*, *treatment/content*, *arrangement/navigability*, *format*, and *updating/licensing utility*.

### 3.1 Clinical Point-of-Care and Full-Text Biomedical Databases: ClinicalKey and ScienceDirect

Subscribed commercial full-text databases form the empirical core of health sciences reference sources at PTAR Kampus Bertam. Centrally licensed by UiTM, Elsevier's ClinicalKey and ScienceDirect platforms serve as primary biomedical reference repositories for the Faculty of Pharmacy and Faculty of Health Sciences (see Figure 8) (Elsevier, 2024; Universiti Teknologi MARA Library, 2026c). Within this dual framework, ClinicalKey operates as the primary clinical point-of-care reference engine, aggregating medical reference textbooks, drug monographs, clinical practice guidelines, and procedural multimedia, whereas ScienceDirect supplies peer-reviewed primary journal literature spanning pharmacology, toxicology, and allied health (Elsevier, 2024).

![Figure 8. ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources](figures_ptar_bertam/fig5_sciencedirect_interface.png)

*Figure 8. ScienceDirect and ClinicalKey Health Database Interface on PTAR E-Resources*

During reference consultations, staff guide pharmacy students investigating drug-receptor pharmacokinetics and nursing or physiotherapy students designing evidence-based care plans to these curated repositories. Unlike open-web search engines that surface commercial health content of uneven validity, ScienceDirect and ClinicalKey enforce rigorous peer-review selection and offer granular facet limiters (publication year, article type, and subject classification) (Elsevier, 2024). Furthermore, empirical modeling of Malaysian higher education students demonstrates that continuance intention to utilize academic e-books and digital reference collections is strongly governed by *perceived usefulness, confirmation of expectations, and user satisfaction* (Tri-Agif et al., 2016). For PTAR Kampus Bertam, where physical seating is capped at 122 users, high e-book adoption on ClinicalKey and ScienceDirect is essential to support off-campus study.

A critical limitation, however, is that institutional licensing tiers do not cover every specialty title; patrons frequently encounter paywalled articles outside UiTM's subscribed Freedom Collection package or recent embargo periods, requiring reference staff to redirect users to open-access repositories (such as PubMed Central) or initiate SPP document delivery requests.

### 3.2 Multidisciplinary Citation and Bibliometric Index: Scopus

For exhaustive literature scoping, citation tracking, and journal quality verification, PTAR Kampus Bertam provides institutional access to Scopus (Elsevier), a premier abstract and citation database indexing over 25,000 peer-reviewed serials from more than 7,000 international publishers (see Figure 9) (Elsevier, 2024; Universiti Teknologi MARA Library, 2026c).

![Figure 9. Scopus Multidisciplinary Citation and Abstract Database Interface](figures_ptar_bertam/fig6_scopus_interface.png)

*Figure 9. Scopus Multidisciplinary Citation and Abstract Database Interface*

Unlike full-text platforms, Scopus functions as a secondary bibliographic discovery and bibliometric evaluation source. Reference personnel utilize Scopus to instruct diploma researchers and faculty on executing precision searches using field-specific tags (such as `TITLE-ABS-KEY`), proximity operators (`W/n` for within *n* words regardless of order, and `PRE/n` for preceding within *n* words), and citation chaining (forward and backward snowballing from seminal clinical studies). Crucially, Scopus incorporates standardized journal impact metrics—including CiteScore, SCImago Journal Rank (SJR), and Source Normalized Impact per Paper (SNIP)—alongside author *h*-index profiles (Elsevier, 2024). These indicators enable Kampus Bertam researchers to verify journal standing and avoid citing predatory publications.

Because Scopus is an abstract-only secondary index, novices frequently mistake bibliographic metadata records for full-text availability; reference instruction is essential to teach patrons how to trigger UiTM's ANSI/NISO Z39.88 OpenURL link resolver, which cross-references Knowledge Bases And Related Tools (KBART) holdings data to route users seamlessly from Scopus citations to subscribed full-text PDFs.

### 3.3 Institutional Digital Research and Pedagogical Repositories: UiTM IR and EQPS

To complement external commercial databases with localized scholarly output and curricular assessment records, PTAR Kampus Bertam relies on two internal digital reference sources: the UiTM Institutional Repository (UiTM IR, at https://ir.uitm.edu.my/) as its flagship open research repository, supported by the Electronic Question Paper System (EQPS, at https://eqps.uitm.edu.my/) as a specialized assessment archive (see Figure 10) (Universiti Teknologi MARA, 2026; Universiti Teknologi MARA Library, 2026d).

![Figure 10. UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my](figures_ptar_bertam/fig7_uitm_ir_portal.png)

*Figure 10. UiTM Institutional Repository (UiTM IR) Portal Interface at ir.uitm.edu.my*

UiTM IR archives the university's indigenous intellectual output, including postgraduate theses, dissertations, faculty journal preprints, conference proceedings, and research reports across all faculties (Universiti Teknologi MARA, 2026). For Kampus Bertam diploma students, UiTM IR serves as an authoritative primary reference model for local epidemiological data, research methodology formatting, and Malaysian healthcare case studies. Complementing this research archive, EQPS functions as a specialized tertiary pedagogical reference bank containing past-semester final examination papers across all UiTM diploma and degree programmes (Universiti Teknologi MARA Library, 2026d). During examination revision weeks, EQPS represents the single most heavily consulted reference source among Bertam students, allowing learners to analyze historical assessment structures in pharmacology, anatomy, and medical laboratory diagnostics.

These digital repositories are anchored on-site by specialized physical reference collections at Blok Perpustakaan. Specifically, RAK 10 and RAK 11 house non-circulating reference works classified under Library of Congress Class W (General Medicine), Class QV (Pharmacology), and Class WY (Nursing) (see Appendix A, Figure 14). Prescribed core textbooks and syllabus materials are secured within the Koleksi Akses Terhad (Restricted Access Collection) room (see Appendix A, Figure 15), ensuring that high-demand clinical references remain available for continuous in-library consultation.

A recurring limitation of both internal repositories is metadata inconsistency: older deposits in UiTM IR sometimes provide only abstracts or restricted embargoes rather than full theses, while newly revised syllabus codes in EQPS may lack historical paper continuity.

**Table 2**

*Comparative Matrix of Key Reference Sources at PTAR Kampus Bertam*

| Source Title | Documentary Tier | Indexing / Curation Standard | Primary Curricular Utility | Access / Content Limitation |
| :--- | :--- | :--- | :--- | :--- |
| **ClinicalKey & ScienceDirect** | Primary & Secondary full-text databases | Peer-reviewed journals, Emtree thesaurus | Point-of-care guidelines, pharmacokinetics | Subscription package embargoes, paywalls |
| **Scopus (Elsevier)** | Secondary abstract and citation index | CiteScore, SJR, SNIP bibliometrics | Citation chaining, journal quality verification | Metadata only; requires OpenURL link resolver |
| **UiTM IR & EQPS Archives** | Primary & Tertiary institutional repositories | Dublin Core, course-code taxonomy | Local Malaysian clinical research, exam revision | Embargoed full-text theses, syllabus code shifts |

*Note.* Evaluated against Katz's (2001) documentary typology and evaluation criteria, alongside Elsevier (2024) and Universiti Teknologi MARA (2026) technical standards.

As synthesized in Table 2, these three source categories establish a balanced evidentiary ecosystem. ScienceDirect and ClinicalKey supply validated international full-text clinical evidence (Elsevier, 2024), Scopus provides macroscopic citation mapping and journal quality control (Elsevier, 2024), and UiTM IR alongside EQPS anchors student learning in local institutional scholarship and assessment benchmarks (Universiti Teknologi MARA, 2026; Universiti Teknologi MARA Library, 2026d).

---

## 4.0 INFORMATION REFERENCE SYSTEMS

### 4.1 Unified Discovery Layer and ILS Integration: PERMATA Search

The technological backbone of bibliographic retrieval at PTAR Kampus Bertam is PERMATA Search (https://permata.uitm.edu.my/), UiTM Library's cloud-hosted, AI-assisted unified discovery service (see Figure 11) (Universiti Teknologi MARA Library, 2026b). Architecturally, PERMATA Search operates as a centralized discovery layer sitting atop UiTM's Integrated Library System (ILS), institutional repositories, and commercial electronic resource knowledge bases, federating metadata across all 34 UiTM branch libraries into a single search index (Universiti Teknologi MARA Library, 2026b; Universiti Teknologi MARA Pulau Pinang, 2026).

![Figure 11. PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my](figures_ptar_bertam/fig8_permata_search.png)

*Figure 11. PERMATA Search AI-Powered Unified Discovery Portal at permata.uitm.edu.my*

Unlike legacy Online Public Access Catalogs (OPACs) that queried only local MARC21 bibliographic tables, PERMATA Search harvests local catalog records, OAI-PMH institutional repository feeds, and central publisher APIs. It applies natural language processing (NLP) and relevance-ranking algorithms to interpret student search queries and suggest contextually related literature (Universiti Teknologi MARA Library, 2026b). Through real-time API integration with the back-end ILS circulation module, patrons can filter holdings specifically to PTAR Kampus Bertam, verify live shelf status and Library of Congress classification call numbers at Blok Perpustakaan, place holds, renew loans, and export citations in RIS or BibTeX formats (Universiti Teknologi MARA Library, 2026b).

From a technical systems perspective, however, unified web-scale discovery layers present trade-offs for specialized health sciences retrieval. Because PERMATA Search aggregates multidisciplinary records across millions of electronic articles and books, broad keyword searches can generate massive recall with diluted clinical precision, and the interface lacks native hierarchical MeSH tree browsing. Consequently, reference librarians must train health sciences students when to use PERMATA Search for known-item monograph look-ups and cross-disciplinary scoping versus when to query native database interfaces (such as ClinicalKey or PubMed) directly.

### 4.2 Identity Management and Proxy Middleware: EZproxy, SSO, and MyKM

Because pharmacy and health sciences students frequently conduct literature searches from residential hostels or off-campus hospital clinical attachments, PTAR relies on an enterprise Identity and Access Management (IAM) architecture combining URL-rewriting proxy middleware (EZproxy) with federated Single Sign-On (SSO) authentication, surfaced through the MyKM (My Knowledge Management) portal at https://mykm.uitm.edu.my/ and the central library gateway at https://library.uitm.edu.my/ (see Figure 12) (Universiti Teknologi MARA Library, 2026a, 2026c).

![Figure 12. Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat](figures_ptar_bertam/fig9_ptar_main_portal.png)

*Figure 12. Official UiTM Library Web Portal Featuring Central Digital Services and Live Chat*

Technically, this remote access architecture operates through two complementary mechanisms. When an off-campus patron selects a subscribed database link via MyKM, the system authenticates their institutional credentials (`@student.uitm.edu.my` or `@uitm.edu.my`) against UiTM's central Lightweight Directory Access Protocol (LDAP) and Active Directory servers (Universiti Teknologi MARA Library, 2026a). For IP-authenticated publisher platforms, the EZproxy server acts as an intermediary network relay, rewriting target URLs so that external publisher servers recognize the incoming request as originating from UiTM's authorized institutional IP range. Concurrently, for platforms supporting SAML 2.0 federated identity (such as OpenAthens-enabled publishers), the SSO identity provider exchanges encrypted authentication assertions directly with the service provider without exposing personal user data. While this dual middleware provides seamless 24/7 off-campus access, users occasionally encounter broken proxy redirects when accessing direct publisher URLs found via external search engines (such as Google Scholar) unless they have configured institutional library links in their browser settings.

### 4.3 Virtual Reference Management and Usage Analytics: Chat With Librarian and Project COUNTER

Beyond discovery and authentication, PTAR deploys specialized workflow and transaction-management systems that power virtual reference triage, digital interaction delivery, and information analytics across the university network (Universiti Teknologi MARA Library, 2026a, 2026c).

First, the Chat With Librarian platform functions as a synchronous web-socket communication widget embedded across PTAR web properties, routing real-time patron queries to on-duty reference librarians and automatically converting off-hours inquiries into asynchronous helpdesk tickets (Universiti Teknologi MARA Library, 2026a, 2026c). Rather than operating as an isolated counter, the virtual reference desk generates detailed chat transcripts, response-time logs, and question categorization data that enable reference coordinators to analyze peak inquiry hours and frequently queried clinical topics.

Crucially for digital reference and information analytics (IML302), PTAR integrates internal transaction logs with international standardized usage harvesting under the **COUNTER Code of Practice Release 5.1** (Project COUNTER, 2025). Rather than relying on raw web-server hits that inflate usage through double-clicks and web crawlers, PTAR's Electronic Resource Management (ERM) workflow harvests standardized JSON usage reports automatically from publisher platforms via the RESTful **COUNTER API (SUSHI)** protocol. Reference and acquisition librarians analyze four core COUNTER Master Reports—specifically the *Title Master Report (TR)* and *Platform Master Report (PR)*—tracking deduplicated metrics including:
- `Total_Item_Investigations`: Total interactions with an item, including abstract views, citation exports, and link clicks.
- `Unique_Item_Requests`: Deduplicated full-text HTML views or PDF downloads of an individual journal article or report.
- `Unique_Title_Requests`: Deduplicated interactions with a book or monograph, normalizing multi-chapter e-book downloads on ClinicalKey into a single title use.
- `No_License` Access Denials (Turnaways): Empirically quantifying how frequently pharmacy and health sciences patrons attempt to access unsubscribed specialty journals—providing hard data to justify annual subscription renewals, cost-per-use (CPU) calculations, and targeted SPP resource-sharing budgets.

**Table 3**

*Comparative Matrix of Core Reference Systems at PTAR Kampus Bertam*

| System Platform | Core Technical Architecture | Primary System Function | Analytics / Data Output | Technical Bottleneck |
| :--- | :--- | :--- | :--- | :--- |
| **PERMATA Search** | Cloud discovery index, MARC21, REST APIs | Unified catalog and article discovery | Search query logs, hold counts | Lacks native MeSH tree explosion |
| **EZproxy / SSO & MyKM** | URL-rewriting proxy, LDAP, SAML 2.0 | Off-campus authentication and IAM | Session logins, remote proxy logs | Direct external URLs bypass proxy |
| **Chat & Project COUNTER (SUSHI)** | Web-socket chat, RESTful SUSHI protocol | Virtual triage, usage analytics & ERM | COUNTER 5.1 metrics (TR/PR, CPU) | Asynchronous off-hours queuing |

*Note.* Architectural and analytics specifications synthesized from Universiti Teknologi MARA Library (2026a, 2026b, 2026c) and Project COUNTER (2025).

Table 3 illustrates the technical specialization of each system layer. PERMATA Search resolves bibliographic fragmentation through unified cloud indexing (Universiti Teknologi MARA Library, 2026b), EZproxy and MyKM enforce license-compliant remote authentication (Universiti Teknologi MARA Library, 2026a, 2026c), and the Chat With Librarian platform alongside Project COUNTER automates frontline service workflows while generating empirical usage analytics for administrative decision-making (Project COUNTER, 2025; Universiti Teknologi MARA Library, 2026c).

---

## 5.0 CONCLUSION AND STRATEGIC RECOMMENDATIONS

### 5.1 Synthesis of Empirical Findings, Reflection, and Operational Limitations

This investigation demonstrates that Perpustakaan Tun Abdul Razak (PTAR) UiTM Cawangan Pulau Pinang Kampus Bertam operates as an integrated socio-technical knowledge ecosystem purpose-built for allied health sciences and pharmacy education. Rather than functioning in isolation, the library's reference services, sources, and systems operate symbiotically:

- **Reference Services** provide essential human diagnostic mediation, translating ambiguous student clinical inquiries into structured search strategies through consultations, KKM instruction, and SPP document supply.
- **Reference Sources** supply a multi-tiered evidentiary base across primary, secondary, and tertiary tiers, combining peer-reviewed clinical databases (ScienceDirect, ClinicalKey), bibliometric citation indexes (Scopus), and localized institutional repositories (UiTM IR, EQPS), complemented by specialized on-site medical reference collections.
- **Reference Systems** deliver the technical retrieval, authentication, and analytics infrastructure (PERMATA Search, EZproxy/SSO, MyKM, and automated ticketing) required to sustain 24/7 scholarly access across physical and clinical environments.

Reflecting on the overarching role of the Reference Department, PTAR Kampus Bertam demonstrates that reference personnel are indispensable catalysts for student academic success and equitable library accessibility. By bridging the gap between complex biomedical databases and undergraduate information literacy skills—and by extending physical counter advisory into 24/7 cloud-authenticated digital channels—the Reference Unit ensures that diploma students in clinical hospital attachments, laboratory rotations, and campus hostels enjoy uninterrupted, equitable access to validated scholarly evidence.

Simultaneously, critical evaluation identifies three structural constraints at the Bertam branch:
1. **Specialist Staffing Bottlenecks:** Operating under a differentiated model with a single Senior Librarian and Senior Library Assistants serving over a thousand students across six healthcare diploma programmes limits embedded clinical librarianship.
2. **Voluntary User Education Participation:** Despite evidence of low eHealth literacy (Blebil et al., 2022) and high reliance on consumer search engines (Htay et al., 2022), KKM attendance remains largely voluntary.
3. **Discovery Friction in Clinical Searching:** Web-scale discovery tools (PERMATA Search) lack hierarchical MeSH tree browsing, leading to high recall but low precision in clinical scoping.

Quarterly statistical records from the *e-Pocket Statistik Perpustakaan UiTM* show that PTAR Kampus Bertam recorded 818 tracked service/instructional units in Quarter 1 (Q1) of 2024 and increased to 930 units in Quarter 2 (Q2) of 2025, demonstrating active demand that justifies systemic operational upgrades (Universiti Teknologi MARA Library, 2025).

### 5.2 Strategic Recommendations for Health Sciences Reference Excellence

To address these operational gaps and elevate reference performance at PTAR Kampus Bertam, three evidence-driven interventions are recommended:

1. **Curriculum-Embedded KKM Micro-Credentials:** In response to empirical data showing 34.7% low eHealth literacy among Malaysian pharmacy students (Blebil et al., 2022) and 92.0% reliance on general search engines (Htay et al., 2022), PTAR should collaborate with the Deans of the Faculty of Pharmacy and Faculty of Health Sciences to integrate KKM micro-credentials as mandatory, credit-bearing components within first-year foundational courses and final-year research modules.
2. **Formalizing the Bertam Academic Health Library Consortium Corridor:** Leveraging the existing Memorandum of Understanding (MoU) between UiTM and USM, PTAR Kampus Bertam should establish an expedited local document delivery and reciprocal consultation corridor with the USM IPPT (AMDI / PKTAAB) Library (located 1 km away), expanding access to high-cost oncology and biomedical serials while mitigating PTAR's 122-seat capacity limit.
3. **Closing the RUSA Behavioral Gap via AI-Assisted Clinical Triage:** Addressing the chat reference gaps identified in Malaysian academic libraries (Mohd Azmi et al., 2017), PTAR should implement structured PICO-based clinical interview prompt templates within the AskLibrarian / Chat With Librarian interface and deploy browser extension link resolvers (such as LibKey Nomad) to eliminate off-campus proxy bypass errors.

By implementing these evidence-driven enhancements, PTAR Kampus Bertam will further solidify its position as an indispensable catalyst for clinical scholarship, academic integrity, and healthcare workforce readiness within the UiTM system.

---

## REFERENCES

American Library Association. (2023). *Guidelines for behavioral performance of reference and information service providers* (Version 2023). Reference and User Services Association (RUSA). https://www.ala.org/rusa/resources/guidelines/guidelinesbehavioral

Association of College and Research Libraries. (2016). *Framework for information literacy for higher education*. American Library Association. http://www.ala.org/acrl/standards/ilframework

Blebil, A. Q., Dujaili, J. A., Mohammed, A. H., Saghir, S. A. M., Al-Hassany, M., & Teoh, K. W. (2022). Exploring the eHealth literacy and mobile health application utilisation amongst Malaysian pharmacy students. *Journal of Telemedicine and Telecare*, *29*(1), 58–71. https://doi.org/10.1177/1357633x221077869

Bopp, R. E., & Smith, L. C. (Eds.). (2011). *Reference and information services: An introduction* (4th ed.). Libraries Unlimited.

Cassell, K. A., & Hiremath, U. (2023). *Reference and information services: An introduction* (5th ed.). ALA Neal-Schuman.

Elsevier. (2024). *Scopus and ScienceDirect content coverage and research discovery guide*. Elsevier B.V. https://www.elsevier.com/

Hernon, P., & McClure, C. R. (1987). *Unobtrusive testing and library reference services*. Ablex Publishing Corporation.

Htay, M. N. N., Parial, L. L., Tolabing, M. C., Dadaczynski, K., Okan, O., Leung, A. Y. M., & Su, T. T. (2022). Digital health literacy, online information-seeking behaviour, and satisfaction of Covid-19 information among the university students of East and South-East Asia. *PLOS ONE*, *17*(4), e0266276. https://doi.org/10.1371/journal.pone.0266276

Katz, W. A. (2001). *Introduction to reference work: Vol. 1. Basic information services & Vol. 2. Reference services and reference processes* (8th ed.). McGraw-Hill.

Ming, L. C., Hameed, M. A., Lee, D. D., Aow, C. W., Goh, H. P., Hadi, M. A., & Khan, T. M. (2016). Use of medical mobile applications among hospital pharmacists in Malaysia. *Therapeutic Innovation & Regulatory Science*, *50*(4), 419–426. https://doi.org/10.1177/2168479015624732

Mohd Azmi, N. A., Noorhidawati, A., & Yanti Idaya Aspura, M. K. (2017). Librarians' behavioral performance on chat reference service in academic libraries: Perceived importance vs actual practices. *Malaysian Journal of Library & Information Science*, *22*(3), 19–33. https://doi.org/10.22452/mjlis.vol22no3.2

Project COUNTER. (2025). *The COUNTER code of practice for release 5.0.1 / 5.1*. Counter Metrics. https://www.projectcounter.org/

Tri-Agif, I., Noorhidawati, A., & Ghalebandi, S. G. (2016). Continuance intention of using ebook among higher education students. *Malaysian Journal of Library & Information Science*, *21*(1), 19–33. https://doi.org/10.22452/mjlis.vol21no1.2

Universiti Teknologi MARA. (2026). *UiTM Institutional Repository (UiTM IR): Preserving university intellectual assets*. https://ir.uitm.edu.my/

Universiti Teknologi MARA Library. (2025). *e-Pocket statistik Perpustakaan UiTM (Suku Pertama 2024 – Suku Kedua 2025)*. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/

Universiti Teknologi MARA Library. (2026a). *About PTAR: History, campus libraries, and operational profile*. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/

Universiti Teknologi MARA Library. (2026b). *PERMATA Search: Next-generation discovery platform user manual*. Perpustakaan Tun Abdul Razak. https://permata.uitm.edu.my/

Universiti Teknologi MARA Library. (2026c). *Research support, reference services, and user education guide*. Perpustakaan Tun Abdul Razak. https://library.uitm.edu.my/

Universiti Teknologi MARA Library. (2026d). *Electronic Question Paper System (EQPS) portal user guide*. Perpustakaan Tun Abdul Razak. https://eqps.uitm.edu.my/

Universiti Teknologi MARA Pulau Pinang. (2026). *Perpustakaan Tun Abdul Razak (PTAR) Kampus Bertam: Profil perpustakaan dan direktori perkhidmatan*. https://penang.uitm.edu.my/bertam/index.php/ptar

Wan Dollah, W. A. K., & Singh, D. (2010). Determining the effectiveness of digital reference services in Malaysian academic libraries. *The Reference Librarian*, *51*(4), 329–354. https://doi.org/10.1080/02763877.2010.501432

Wong, M. A., & Saunders, L. (Eds.). (2020). *Reference and information services: An introduction* (6th ed.). Libraries Unlimited.

---

## APPENDIX A: EMPIRICAL PHOTOGRAPHIC ARCHIVE OF PTAR KAMPUS BERTAM REFERENCE INFRASTRUCTURE

This appendix documents the physical, spatial, and technical reference environment of Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA Cawangan Pulau Pinang Kampus Bertam, through on-site empirical field photography conducted at Blok Perpustakaan. The plates substantiate the operational realities discussed across Sections 1.0 through 4.0 of this report.

![Figure 13. Visitor Registration Terminal Kiosk (Left) and RFID Electronic Security Exit Detection Gates (Right)](figures_ptar_bertam/fig13_entrance_security_gates.jpg)

*Figure 13. Visitor Registration Terminal Kiosk (Left) and RFID Electronic Security Exit Detection Gates (Right)*

![Figure 14. Health Sciences Reference Collection Signboard for RAK 10 (Left) and Reference Area Stacks (Right)](figures_ptar_bertam/fig14_reference_stacks_signboard.jpg)

*Figure 14. Health Sciences Reference Collection Signboard for RAK 10 (Left) and Reference Area Stacks (Right)*

![Figure 15. Koleksi Akses Terhad (Restricted Syllabus Reserve Room) (Left) and Periodicals / Bound Serials Reading Section (Right)](figures_ptar_bertam/fig15_restricted_reserve_periodicals.jpg)

*Figure 15. Koleksi Akses Terhad (Restricted Syllabus Reserve Room) (Left) and Periodicals / Bound Serials Reading Section (Right)*

![Figure 16. Collaborative Research Consultation Room (Bilik Diskusi 1 Al-Razi) (Left) and Individual Quiet Study Carrels (Right)](figures_ptar_bertam/fig16_discussion_room_carrels.jpg)

*Figure 16. Collaborative Research Consultation Room (Bilik Diskusi 1 Al-Razi) (Left) and Individual Quiet Study Carrels (Right)*
"""
    return md_content

def main():
    print("Building IML302-IND-MAIN.html using html-content-processor...")
    body_html = build_html_body()

    # Load Jinja template from html-content-processor
    tmpl_dir = HTML_PROCESSOR_SRC / "html_processor" / "templates"
    env = Environment(loader=FileSystemLoader(str(tmpl_dir)), autoescape=False)
    template = env.get_template("document.html.j2")

    full_html = template.render(
        body_html=body_html,
        document_title="IML302-IND-MAIN: Critical Analysis of PTAR Kampus Bertam Reference Services, Sources & Systems"
    )

    out_file = BASE_DIR / "IML302-IND-MAIN.html"
    out_file.write_text(full_html, encoding="utf-8")
    print(f"Saved: {out_file} ({out_file.stat().st_size} bytes)")

    # Also save a copy at workspace root for direct top-level access
    root_file = Path(r"d:\GitHub\uitm-course\IML302\IML302-IND-MAIN.html")
    root_file.write_text(full_html, encoding="utf-8")
    print(f"Saved root copy: {root_file} ({root_file.stat().st_size} bytes)")

    # Save Markdown version
    md_file = BASE_DIR / "IML302-IND-MAIN.md"
    md_content = build_markdown()
    md_file.write_text(md_content, encoding="utf-8")
    print(f"Saved Markdown baseline: {md_file} ({md_file.stat().st_size} bytes)")

    # Run CreateNewValidator
    print("\nRunning CreateNewValidator from html-content-processor...")
    validator = CreateNewValidator(UITMDiplomaAssignmentProfile())
    val_items = validator.validate(out_file)

    all_passed = True
    for item in val_items:
        status_str = str(item.status).replace("ValidationStatus.", "")
        print(f"[{status_str}] {item.rule_id}: {item.details}")
        if status_str == "FAIL":
            all_passed = False

    if all_passed:
        print("\nSUCCESS: All validation checks PASSED or PARTIAL without failures!")
    else:
        print("\nWARNING: Some validation checks FAILED. Please review.")

if __name__ == "__main__":
    main()
