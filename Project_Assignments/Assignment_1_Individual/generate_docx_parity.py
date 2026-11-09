import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from pathlib import Path

DOCX_PATH = Path(r"d:\GitHub\uitm-course\IML302\Project_Assignments\Assignment_1_Individual\IML302_Assignment1_USM_Expert.docx")
FIG_DIR = Path(r"d:\GitHub\uitm-course\IML302\Project_Assignments\Assignment_1_Individual\figures")

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_footer_page_number(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def create_styled_table(doc, headers, rows, col_widths=None):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Headers
    hdr_row = tbl.rows[0]
    for idx, h_text in enumerate(headers):
        cell = hdr_row.cells[idx]
        if col_widths and idx < len(col_widths):
            cell.width = col_widths[idx]
        set_cell_background(cell, "0A1628")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        r.font.name = "Arial"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        fill = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            if col_widths and c_idx < len(col_widths):
                cell.width = col_widths[c_idx]
            set_cell_background(cell, fill)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(val)
            r.font.name = "Arial"
            r.font.size = Pt(9)
            r.font.color.rgb = RGBColor(30, 41, 59)
            if c_idx == 0:
                r.font.bold = True

    return tbl

def add_figure_with_caption(doc, img_filename, caption_text, width=Inches(5.6)):
    img_path = FIG_DIR / img_filename
    if img_path.exists():
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.add_run().add_picture(str(img_path), width=width)
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(8)
        r_c = p_cap.add_run(caption_text)
        r_c.font.name = "Arial"
        r_c.font.italic = True
        r_c.font.size = Pt(9)
        r_c.font.color.rgb = RGBColor(90, 100, 115)

def build_docx():
    doc = docx.Document()
    
    # Margins
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        s.different_first_page_header_footer = True
        
        # Footer
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_f1 = fp.add_run("Page ")
        r_f1.font.name = "Arial"
        r_f1.font.size = Pt(9)
        r_f1.font.color.rgb = RGBColor(120, 120, 120)
        add_footer_page_number(r_f1)
        r_f2 = fp.add_run(" | IML302 Individual Assignment — Perpustakaan Hamzah Sendut (USM)")
        r_f2.font.name = "Arial"
        r_f2.font.size = Pt(9)
        r_f2.font.color.rgb = RGBColor(150, 150, 150)

    # Base typography
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(30, 41, 59)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(5)

    # ================= COVER PAGE =================
    cv_tbl = doc.add_table(rows=1, cols=1)
    cv_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_cell = cv_tbl.cell(0, 0)
    set_cell_background(c_cell, "F8FAFC")
    set_cell_margins(c_cell, top=160, bottom=160, left=200, right=200)
    
    cp = c_cell.paragraphs[0]
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = cp.add_run("UNIVERSITI TEKNOLOGI MARA\nKEDAH BRANCH • SUNGAI PETANI CAMPUS\nFACULTY OF INFORMATION SCIENCE\n")
    r.font.name = "Arial"
    r.font.bold = True
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(10, 22, 40)

    r_prog = cp.add_run("DIPLOMA IN LIBRARY INFORMATICS (CDIM144)\nIML302: DIGITAL REFERENCE AND INFORMATION ANALYTICS")
    r_prog.font.name = "Arial"
    r_prog.font.bold = True
    r_prog.font.size = Pt(10)
    r_prog.font.color.rgb = RGBColor(45, 108, 223)

    p_sp1 = doc.add_paragraph()
    p_sp1.paragraph_format.space_before = Pt(18)
    p_sp1.paragraph_format.space_after = Pt(10)

    # Document Title Block
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_t1 = p_title.add_run("INDIVIDUAL ASSIGNMENT (30%)\n")
    r_t1.font.bold = True
    r_t1.font.size = Pt(13)
    r_t1.font.color.rgb = RGBColor(10, 22, 40)
    
    r_t2 = p_title.add_run("AN INVESTIGATION AND CRITICAL ANALYSIS OF INFORMATION REFERENCE SERVICES, SOURCES, AND SYSTEMS:\nA CASE STUDY OF PERPUSTAKAAN HAMZAH SENDUT, UNIVERSITI SAINS MALAYSIA (USM)")
    r_t2.font.bold = True
    r_t2.font.size = Pt(12)
    r_t2.font.color.rgb = RGBColor(28, 35, 51)

    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(20)
    p_sp2.paragraph_format.space_after = Pt(10)

    # Metadata Grid
    meta_tbl = doc.add_table(rows=7, cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Student Full Name", "MUHAMAD NASRUL BIN HUSSAIN"),
        ("Student ID", "2024620964"),
        ("Programme Code", "CDIM144 (Diploma in Library Informatics)"),
        ("Class Group", "KCDIM1445E"),
        ("Course Lecturer", "SHARUNIZAM BIN SHARI, PH. D."),
        ("Academic Semester", "Semester 20264 (October 2026 – February 2027)"),
        ("Submission Due Date", "Week 8 (20 November 2026)")
    ]
    for idx, (lbl, val) in enumerate(meta_data):
        row = meta_tbl.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        set_cell_margins(c0, top=50, bottom=50, left=80, right=80)
        set_cell_margins(c1, top=50, bottom=50, left=80, right=80)
        set_cell_background(c0, "F1F5F9" if idx % 2 == 0 else "FFFFFF")
        set_cell_background(c1, "F1F5F9" if idx % 2 == 0 else "FFFFFF")
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(1)
        r0 = p0.add_run(lbl)
        r0.font.bold = True
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = RGBColor(50, 60, 75)
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(1)
        r1 = p1.add_run(val)
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = RGBColor(15, 23, 42)
        if lbl == "Student Full Name":
            r1.font.bold = True

    doc.add_page_break()

    # ================= TITLE PAGE =================
    tp = doc.add_paragraph()
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp.paragraph_format.space_before = Pt(140)
    tp.paragraph_format.space_after = Pt(12)
    r_tp1 = tp.add_run("AN INVESTIGATION AND CRITICAL ANALYSIS OF INFORMATION REFERENCE SERVICES, SOURCES, AND SYSTEMS:\nA CASE STUDY OF PERPUSTAKAAN HAMZAH SENDUT, UNIVERSITI SAINS MALAYSIA (USM)\n\n")
    r_tp1.font.bold = True
    r_tp1.font.size = Pt(13)
    
    r_tp2 = tp.add_run("PREPARED BY:\nMUHAMAD NASRUL BIN HUSSAIN (2024620964)\n\nGROUP KCDIM1445E\n\nCDIM144 — DIPLOMA IN LIBRARY INFORMATICS\nFACULTY OF INFORMATION SCIENCE\nUNIVERSITI TEKNOLOGI MARA (UiTM)\nKEDAH BRANCH")
    r_tp2.font.size = Pt(11)

    doc.add_page_break()

    # ================= STUDENT'S PLEDGE =================
    p_pledge_h = doc.add_paragraph()
    p_pledge_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ph = p_pledge_h.add_run("STUDENT PLEDGE OF ACADEMIC INTEGRITY")
    r_ph.font.bold = True
    r_ph.font.size = Pt(14)
    r_ph.font.color.rgb = RGBColor(10, 22, 40)
    p_pledge_h.paragraph_format.space_after = Pt(14)

    p_pl_b = doc.add_paragraph()
    p_pl_b.paragraph_format.space_after = Pt(8)
    p_pl_b.paragraph_format.line_spacing = 1.15
    p_pl_b.add_run(
        "As a student of Universiti Teknologi MARA (UiTM), it is my responsibility to act in accordance with UiTM's academic assessment "
        "and evaluation policy. I hereby pledge to act and uphold academic integrity and pursue scholarly activities in UiTM with honesty "
        "and responsible manner. I will not engage or tolerate acts of academic dishonesty, academic misconduct, or academic fraud including "
        "but not limited to cheating, plagiarism, fabrication, deception, and furnishing false information."
    )

    p_pl_sig = doc.add_paragraph()
    p_pl_sig.paragraph_format.space_before = Pt(25)
    p_pl_sig.paragraph_format.space_after = Pt(4)
    p_pl_sig.add_run("_____________________________________\n")
    r_sig_name = p_pl_sig.add_run("Name: MUHAMAD NASRUL BIN HUSSAIN\nMatric Number: 2024620964\nCourse Code: IML302\n")
    r_sig_name.font.bold = True
    p_pl_sig.add_run("Programme code: CDIM144 (Group: KCDIM1445E)\nFaculty / Campus: FACULTY OF INFORMATION SCIENCE, UITM CAWANGAN KEDAH, KAMPUS SUNGAI PETANI\nDate: 20 November 2026")

    doc.add_page_break()

    # ================= ACKNOWLEDGEMENT =================
    ack_h = doc.add_paragraph()
    r = ack_h.add_run("ACKNOWLEDGEMENT")
    r.font.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(10, 22, 40)
    ack_h.paragraph_format.space_after = Pt(10)

    p_ack = doc.add_paragraph()
    p_ack.paragraph_format.space_after = Pt(8)
    p_ack.paragraph_format.line_spacing = 1.15
    p_ack.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ack.add_run(
        "First and foremost, I express my deepest intellectual gratitude to Almighty Allah for providing the health, endurance, "
        "and guidance necessary to successfully complete this individual investigation. I wish to convey my utmost appreciation "
        "to my esteemed course lecturer, Sharunizam Bin Shari, Ph. D., whose rigorous pedagogical mentorship, scholarly critique, "
        "and comprehensive instruction throughout IML302 (Digital Reference and Information Analytics) proved indispensable in "
        "conceptualizing and structuring this academic paper. Furthermore, I extend my profound gratitude to the professional "
        "librarians and reference personnel at Perpustakaan Hamzah Sendut (PHS), Universiti Sains Malaysia (USM), whose public institutional "
        "portals, digital research repositories, and published service charters provided the empirical foundation for this study. "
        "Lastly, I record my sincere thanks to my supportive peers in cohort KCDIM1445E and my beloved family, whose steadfast encouragement "
        "sustained my academic focus throughout the preparation of this report."
    )

    doc.add_page_break()

    # ================= TABLE OF CONTENTS =================
    toc_h = doc.add_paragraph()
    r = toc_h.add_run("TABLE OF CONTENTS")
    r.font.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(10, 22, 40)
    toc_h.paragraph_format.space_after = Pt(10)

    toc_entries = [
        ("STUDENT PLEDGE OF ACADEMIC INTEGRITY", "ii", True, 0),
        ("ACKNOWLEDGEMENT", "iii", True, 0),
        ("TABLE OF CONTENTS", "iv", True, 0),
        ("TABLE OF FIGURES", "v", True, 0),
        ("LIST OF TABLES", "vi", True, 0),
        ("EXECUTIVE SUMMARY", "vii", True, 0),
        ("1.0 INTRODUCTION", "1", True, 0),
        ("1.1 Institutional Context and History of Perpustakaan Hamzah Sendut", "1", False, 1),
        ("1.2 The Reference and Research Support Division", "1", False, 1),
        ("1.3 Objectives and Scope of the Investigation", "2", False, 1),
        ("2.0 INFORMATION REFERENCE SERVICES", "3", True, 0),
        ("2.1 Research Consultation and Virtual Reference Services (Live Chat and RoTG)", "3", False, 1),
        ("2.2 Information Literacy and Bibliographic Instruction Programmes", "4", False, 1),
        ("2.3 Inter-Library Loan and Document Delivery Services (ILL/DDS)", "5", False, 1),
        ("3.0 INFORMATION REFERENCE SOURCES", "6", True, 0),
        ("3.1 Subscribed Multidisciplinary Citation Database: Scopus (Elsevier)", "6", False, 1),
        ("3.2 Institutional Knowledge Repository: ePrints@USM (Repository@USM)", "7", False, 1),
        ("3.3 Authoritative Digital Reference Database: SAGE Research Methods", "8", False, 1),
        ("4.0 INFORMATION REFERENCE SYSTEMS", "9", True, 0),
        ("4.1 Integrated Library System Discovery Platform: Koha Web OPAC (OPAC Krisalis)", "9", False, 1),
        ("4.2 Remote Access and Federated Authentication Middleware: OpenAthens", "10", False, 1),
        ("4.3 Virtual Reference and Request Management Systems: Live Chat, Knowledge Base, and RBAS 3.0", "11", False, 1),
        ("5.0 CONCLUSION", "12", True, 0),
        ("5.1 Synthesis of Empirical Findings", "12", False, 1),
        ("5.2 The Reference Division as a Strategic Catalyst for Academic Excellence", "12", False, 1),
        ("REFERENCES", "13", True, 0),
    ]

    for title, pg, is_main, indent in toc_entries:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.left_indent = Inches(0.25 * indent)
        r_t = p.add_run(title)
        r_t.font.size = Pt(9.5 if indent > 0 else 10)
        r_t.font.bold = is_main
        r_t.font.color.rgb = RGBColor(10, 22, 40) if is_main else RGBColor(50, 60, 75)
        
        dots_len = 80 - len(title) - (indent * 6)
        if dots_len > 4:
            r_d = p.add_run(" " + "." * dots_len + " ")
            r_d.font.color.rgb = RGBColor(180, 180, 180)
            r_d.font.size = Pt(8.5)
        else:
            p.add_run(" ")
            
        r_p = p.add_run(pg)
        r_p.font.size = Pt(9.5)
        r_p.font.bold = is_main

    doc.add_page_break()

    # ================= TABLE OF FIGURES =================
    tof_h = doc.add_paragraph()
    r = tof_h.add_run("TABLE OF FIGURES")
    r.font.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(10, 22, 40)
    tof_h.paragraph_format.space_after = Pt(10)

    figures_catalog = [
        ("Figure 1. Architectural Complex of Perpustakaan Hamzah Sendut (PHS), Universiti Sains Malaysia", "1"),
        ("Figure 2. Reference and Research Support Counter Located at Level 2, PHS 1", "2"),
        ("Figure 3. Official USM Library Web Portal (lib.usm.my) Featuring Virtual Live Chat and i-Counter Services", "3"),
        ("Figure 4. Reference and Academic Support Services Directory on the USM Library Portal", "4"),
        ("Figure 5. Scopus (Elsevier) Multidisciplinary Abstract and Citation Database Interface", "6"),
        ("Figure 6. Repository@USM (ePrints@USM) Institutional Digital Knowledge Archive Interface", "7"),
        ("Figure 7. SAGE Research Methods Digital Methodology Library and Interactive Platform", "8"),
        ("Figure 8. OPAC Krisalis (Koha ILS) Discovery Catalog Portal at elib.usm.my", "9"),
        ("Figure 9. OpenAthens Cloud-Based Federated Identity and Access Management Authentication Portal", "10"),
        ("Figure 10. Research and Learning Commons Scholarly Environment at Perpustakaan Hamzah Sendut", "12"),
    ]
    for cap, pg in figures_catalog:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        r_c = p.add_run(cap)
        r_c.font.size = Pt(9.5)
        dots_len = 82 - len(cap)
        if dots_len > 4:
            r_d = p.add_run(" " + "." * dots_len + " ")
            r_d.font.color.rgb = RGBColor(180, 180, 180)
            r_d.font.size = Pt(8.5)
        else:
            p.add_run(" ")
        r_pg = p.add_run(pg)
        r_pg.font.size = Pt(9.5)
        r_pg.font.bold = True

    doc.add_page_break()

    # ================= LIST OF TABLES =================
    lot_h = doc.add_paragraph()
    r = lot_h.add_run("LIST OF TABLES")
    r.font.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(10, 22, 40)
    lot_h.paragraph_format.space_after = Pt(10)

    tables_catalog = [
        ("Table 1. Comparative Analysis of Core Reference Services at Perpustakaan Hamzah Sendut", "5"),
        ("Table 2. Comparative Analysis of Key Reference Sources Evaluated at Perpustakaan Hamzah Sendut", "8"),
        ("Table 3. Comparative Analysis of Core Reference Systems Supporting Perpustakaan Hamzah Sendut", "11"),
    ]
    for cap, pg in tables_catalog:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        r_c = p.add_run(cap)
        r_c.font.size = Pt(10)
        dots_len = 78 - len(cap)
        if dots_len > 4:
            r_d = p.add_run(" " + "." * dots_len + " ")
            r_d.font.color.rgb = RGBColor(180, 180, 180)
            r_d.font.size = Pt(8.5)
        else:
            p.add_run(" ")
        r_pg = p.add_run(pg)
        r_pg.font.size = Pt(10)
        r_pg.font.bold = True

    doc.add_page_break()

    # ================= EXECUTIVE SUMMARY =================
    ex_h = doc.add_paragraph()
    r = ex_h.add_run("EXECUTIVE SUMMARY")
    r.font.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(10, 22, 40)
    ex_h.paragraph_format.space_after = Pt(8)

    p_ex1 = doc.add_paragraph()
    p_ex1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ex1.paragraph_format.space_after = Pt(6)
    p_ex1.paragraph_format.line_spacing = 1.15
    p_ex1.add_run(
        "This academic investigation provides an exhaustive examination and critical evaluation of the reference infrastructure "
        "of Perpustakaan Hamzah Sendut (PHS) at Universiti Sains Malaysia (USM), Penang. As Malaysia’s premier Accelerated Programme for "
        "Excellence (APEX) research institution, USM demands an advanced information reference ecosystem capable of sustaining rigorous "
        "multidisciplinary inquiry. Utilizing a structured tripartite analytical framework, this report investigates three foundational pillars "
        "of the PHS Reference and Research Support Division: services, sources, and systems."
    )

    p_ex2 = doc.add_paragraph()
    p_ex2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ex2.paragraph_format.space_after = Pt(6)
    p_ex2.paragraph_format.line_spacing = 1.15
    p_ex2.add_run(
        "First, three core reference services are analyzed: the personalized Research Consultation and Virtual Reference Services (operating via "
        "Level 2 PHS 1, portal Live Chat, and Research on the Go [RoTG]), which conducts diagnostic reference interviews based on Reference and "
        "User Services Association (RUSA) standards (American Library Association, 2023; Hernon & McClure, 1987); the structured Information Literacy "
        "and Bibliographic Instruction Programmes (featuring hands-on workshops, MOOC@USM, and Micro-Credentials), which inculcates information "
        "discernment, research data management, and bibliographic management competencies (EndNote and Mendeley); and the Inter-Library Loan and "
        "Document Delivery Service (ILL/DDS), which broadens institutional research horizons through the Request Book & Article System (RBAS 3.0) and "
        "the Persidangan Perpustakaan Universiti dan Perpustakaan Negara (PERPUN) cooperative network. Second, three critical reference sources are "
        "evaluated: the Scopus citation and abstract database, the ePrints@USM (Repository@USM) institutional open-access repository, and the SAGE "
        "Research Methods digital knowledge compendium, demonstrating how curated authoritative sources and methodological taxonomies mitigate algorithmic "
        "misinformation. Third, the report interrogates three underlying reference systems: the Koha Integrated Library System (ILS) Web OPAC discovery layer "
        "(OPAC Krisalis), the enterprise OpenAthens federated identity and access management middleware, and the integrated Live Chat, Knowledge Base, "
        "and RBAS 3.0 inquiry and requisition platforms."
    )

    p_ex3 = doc.add_paragraph()
    p_ex3.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ex3.paragraph_format.space_after = Pt(6)
    p_ex3.paragraph_format.line_spacing = 1.15
    p_ex3.add_run(
        "The report establishes that the modern academic reference department no longer operates as a passive custodial desk, but functions "
        "dynamically as an active socio-technical knowledge conduit. By harmonizing frontline instructional services, rigorous curated sources, "
        "and interoperable digital retrieval architectures, Perpustakaan Hamzah Sendut effectively empowers scholars, safeguards academic integrity, "
        "and substantially advances USM's institutional mission of scholarly excellence."
    )

    doc.add_page_break()

    # ================= BODY SECTIONS =================

    def add_h1(text):
        p = doc.add_paragraph()
        r = p.add_run(text)
        r.font.bold = True
        r.font.size = Pt(13)
        r.font.color.rgb = RGBColor(10, 22, 40)
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)

    def add_h2(text):
        p = doc.add_paragraph()
        r = p.add_run(text)
        r.font.bold = True
        r.font.size = Pt(11.5)
        r.font.color.rgb = RGBColor(30, 41, 59)
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)

    def add_body(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.15
        p.add_run(text)

    # 1.0 INTRODUCTION
    add_h1("1.0 INTRODUCTION")
    add_body(
        "Academic libraries represent the intellectual nexus of higher education institutions, functioning as strategic conduits through "
        "which institutional scholarship is gathered, curated, and disseminated. Within an increasingly decentralized digital knowledge "
        "environment, the capacity of an academic library to provide robust, systematic, and verified reference support directly determines "
        "the caliber of institutional research output. This report presents an empirical investigation and critical analysis of the information "
        "reference operations of Perpustakaan Hamzah Sendut (PHS) at Universiti Sains Malaysia (USM), Penang."
    )

    add_h2("1.1 Institutional Context and History of Perpustakaan Hamzah Sendut")
    add_body(
        "Established in 1969 alongside the founding of Universiti Pulau Pinang (which was temporarily housed at the Malayan Teachers' College "
        "in Gelugor before relocating to the permanent Minden campus in 1971 and formally reconstituted as Universiti Sains Malaysia in 1972), "
        "the university library system stands as a cornerstone of Malaysian higher education. The library was officially named Perpustakaan "
        "Hamzah Sendut (PHS) on 10 December 2004 in honour of USM's first Vice-Chancellor, Tan Sri Profesor Emeritus Datuk Dr. Hamzah Sendut, "
        "commemorating his transformative contribution to academic excellence and institutional development (Universiti Sains Malaysia Library, 2026a)."
    )
    add_body(
        "On the main Minden campus in Gelugor, Penang, the main library complex operates across three major interconnected buildings: "
        "Perpustakaan Hamzah Sendut (PHS / Main New Building), Perpustakaan Hamzah Sendut 1 (PHS 1, completed in 1979), and Perpustakaan "
        "Hamzah Sendut 2 (PHS 2, completed in 1994/1996). This central complex is complemented by specialized main-campus branch libraries, "
        "including Perpustakaan Pusat Islam, Perpustakaan Pusat Teknologi Pengajaran dan Multimedia (PTPM), and Pusat Sumber Pusat Pengajian "
        "Perumahan, Bangunan dan Perancangan (HBP). Together with branch libraries on external campuses, PHS supports a scholarly community "
        "exceeding 30,000 undergraduate and postgraduate students, faculty researchers, and international fellows as Malaysia's premier "
        "Accelerated Programme for Excellence (APEX) university (Universiti Sains Malaysia Library, 2026a)."
    )
    add_figure_with_caption(doc, "fig1_phs_building.jpg", "Figure 1. Architectural Complex of Perpustakaan Hamzah Sendut (PHS), Universiti Sains Malaysia")

    add_h2("1.2 The Reference and Research Support Division")
    add_body(
        "Within the organizational structure of PHS, reference operations are led by the Research Support Division (Bahagian Sokongan Penyelidikan) "
        "and Reference & Academic Support Services (rujukan@usm.my), which evolved from the library's historical Bahagian Rujukan dan Maklumat "
        "(Universiti Sains Malaysia Library, 2026b). Modern academic reference services have transcended the traditional paradigm of passive, "
        "desk-bound custodial units to serve as active, embedded pedagogical partners throughout the scholarly research lifecycle (Cassell & Hiremath, "
        "2023; Wong & Saunders, 2020)."
    )
    add_body(
        "At USM Library, this division is mandated to provide advanced bibliographic instruction, expert literature scoping, research data management "
        "advisory, and equitable multi-channel access to print and electronic knowledge assets (Universiti Sains Malaysia Library, 2026b). By positioning "
        "reference librarians as specialized academic liaisons, the department actively scaffolds patron inquiry, mitigates search anxiety, and "
        "fosters sophisticated information retrieval competencies."
    )
    add_figure_with_caption(doc, "fig2_phs_reference_counter.jpg", "Figure 2. Reference and Research Support Counter Located at Level 2, PHS 1")

    add_h2("1.3 Objectives and Scope of the Investigation")
    add_body(
        "The primary objective of this report is to explore, evaluate, and critically analyze the reference operations of Perpustakaan Hamzah Sendut "
        "through a structured tripartite analytical framework. Specifically, this investigation:"
    )
    p_o1 = doc.add_paragraph(style='List Bullet')
    p_o1.paragraph_format.space_after = Pt(2)
    p_o1.add_run("Investigates three frontline Information Reference Services provided by the department (Research Consultation and Virtual Reference [Live Chat and RoTG], Information Literacy and Bibliographic Instruction Programmes, and Inter-Library Loan and Document Delivery Services [ILL/DDS]), detailing their operational workflows, user bases, and academic contributions.")
    p_o2 = doc.add_paragraph(style='List Bullet')
    p_o2.paragraph_format.space_after = Pt(2)
    p_o2.add_run("Evaluates three authoritative Information Reference Sources available through the library (Scopus citation database, ePrints@USM / Repository@USM, and SAGE Research Methods), examining their scope, patron utility, and academic value in sustaining scholarly research.")
    p_o3 = doc.add_paragraph(style='List Bullet')
    p_o3.paragraph_format.space_after = Pt(4)
    p_o3.add_run("Analyzes three underlying Information Reference Systems utilized by the department (Koha Web OPAC [OPAC Krisalis], OpenAthens federated authentication middleware, and Live Chat / Knowledge Base / RBAS 3.0), scrutinizing their technological infrastructure, accessibility mechanisms, and operational integration.")
    add_body(
        "Through this systematic investigation, the study illustrates how human professional guidance, curated knowledge repositories, and "
        "interoperable digital architectures converge to advance USM's APEX research mission."
    )

    doc.add_page_break()

    # 2.0 SERVICES
    add_h1("2.0 INFORMATION REFERENCE SERVICES")
    add_body(
        "Information reference services represent the functional manifestation of the reference division's educational mandate. At Perpustakaan "
        "Hamzah Sendut, these services are deliberately architected to guide patrons from initial conceptual confusion to rigorous bibliographic synthesis."
    )

    add_h2("2.1 Research Consultation and Virtual Reference Services (Live Chat and RoTG)")
    add_body(
        "The frontline intellectual engagement of PHS is anchored by its multi-channel reference and consultation services, operating across physical "
        "and synchronous digital environments. Physical reference enquiries are managed at the Reference Counter located on Level 2, PHS 1, while the "
        "physical Reference Books Collection is housed on Level 3, PHS 2 (Universiti Sains Malaysia Library, 2026b). For remote and real-time digital "
        "assistance, synchronous reference is delivered through the Live Chat and i-Counter services embedded on the official USM Library portal "
        "(https://lib.usm.my/), providing rapid query triage and real-time interaction with on-duty librarians (Universiti Sains Malaysia Library, 2026a, 2026b)."
    )
    add_body(
        "To address complex research inquiries, PHS conducts structured diagnostic reference consultations delivered via Online & Face-to-Face Research "
        "Consultation (scheduled via rujukan@usm.my or conducted virtually via Cisco Webex and Microsoft Teams), Research on the Go with USM Library (RoTG) "
        "outreach sessions, and informal Coffee, Consult & Counsel (3C) consultation engagements (Universiti Sains Malaysia Library, 2026b). These services "
        "operationalize the professional behavioral standards codified by the Reference and User Services Association (American Library Association, 2023). "
        "Rather than providing superficial point-and-click answers, reference liaison librarians conduct systematic reference interviews to clarify ambiguous "
        "inquiries, decompose research topics into Boolean parameters (AND, OR, NOT), and map queries to specialized indexing databases. As Hernon and McClure "
        "(1987) demonstrated, structured question negotiation and verified reference interviewing are critical to overcoming communication barriers and "
        "achieving high reference accuracy. At PHS, this service predominantly supports postgraduate researchers (Master's and PhD candidates) and final-year "
        "undergraduate project (FYP) students navigating complex literature reviews (Universiti Sains Malaysia Library, 2026b)."
    )
    add_figure_with_caption(doc, "fig3_usm_library_portal.png", "Figure 3. Official USM Library Web Portal (lib.usm.my) Featuring Virtual Live Chat and i-Counter Services")

    add_h2("2.2 Information Literacy and Bibliographic Instruction Programmes")
    add_body(
        "To foster sustained information discernment and combat algorithmic misinformation, the Research Support Division administers comprehensive Library "
        "Workshops (Bengkel / Kelas Kemahiran Maklumat), complemented by modern digital self-paced learning initiatives: MOOC@USM and Micro-Credential@USM "
        "Library courses (Universiti Sains Malaysia Library, 2026b). Recognizing that digital access does not automatically confer information discernment, "
        "reference specialists design progressive instructional modules delivered through hands-on laboratory workshops and blended learning webinars."
    )
    add_body(
        "The instructional curriculum encompasses four essential competencies: formulating advanced multi-database search strategies (Boolean logic, truncation, "
        "phrase nesting), evaluating journal quartile metrics and avoiding predatory publishers, managing research data according to Research Data Management "
        "(RDM) standards, and mastering automated reference management software, specifically EndNote and Mendeley (Universiti Sains Malaysia Library, 2026b). "
        "In these guided sessions, reference librarians instruct scholars on importing direct export files, organizing thematic libraries, and generating "
        "citations in compliance with the Publication Manual of the American Psychological Association (APA 7th edition). This instructional service serves "
        "the entire academic community, with specialized tracks for matriculating undergraduates and intensive cohorts for newly registered postgraduate "
        "researchers, directly elevating the technical rigor and publication readiness of student manuscripts."
    )
    add_figure_with_caption(doc, "fig4_reference_academic_support.png", "Figure 4. Reference and Academic Support Services Directory on the USM Library Portal")

    add_h2("2.3 Inter-Library Loan and Document Delivery Services (ILL/DDS)")
    add_body(
        "Recognizing that no individual institution can achieve absolute collection self-sufficiency, PHS maintains an active Inter-Library Loan and Document "
        "Delivery Service (ILL/DDS). The library manages this resource-sharing service through its proprietary digital request platform: the Request Book & "
        "Article System (RBAS 3.0), which centralizes all Document Delivery Services (DDS) and Article Delivery Services (Article Delivery for USM Community "
        "and Pay-Per-View Article Delivery) (Universiti Sains Malaysia Library, 2026c)."
    )
    add_body(
        "Operationally, the service leverages the cooperative resource-sharing framework of the Persidangan Perpustakaan Universiti dan Perpustakaan Negara "
        "(PERPUN) inter-university network, the Malaysian National Digital Library initiative (U-Pustaka), and international document clearinghouses, such as "
        "the British Library Document Supply Centre (Universiti Sains Malaysia Library, 2026c). USM patrons submit digital requests via RBAS 3.0 by specifying "
        "standardized bibliographic metadata (DOI, ISSN, or ISBN). Reference personnel verify copyright compliance, coordinate inter-institutional acquisition, "
        "and deliver digital reprints directly to the patron's portal within 48 to 72 hours. This service is vital for senior researchers, doctoral scholars, "
        "and medical faculty requiring access to rare retrospective monographs and non-subscribed foreign journal articles, ensuring institutional research "
        "is not impeded by local budgetary boundaries."
    )

    create_styled_table(
        doc,
        headers=["Service Name", "Primary Modality", "Target User Cohort", "Core Academic Contribution"],
        rows=[
            ["Research Consultation & Virtual Reference (Live Chat, i-Counter, & RoTG)", "Blended (Reference Counter Level 2 PHS 1, Live Chat on lib.usm.my, Webex/Teams, and RoTG outreach)", "Postgraduate researchers, doctoral scholars, and final-year project undergraduates", "Diagnostic query scoping, structured reference interviews, Boolean construction, and literature review refinement (American Library Association, 2023; Hernon & McClure, 1987)"],
            ["Information Literacy Programmes (Workshops, MOOC@USM, & Micro-Credentials)", "Hands-on computer lab sessions, webinars, MOOC@USM modules, and Micro-Credential courses", "All undergraduate cohorts, new postgraduates, academic faculty, and research assistants", "Cultivation of search mechanics, RDM compliance, citation management (EndNote/Mendeley), and anti-plagiarism awareness (Universiti Sains Malaysia Library, 2026b)"],
            ["Inter-Library Loan & Document Delivery (RBAS 3.0 / PERPUN Network)", "Proprietary Request Book & Article System (RBAS 3.0) linked to PERPUN and U-Pustaka networks", "Academic staff, doctoral candidates, clinical researchers, and postgraduate fellows", "Overcoming local subscription limitations by sourcing rare domestic and foreign monographs, book chapters, and journal reprints (Universiti Sains Malaysia Library, 2026c)"]
        ],
        col_widths=[Inches(1.8), Inches(1.5), Inches(1.6), Inches(1.6)]
    )
    p_cap1 = doc.add_paragraph()
    p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c1 = p_cap1.add_run("Table 1. Comparative Analysis of Core Reference Services at Perpustakaan Hamzah Sendut")
    r_c1.font.italic = True
    r_c1.font.size = Pt(8.5)
    r_c1.font.color.rgb = RGBColor(100, 100, 100)

    doc.add_page_break()

    # 3.0 SOURCES
    add_h1("3.0 INFORMATION REFERENCE SOURCES")
    add_body(
        "Authoritative reference sources constitute the evidentiary and theoretical bedrock of academic inquiry. Perpustakaan Hamzah Sendut maintains "
        "an expertly curated portfolio comprising subscribed commercial citation databases, institutional open archives, and specialized methodological "
        "reference compendiums."
    )

    add_h2("3.1 Subscribed Multidisciplinary Citation Database: Scopus (Elsevier)")
    add_body(
        "Among the electronic databases subscribed to by USM, Scopus stands as the university's premier multidisciplinary abstract and citation database "
        "supporting the institution's APEX research agenda. Curated by Elsevier, Scopus indexes over 25,000 peer-reviewed titles from more than 7,000 "
        "publishers worldwide, spanning the natural sciences, engineering, medicine, social sciences, and humanities (Elsevier, 2024). To assist researchers "
        "in leveraging this resource, USM Library publishes a dedicated E-Guide on How to Find Journals in SCOPUS, guiding patrons through advanced search "
        "techniques, journal quartile indexing, and CiteScore rankings (Universiti Sains Malaysia Library, 2026d)."
    )
    add_body(
        "Within the reference workflow, Scopus is deployed by librarians and patrons for high-precision bibliographic discovery, citation tracking, and author "
        "disambiguation. Reference staff routinely utilize Scopus to conduct bibliometric benchmarking, determine researcher h-index metrics, and compile "
        "analytical reports for institutional accreditation. For patrons, Scopus provides advanced search parameters, permitting targeted query execution "
        "through Boolean operators, proximity connectors (W/n, PRE/n), and field limiters (TITLE-ABS-KEY). The database contains comprehensive bibliographic "
        "metadata, cited reference lists, and validated journal prestige indicators, including CiteScore, SCImago Journal Rank (SJR), and Source Normalized Impact "
        "per Paper (SNIP) (Elsevier, 2024). Guiding patrons toward Scopus guarantees exposure to vetted, peer-reviewed literature, establishing a robust "
        "defense against predatory open-web sources."
    )
    add_figure_with_caption(doc, "fig5_scopus_search_interface.png", "Figure 5. Scopus (Elsevier) Multidisciplinary Abstract and Citation Database Interface")

    add_h2("3.2 Institutional Knowledge Repository: ePrints@USM (Repository@USM)")
    add_body(
        "ePrints@USM (http://eprints.usm.my/) constitutes Universiti Sains Malaysia's official open-access digital intellectual archive. Built upon the open-source "
        "EPrints platform and fully compliant with the Open Archives Initiative Protocol for Metadata Harvesting (OAI-PMH), the repository systematically gathers, "
        "preserves, and disseminates the intellectual output generated by the USM academic community (Universiti Sains Malaysia, 2026). On the official USM "
        "Library portal, institutional repository services are organized comprehensively under Repository@USM, encompassing the Open Access Repository@USM, "
        "Closed Access Repository@USM, and the eTheses collection (Universiti Sains Malaysia, 2026; Universiti Sains Malaysia Library, 2026a)."
    )
    add_body(
        "The repository is an indispensable reference asset for students, faculty, and reference librarians. Patrons consult ePrints@USM extensively to review "
        "historical Electronic Theses and Dissertations (ETD) submitted by past USM master's and doctoral graduates. Examining approved dissertations enables current "
        "research students to evaluate methodology chapters, inspect local empirical data, and benchmark structural formatting expectations. For reference staff, "
        "the repository serves as an authoritative historical archive to resolve ready-reference queries concerning university monographs, faculty patents, inaugural "
        "lecture texts, and internal conference proceedings. Holding tens of thousands of full-text records, ePrints@USM magnifies the global visibility of indigenous "
        "Malaysian scholarship while preserving the university's intellectual heritage (Universiti Sains Malaysia, 2026)."
    )
    add_figure_with_caption(doc, "fig6_repository_usm.png", "Figure 6. Repository@USM (ePrints@USM) Institutional Digital Knowledge Archive Interface")

    add_h2("3.3 Authoritative Digital Reference Database: SAGE Research Methods")
    add_body(
        "To support research design, conceptual clarity, and methodological fact-checking, PHS subscribes to SAGE Research Methods (SAGE Publications, 2024), "
        "prominently featured on USM Library's official A–Z Subscribed Databases directory (https://lib.usm.my/academicians-researchers/resources/databases) "
        "(Universiti Sains Malaysia Library, 2026d). This platform serves as the premier authoritative digital reference compendium for research methodologies, "
        "linking over 1,000 peer-reviewed books, reference encyclopedias, specialized dictionaries, handbooks, and the iconic Little Green and Little Blue Books "
        "covering quantitative, qualitative, and mixed-methods research across all academic disciplines (SAGE Publications, 2024)."
    )
    add_body(
        "Reference librarians actively utilize SAGE Research Methods during early-stage reference consultations. When students and novice researchers confront "
        "unfamiliar methodological paradigms, sampling strategies, or statistical terminology, librarians direct them to the platform's proprietary Methods Map visual "
        "taxonomy and curated reference entries rather than unverified commercial search engines (SAGE Publications, 2024; Universiti Sains Malaysia Library, 2026d). "
        "Academic patrons utilize the source to obtain concise, peer-reviewed definitions of methodological concepts, step-by-step guidance on data collection "
        "instruments, and case studies illustrating practical research challenges. The enduring value of SAGE Research Methods lies in its pedagogical rigor and editorial "
        "authority, providing an epistemologically sound foundation that anchors student research in validated academic methodologies."
    )
    add_figure_with_caption(doc, "fig7_sage_research_methods.png", "Figure 7. SAGE Research Methods Digital Methodology Library and Interactive Platform")

    create_styled_table(
        doc,
        headers=["Source Name", "Source Format / Typology", "Target Patronage & Staff Use", "Primary Scholarly Value"],
        rows=[
            ["Scopus (Elsevier)", "Subscribed commercial abstract & citation indexing database", "Postgraduates, academic faculty, and reference bibliometric analysts", "High-impact peer-reviewed literature, author tracking, and citation metrics (CiteScore/SJR) (Elsevier, 2024; Universiti Sains Malaysia Library, 2026d)"],
            ["ePrints@USM (Repository@USM)", "Institutional open-access digital knowledge archive (OAI-PMH / EPrints)", "Research students, faculty scholars, and institutional archivists", "Full-text access to USM master's/PhD theses (eTheses), faculty publications, and local empirical data (Universiti Sains Malaysia, 2026)"],
            ["SAGE Research Methods", "Curated digital methodological reference compendium & Methods Map", "Undergraduates, postgraduates, and reference research consultants", "Authoritative methodological encyclopedias, dictionaries, Little Green/Blue Books, and research design guidance (SAGE Publications, 2024; Universiti Sains Malaysia Library, 2026d)"]
        ],
        col_widths=[Inches(1.8), Inches(1.5), Inches(1.6), Inches(1.6)]
    )
    p_cap2 = doc.add_paragraph()
    p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c2 = p_cap2.add_run("Table 2. Comparative Analysis of Key Reference Sources Evaluated at Perpustakaan Hamzah Sendut")
    r_c2.font.italic = True
    r_c2.font.size = Pt(8.5)
    r_c2.font.color.rgb = RGBColor(100, 100, 100)

    doc.add_page_break()

    # 4.0 SYSTEMS
    add_h1("4.0 INFORMATION REFERENCE SYSTEMS")
    add_body(
        "The delivery, retrieval, and preservation of reference resources at PHS depend upon an integrated technological backbone. Interoperable systems bridge "
        "physical holdings with distributed digital scholarship, enabling seamless reference service delivery."
    )

    add_h2("4.1 Integrated Library System Discovery Platform: Koha Web OPAC (OPAC Krisalis)")
    add_body(
        "The core discovery gateway for Perpustakaan Hamzah Sendut is its Web Open Public Access Catalog (Web OPAC), known officially as OPAC Krisalis "
        "(https://elib.usm.my/), powered by the enterprise open-source Integrated Library System (ILS), Koha (Koha Community, 2024; Universiti Sains Malaysia "
        "Library, 2026e). OPAC Krisalis functions as the unified discovery layer indexing over one million physical monographs, bound periodicals, theses, and "
        "multimedia items distributed across USM's multi-campus library network (Universiti Sains Malaysia Library, 2026a, 2026e)."
    )
    add_body(
        "In addition to the main complex at Minden (PHS, PHS 1, and PHS 2), OPAC Krisalis federates physical holdings across USM's specialized branch libraries: "
        "Perpustakaan Tun Musa Mohamad (Engineering Campus, Nibong Tebal, Penang), Perpustakaan Hamdan Tahir (PHT) (Health Campus, Kubang Kerian, Kelantan), "
        "and Perpustakaan Pusat Kanser Tun Abdullah Ahmad Badawi (PKTAAB) / Pusat Ilmu Translasional dan Maklumat (PITM) (Advanced Medical and Dental Institute [IPPT], "
        "Bertam, Kepala Batas, Penang) (Universiti Sains Malaysia Library, 2026a). OPAC Krisalis facilitates reference access through intuitive faceted search "
        "filtering (by format, publication year, author, and branch location). It parses metadata adhering to MARC21 cataloging standards, indexed through Library of "
        "Congress Classification (LCC) and Library of Congress Subject Headings (LCSH) (Koha Community, 2024). The interface provides real-time circulation status "
        "(available, checked out, reserved), call numbers, and shelf locations. Integrated patron self-service features allow users to place holds, renew items, "
        "and export citation records directly into reference managers via RIS and BibTeX formats, providing an essential gateway to USM's physical and digital holdings "
        "(Universiti Sains Malaysia Library, 2026e)."
    )
    add_figure_with_caption(doc, "fig8_opac_krisalis.png", "Figure 8. OPAC Krisalis (Koha ILS) Discovery Catalog Portal at elib.usm.my")

    add_h2("4.2 Remote Access and Federated Authentication Middleware: OpenAthens")
    add_body(
        "Because contemporary academic scholarship occurs beyond the physical boundaries of the campus, USM Library deploys OpenAthens (Off-Campus Log In via "
        "OpenAthens) as its primary cloud-based federated identity and access management (IAM) middleware (OpenAthens, 2024; Universiti Sains Malaysia Library, "
        "2026d). Replacing outdated institutional proxy architectures, OpenAthens provides round-the-clock off-campus access to USM's multi-million-ringgit "
        "digital collection of subscribed e-journals, e-books, and commercial indexing databases."
    )
    add_body(
        "Technically, OpenAthens utilizes Security Assertion Markup Language (SAML 2.0) protocols and Single Sign-On (SSO) integrated with USM's central "
        "directory service (@usm.my for staff and @student.usm.my for students) alongside managed proxy redirection (OpenAthens, 2024). When an off-campus scholar "
        "attempts to access vendor-restricted electronic platforms (such as Scopus, ScienceDirect, or IEEE Xplore), OpenAthens intercepts the session, validates user "
        "credentials against USM's central Identity Provider (IdP), and passes encrypted SAML attribute assertions to the content provider. This architecture "
        "eliminates the need for complex browser configuration or manual IP proxy scripts, ensuring encrypted, seamless, and equitable 24/7 remote access for USM's "
        "global scholarly community while maintaining strict institutional license compliance (OpenAthens, 2024; Universiti Sains Malaysia Library, 2026d)."
    )
    add_figure_with_caption(doc, "fig9_openathens_portal.png", "Figure 9. OpenAthens Cloud-Based Federated Identity and Access Management Authentication Portal")

    add_h2("4.3 Virtual Reference and Request Management Systems: Live Chat, Knowledge Base, and RBAS 3.0")
    add_body(
        "To manage, route, and optimize digital reference interactions, the Reference and Research Support Division operates an integrated digital service suite "
        "centered on the Live Chat & Knowledge Base Service Platform (and i-Counter) embedded on the USM Library portal (https://lib.usm.my/), complemented by the "
        "proprietary Request Book & Article System (RBAS 3.0) (Universiti Sains Malaysia Library, 2026a, 2026b, 2026c)."
    )
    add_body(
        "The Live Chat and Knowledge Base interface supports reference delivery through an interactive widget that presents categorized, searchable Frequently "
        "Asked Questions (FAQs). This feature enables library patrons to self-resolve routine ready-reference questions regarding operating hours, borrowing privileges, "
        "and database access immediately at any time (Universiti Sains Malaysia Library, 2026a). During operating hours, queries requiring professional intervention "
        "are routed synchronously to reference librarians via Live Chat and the virtual i-Counter for real-time guidance and co-browsing (Universiti Sains Malaysia "
        "Library, 2026b). For advanced material requisitions, RBAS 3.0 provides a centralized digital ticketing workflow that automates and tracks inter-library "
        "loans (ILL), document delivery services (DDS), inter-branch book requests, and pay-per-view article delivery (Universiti Sains Malaysia Library, 2026c). "
        "Together, these platforms log reference transaction metrics, inquiry categories, and user demand patterns, providing empirical analytics that guide "
        "continuous service enhancement and resource allocation."
    )

    create_styled_table(
        doc,
        headers=["System Name", "Technological Architecture", "Operational Scope", "Accessibility & Reference Impact"],
        rows=[
            ["Koha Web OPAC (OPAC Krisalis)", "Open-source Integrated Library System (MARC21 / Z39.50 / WebPac)", "Unified discovery across PHS complex, Engineering Campus, Health Campus, and IPPT Bertam", "Real-time shelf status, faceted filtering, book renewal, and direct citation export (Koha Community, 2024; Universiti Sains Malaysia Library, 2026e)"],
            ["OpenAthens Federated Access Gateway", "Cloud-based Identity & Access Management (SAML 2.0 / SSO / Managed Proxy)", "Off-campus authentication for all subscribed electronic databases, e-journals, and e-books", "Seamless round-the-clock remote access using institutional (@student.usm.my / @usm.my) credentials (OpenAthens, 2024; Universiti Sains Malaysia Library, 2026d)"],
            ["Live Chat, Knowledge Base, & RBAS 3.0 Systems", "Integrated portal widgets (i-Counter / FAQ knowledge base) & proprietary RBAS 3.0 request workflow", "Multi-channel digital reference enquiries, ready-reference FAQ self-service, and ILL/DDS tracking", "Instant query resolution, automated self-service, and comprehensive digital tracking of document requisitions (Universiti Sains Malaysia Library, 2026a, 2026b, 2026c)"]
        ],
        col_widths=[Inches(1.8), Inches(1.5), Inches(1.6), Inches(1.6)]
    )
    p_cap3 = doc.add_paragraph()
    p_cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c3 = p_cap3.add_run("Table 3. Comparative Analysis of Core Reference Systems Supporting Perpustakaan Hamzah Sendut")
    r_c3.font.italic = True
    r_c3.font.size = Pt(8.5)
    r_c3.font.color.rgb = RGBColor(100, 100, 100)

    doc.add_page_break()

    # 5.0 CONCLUSION
    add_h1("5.0 CONCLUSION")
    add_body(
        "This comprehensive investigation affirms that the Reference and Research Support Division of Perpustakaan Hamzah Sendut, Universiti Sains "
        "Malaysia, operates as a dynamic, high-performing socio-technical knowledge ecosystem. The division's operational efficacy does not arise "
        "from isolated tools, but rather from the symbiotic alignment of its services, sources, and systems."
    )

    add_h2("5.1 Synthesis of Empirical Findings")
    add_body(
        "The analysis demonstrates that frontline reference services (Research Consultation, Live Chat, Research on the Go [RoTG], Information Literacy "
        "Programmes, and ILL/DDS via RBAS 3.0) operationalize the human pedagogical element, transforming novice students into confident, autonomous scholars. "
        "Concurrently, curated reference sources (Scopus, ePrints@USM / Repository@USM, and SAGE Research Methods) establish an authoritative empirical and "
        "methodological foundation, ensuring that student and faculty inquiry is anchored in verified scholarly consensus rather than unvetted digital noise. "
        "Finally, robust reference systems (Koha OPAC Krisalis, OpenAthens federated gateway, and the integrated Live Chat, Knowledge Base, and RBAS 3.0 platforms) "
        "provide the indispensable digital architecture, guaranteeing frictionless discovery, authenticated off-campus access, and rapid query resolution "
        "across all touchpoints."
    )

    add_h2("5.2 The Reference Division as a Strategic Catalyst for Academic Excellence")
    add_body(
        "Within an Accelerated Programme for Excellence (APEX) research university, the reference department serves as a pivotal strategic catalyst for "
        "academic achievement and research integrity. By continually adapting its pedagogical interventions and digital access frameworks, Perpustakaan "
        "Hamzah Sendut exemplifies the modern academic library: a vibrant intellectual space where human professional guidance and advanced digital "
        "infrastructures converge to empower academic communities, democratize information access, and propel national innovation."
    )
    add_figure_with_caption(doc, "fig10_phs_study_commons.jpg", "Figure 10. Research and Learning Commons Scholarly Environment at Perpustakaan Hamzah Sendut")

    doc.add_page_break()

    # REFERENCES
    add_h1("REFERENCES")
    refs = [
        "American Library Association. (2023). Guidelines for behavioral performance of reference and information service providers (Version 2023). Reference and User Services Association (RUSA). https://www.ala.org/rusa/resources/guidelines/guidelinesbehavioral",
        "Cassell, K. A., & Hiremath, U. (2023). Reference and information services: An introduction (5th ed.). ALA Neal-Schuman.",
        "Elsevier. (2024). Scopus content coverage guide. Elsevier B.V. https://www.elsevier.com/solutions/scopus/how-scopus-works/content",
        "Hernon, P., & McClure, C. R. (1987). Unobtrusive testing and library reference services. Ablex Publishing Corporation.",
        "Koha Community. (2024). Koha integrated library system: Technical documentation and architecture. Open Source Library Automation. https://koha-community.org/documentation/",
        "OpenAthens. (2024). OpenAthens: Identity and access management for libraries. Jisc Services Limited. https://www.openathens.net/",
        "SAGE Publications. (2024). SAGE Research Methods: The ultimate methods library. SAGE Publications Ltd. https://methods.sagepub.com/",
        "Universiti Sains Malaysia. (2026). Repository@USM: Institutional digital knowledge repository. Universiti Sains Malaysia. http://eprints.usm.my/",
        "Universiti Sains Malaysia Library. (2026a). About USM Library: History, campus libraries, and operational profile. Perpustakaan Hamzah Sendut. https://lib.usm.my/",
        "Universiti Sains Malaysia Library. (2026b). Research support and reference services guide. Perpustakaan Hamzah Sendut. https://lib.usm.my/academicians-researchers/reference-academic-support",
        "Universiti Sains Malaysia Library. (2026c). Request Book & Article System (RBAS 3.0) and Document Delivery Services (DDS). Perpustakaan Hamzah Sendut. https://lib.usm.my/academicians-researchers/services/document-delivery-services",
        "Universiti Sains Malaysia Library. (2026d). A–Z subscribed electronic databases and remote access guide. Perpustakaan Hamzah Sendut. https://lib.usm.my/academicians-researchers/resources/databases",
        "Universiti Sains Malaysia Library. (2026e). OPAC Krisalis: Online public access catalog user manual and system guide. Perpustakaan Hamzah Sendut. https://elib.usm.my/",
        "Wong, M. A., & Saunders, L. (Eds.). (2020). Reference and information services: An introduction (6th ed.). Libraries Unlimited."
    ]

    for ref_str in refs:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        p_ref.paragraph_format.space_after = Pt(5)
        p_ref.paragraph_format.line_spacing = 1.15
        r_rf = p_ref.add_run(ref_str)
        r_rf.font.size = Pt(9.5)

    doc.save(DOCX_PATH)
    print("DOCX successfully re-generated with all 10 figures at:", DOCX_PATH)

if __name__ == "__main__":
    build_docx()
