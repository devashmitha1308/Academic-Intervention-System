"""
Generate official 8-slide presentation PDF in 16:9 widescreen format
for SC03 Student Performance & Academic Intervention System (Team NeuroNexus).
Matches the instructor's reference deck structure.
"""

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak,
    KeepTogether,
)
from reportlab.pdfgen import canvas

PAGE_WIDTH = 13.333 * inch
PAGE_HEIGHT = 7.5 * inch


class PresentationCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_slide_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_slide_decorations(self, total_pages):
        self.saveState()
        # Footer
        self.setFont("Helvetica", 10)
        self.setFillColor(colors.HexColor("#425A70"))
        footer_text = f"SC03 NeuroNexus — Student Performance & Academic Intervention System   {self._pageNumber}/{total_pages}"
        self.drawString(54, 32, footer_text)
        self.restoreState()


def build_pdf_presentation():
    pdf_path = Path("presentation/project_presentation.pdf")
    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=(PAGE_WIDTH, PAGE_HEIGHT),
        leftMargin=54,
        rightMargin=54,
        topMargin=40,
        bottomMargin=45,
    )

    NAVY = colors.HexColor("#11304A")
    SAPPHIRE = colors.HexColor("#125A97")
    SLATE = colors.HexColor("#425A70")
    DARK_TEXT = colors.HexColor("#222831")
    LIGHT_BG = colors.HexColor("#F5F8FC")
    BORDER_CLR = colors.HexColor("#D2E1F0")
    HEADER_BG = colors.HexColor("#E6F0FA")
    GREEN = colors.HexColor("#228B22")

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "SlideTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=28,
        textColor=NAVY,
        spaceAfter=12,
    )

    card_title_style = ParagraphStyle(
        "CardTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=16,
        textColor=SAPPHIRE,
        spaceAfter=6,
    )

    bullet_style = ParagraphStyle(
        "CardBullet",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10.5,
        leading=14.5,
        textColor=DARK_TEXT,
        spaceAfter=4,
    )

    tb_hdr = ParagraphStyle(
        "TableHdr",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=13,
        textColor=colors.white,
        alignment=1,
    )

    tb_cell = ParagraphStyle(
        "TableTxt",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=13,
        textColor=DARK_TEXT,
    )

    tb_cell_center = ParagraphStyle(
        "TableTxtCenter",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=13,
        textColor=DARK_TEXT,
        alignment=1,
    )

    logo_path = Path("presentation/assets/galgotias_logo.jpg")

    def slide_header(title_text):
        elements = []
        hdr_data = [
            [
                Image(str(logo_path), width=2.4 * inch, height=0.48 * inch) if logo_path.exists() else Paragraph("", styles["Normal"]),
                Paragraph("", styles["Normal"]),
            ]
        ]
        t_logo = Table(hdr_data, colWidths=[2.6 * inch, 9.2 * inch])
        t_logo.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        elements.append(t_logo)
        elements.append(Spacer(1, 6))
        elements.append(Paragraph(title_text, title_style))
        return elements

    def make_card(title, bullets, width_inch=5.8, height_inch=2.3):
        content = [Paragraph(title, card_title_style), Spacer(1, 2)]
        for label, val in bullets:
            content.append(Paragraph(f"• <b>{label}:</b> {val}", bullet_style))
        t = Table([[content]], colWidths=[width_inch * inch])
        t.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
                    ("BOX", (0, 0), (-1, -1), 0.75, BORDER_CLR),
                    ("TOPPADDING", (0, 0), (-1, -1), 8),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                    ("LEFTPADDING", (0, 0), (-1, -1), 10),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ]
            )
        )
        return t

    story = []

    # ==========================================
    # SLIDE 1: Title Slide
    # ==========================================
    if logo_path.exists():
        story.append(Image(str(logo_path), width=3.2 * inch, height=0.64 * inch))
        story.append(Spacer(1, 20))

    story.append(
        Paragraph("Student Performance & Academic Intervention System", ParagraphStyle("TitleMain", fontName="Helvetica-Bold", fontSize=30, leading=36, textColor=NAVY, spaceAfter=8))
    )
    story.append(
        Paragraph("Early risk screening, strict student-isolated evaluation, and proactive decision support", ParagraphStyle("SubMain", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=SAPPHIRE, spaceAfter=24))
    )

    meta_s1 = [
        [Paragraph("<b>Project Code & Title:</b>", bullet_style), Paragraph("SC03 — Student Performance and Academic Intervention System", bullet_style)],
        [Paragraph("<b>Team & Leader:</b>", bullet_style), Paragraph("<b>NUKA DEVASHMITHA REDDY</b> (Team NeuroNexus), Section 32", bullet_style)],
        [Paragraph("<b>Institution & Course:</b>", bullet_style), Paragraph("Galgotias University — Soft Computing Capstone Project", bullet_style)],
        [Paragraph("<b>Faculty Guide:</b>", bullet_style), Paragraph("Bipul Kumar Shahi", bullet_style)],
        [Paragraph("<b>Active Git Branches:</b>", bullet_style), Paragraph("step-7-final-documentation & step-8-final-demo", bullet_style)],
        [Paragraph("<b>Public GitHub Codebase:</b>", bullet_style), Paragraph("https://github.com/devashmitha1308/Academic-Intervention-System", bullet_style)],
    ]
    t_s1 = Table(meta_s1, colWidths=[2.2 * inch, 9.6 * inch])
    t_s1.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
                ("BOX", (0, 0), (-1, -1), 1, BORDER_CLR),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
            ]
        )
    )
    story.append(t_s1)
    story.append(Spacer(1, 24))
    story.append(Paragraph("Final Project Presentation & Viva (6 December 2026) | Galgotias University Soft Computing Capstone", ParagraphStyle("S1Bot", fontName="Helvetica", fontSize=11, leading=14, textColor=SLATE)))
    story.append(PageBreak())

    # ==========================================
    # SLIDE 2: Problem and intended user
    # ==========================================
    story.extend(slide_header("Problem and intended user"))
    c2_1 = make_card("1. Core Academic Challenge", [
        ("Problem", "Identifying struggling students in distance/blended learning happens too late (after mid-terms or course withdrawal)."),
        ("Intervention Need", "Faculty mentors need early automated screening during initial study weeks to offer targeted remedial support."),
        ("Opportunity", "Early Virtual Learning Environment (VLE) interaction patterns reveal disengagement weeks before grades fail.")
    ])
    c2_2 = make_card("2. Intended Users & Operating Setting", [
        ("Target Roles", "Course coordinators, faculty academic mentors, and student retention advisors."),
        ("Operational Setting", "Routine academic reviews and advising sessions within the first 90 days of the semester."),
        ("Workflow Fit", "Mentors inspect early indicators, review calibrated risk probabilities, and structure individualized study plans.")
    ])
    c2_3 = make_card("3. System Inputs and Outputs", [
        ("20 Input Indicators", "Demographics (gender, education, region, credits), Assessment scores (avg, min, max), and VLE clicks (active days, total clicks)."),
        ("Model Outputs", "Binary risk class (Lower Risk 0 vs Higher Risk 1) and calibrated posterior probability percentage."),
        ("Actionable Guidance", "Tailored intervention recommendations and downloadable CSV records for institutional tracking.")
    ])
    c2_4 = make_card("4. Ethical Boundary & Responsible Use", [
        ("Decision Support Only", "Advisory tool designed to prompt human outreach; cannot replace professional educator judgment."),
        ("Non-Punitive Mandate", "Explicitly forbidden from certifying academic competence, predicting exams, or automating punitive sanctions."),
        ("Fairness & Transparency", "Equal opportunity support focusing strictly on student retention and academic recovery.")
    ])
    t_s2 = Table([[c2_1, c2_2], [Spacer(1, 10), Spacer(1, 10)], [c2_3, c2_4]], colWidths=[5.9 * inch, 5.9 * inch])
    t_s2.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(t_s2)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 3: Data and preparation
    # ==========================================
    story.extend(slide_header("Data and preparation"))
    s3_tbl_data = [
        [Paragraph("Data Split", tb_hdr), Paragraph("Registrations (Rows)", tb_hdr), Paragraph("Unique Students", tb_hdr), Paragraph("Cross-Split Overlap", tb_hdr), Paragraph("Role & Modeling Use", tb_hdr)],
        [Paragraph("Training Split", tb_cell), Paragraph("22,842 (70.1%)", tb_cell_center), Paragraph("20,149", tb_cell_center), Paragraph("<b>0 students (0.00%)</b>", tb_cell_center), Paragraph("Fit pipeline preprocessing & train ANN", tb_cell)],
        [Paragraph("Validation Split", tb_cell), Paragraph("4,857 (14.9%)", tb_cell_center), Paragraph("4,318", tb_cell_center), Paragraph("<b>0 students (0.00%)</b>", tb_cell_center), Paragraph("Model tuning & early stopping trigger", tb_cell)],
        [Paragraph("Held-Out Test", tb_cell), Paragraph("4,894 (15.0%)", tb_cell_center), Paragraph("4,318", tb_cell_center), Paragraph("<b>0 students (0.00%)</b>", tb_cell_center), Paragraph("Final unbiased comparative evaluation", tb_cell)],
    ]
    t_s3_tbl = Table(s3_tbl_data, colWidths=[2.2 * inch, 2.2 * inch, 2.2 * inch, 2.4 * inch, 2.8 * inch])
    t_s3_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), SAPPHIRE),
        ("BOX", (0, 0), (-1, -1), 0.75, BORDER_CLR),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER_CLR),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(t_s3_tbl)
    story.append(Spacer(1, 14))

    c3_1 = make_card("Strict Student-Level Isolation & Pre-Prediction Cutoff", [
        ("Source Dataset", "Open University Learning Analytics Dataset (OULAD) with 32,593 registrations across 28,785 students."),
        ("Pre-Prediction Cutoff", "Enforced (date <= 90) & (date_submitted <= 90), strictly excluding 2,056 post-Day-90 late submissions. Valid pre-cutoff records: 62,585."),
        ("Group Isolation", "Implemented GroupShuffleSplit on 'id_student' in src/prepare_data.py. Verified exactly 0.00% student overlap via audit."),
        ("Zero Data Leakage", "All VLE clicks and assessment metrics are strictly truncated before prediction date to prevent temporal lookahead bias.")
    ], width_inch=5.8, height_inch=2.3)

    c3_2 = make_card("Preprocessing Pipeline Without Leakage", [
        ("Encapsulation", "Scikit-learn ColumnTransformer wraps all preprocessing into a single immutable deployment object."),
        ("Numeric Pipeline", "Median imputation (SimpleImputer) followed by standard scaling (StandardScaler)."),
        ("Categorical Pipeline", "Most-frequent imputation followed by one-hot encoding (OneHotEncoder with handle_unknown='ignore')."),
        ("Leakage Prevention", "All transformers fitted exclusively on training rows. Validation, test, and production UI use frozen training parameters.")
    ], width_inch=5.8, height_inch=2.3)

    t_s3_cards = Table([[c3_1, c3_2]], colWidths=[5.9 * inch, 5.9 * inch])
    t_s3_cards.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(t_s3_cards)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 4: Method and application workflow
    # ==========================================
    story.extend(slide_header("Method and application workflow"))
    steps_s4 = [
        ("Step 1: Input Validation & Schema Enforcement", "Validate 20 features against data types and physical boundaries (e.g., scores strictly within [0.0, 100.0]%, non-negative clicks and active days). Inline errors block invalid submissions before inference."),
        ("Step 2: Zero-Leakage Pipeline Transformation", "Feed verified raw inputs into fitted ColumnTransformer. Imputes missing attributes using training medians/modes and standardizes numeric indicators using training scales."),
        ("Step 3: Multi-Layer Perceptron Neural Network (ANN)", "Scikit-learn MLPClassifier with 2 hidden layers (64 and 32 neurons, ReLU activation, Adam optimizer). Processes non-linear feature interactions to estimate posterior risk probability."),
        ("Step 4: Decision Support & Record Audit Export", "Display risk classification badge, calibrated probability gauge, and tailored academic intervention actions. Allows one-click CSV export ('step5_prediction.csv') for mentor tracking.")
    ]
    for st_title, st_desc in steps_s4:
        c_st = Table([[Paragraph(f"<b>{st_title}</b><br/>{st_desc}", bullet_style)]], colWidths=[11.8 * inch])
        c_st.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
            ("BOX", (0, 0), (-1, -1), 0.75, BORDER_CLR),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ]))
        story.append(c_st)
        story.append(Spacer(1, 8))

    bot_banner = Table([[Paragraph("<b>Inference Architecture Guarantee:</b> Runtime inference evaluates saved pipeline weights ('models/ann_model.pkl'). Zero retraining occurs in the interactive interface.", ParagraphStyle("BotBanner", fontName="Helvetica", fontSize=10.5, leading=14, textColor=NAVY, alignment=1))]], colWidths=[11.8 * inch])
    bot_banner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HEADER_BG),
        ("BOX", (0, 0), (-1, -1), 1, SAPPHIRE),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(bot_banner)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 5: Baseline and ANN on the same test rows
    # ==========================================
    story.extend(slide_header("Baseline and ANN on the same test rows"))
    s5_tbl_data = [
        [Paragraph("Evaluation Metric", tb_hdr), Paragraph("Threshold Baseline (Pass Mark <= 50%)", tb_hdr), Paragraph("ANN Pipeline (MLP 64, 32)", tb_hdr), Paragraph("Performance Gain / Impact", tb_hdr)],
        [Paragraph("Accuracy", tb_cell), Paragraph("72.74% (3,560 / 4,894)", tb_cell_center), Paragraph("<b>82.82% (4,053 / 4,894)</b>", tb_cell_center), Paragraph("+10.08% overall accuracy gain", tb_cell)],
        [Paragraph("Precision (Class 1)", tb_cell), Paragraph("92.95% (1,371 / 1,475)", tb_cell_center), Paragraph("88.23% (2,031 / 2,302)", tb_cell_center), Paragraph("High-confidence intervention alerts", tb_cell)],
        [Paragraph("Recall (Class 1)", tb_cell), Paragraph("52.71% (1,371 / 2,601)", tb_cell_center), Paragraph("<b>78.09% (2,031 / 2,601)</b>", tb_cell_center), Paragraph("+25.38% gain in at-risk detection", tb_cell)],
        [Paragraph("F1-Score (Class 1)", tb_cell), Paragraph("0.6727", tb_cell_center), Paragraph("<b>0.8285</b>", tb_cell_center), Paragraph("+0.1558 improvement in harmonic balance", tb_cell)],
        [Paragraph("False Negatives (Missed)", tb_cell), Paragraph("1,230 missed students", tb_cell_center), Paragraph("<b>570 missed students</b>", tb_cell_center), Paragraph("<b>53.66% reduction in missed at-risk students!</b>", tb_cell)],
    ]
    t_s5_tbl = Table(s5_tbl_data, colWidths=[2.8 * inch, 2.8 * inch, 2.8 * inch, 3.4 * inch])
    t_s5_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), SAPPHIRE),
        ("BOX", (0, 0), (-1, -1), 0.75, BORDER_CLR),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER_CLR),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(t_s5_tbl)
    story.append(Spacer(1, 14))

    c5_1 = make_card("Identical Test Split Rigor", [
        ("Sample Rigor", "Both models evaluated on the identical 4,894 held-out test rows (4,318 unseen students)."),
        ("Baseline Rule", "Heuristic threshold: flags student as at-risk if assessment_average <= 50.0% (standard university pass cutoff).")
    ], width_inch=5.8, height_inch=1.8)

    c5_2 = make_card("Key Quantitative Takeaway", [
        ("Halving Missed Students", "ANN cuts false negatives from 1,230 to 570—a 53.66% reduction in students slipping through without support."),
        ("Multi-Modal Engagement", "ANN detects early disengagement from VLE activity drops before grades collapse below 50%.")
    ], width_inch=5.8, height_inch=1.8)

    t_s5_cards = Table([[c5_1, c5_2]], colWidths=[5.9 * inch, 5.9 * inch])
    t_s5_cards.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(t_s5_cards)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 6: Results, errors and limits
    # ==========================================
    story.extend(slide_header("Results, errors and limits"))
    c6_1 = make_card("1. Critical False Negative Reduction", [
        ("Educational Consequence", "In academic retention, False Negatives are the most dangerous failure mode (students who drop out unassisted)."),
        ("Measured Improvement", "The ANN decreases False Negatives from 1,230 to 570 on held-out test data (53.66% reduction)."),
        ("Early Warning Mechanism", "ANN synthesizes VLE interactions (clicks, active days) to identify disengagement before mid-term assessments fail.")
    ])
    c6_2 = make_card("2. False Positive Error Analysis", [
        ("Trade-off Characterization", "ANN generates 271 False Positives on test data (students flagged who ultimately passed)."),
        ("Asymmetric Cost", "In higher education, a False Positive triggers a supportive mentor check-in, which carries virtually zero harm."),
        ("Behavioral Finding", "Analysis reveals these students had low early clicks but surged in study activity closer to final exams.")
    ])
    c6_3 = make_card("3. Temporal Cutoff Horizon (Day 90)", [
        ("Design Constraint", "All features are truncated at Day 90 (approx. week 12) to enable actionable early-semester interventions."),
        ("Residual Misses", "Remaining 570 False Negatives often reflect students who performed well in weeks 1–12 but suffered personal crises later."),
        ("Solution Boundary", "No early-warning static classifier can foresee unforeseen post-Day-90 life, financial, or medical events.")
    ])
    c6_4 = make_card("4. Generalization & Institutional Transfer", [
        ("Dataset Specificity", "OULAD represents UK Open University distance-learning cohorts (online modules, VLE tracking)."),
        ("In-Person Adaptation", "Direct transfer to traditional classroom universities requires re-calibrating LMS clickstream feature weights."),
        ("Advisory Guarantee", "The software provides decision support for human mentors; it never certifies academic competence or automates sanctions.")
    ])
    t_s6 = Table([[c6_1, c6_2], [Spacer(1, 10), Spacer(1, 10)], [c6_3, c6_4]], colWidths=[5.9 * inch, 5.9 * inch])
    t_s6.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(t_s6)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 7: Application and test evidence
    # ==========================================
    story.extend(slide_header("Application and test evidence"))
    img_screen = Path("docs/evidence/step5/02_prediction_result.png")
    left_img = Image(str(img_screen), width=5.6 * inch, height=3.6 * inch) if img_screen.exists() else Paragraph("Application Screenshot", bullet_style)

    c7_right = make_card("Rigorous Rehearsal & Testing Evidence", [
        ("Normal Case (Row 0)", "Loaded STU-6516 (Module AAA, 2013J, score 76.5%, clicks 587) -> Class 0 (Lower Risk), prob 6.21%, standard monitoring advice."),
        ("Boundary Case (Score 0%)", "Loaded score = 0.0% -> Correctly evaluated as Class 1 (Higher Risk), prob 98.43%, triggers urgent mentor outreach."),
        ("Invalid Input Rejection", "Tested score = 105.0% -> Inline red validation banner caught out-of-range value; prediction cleanly withheld without server crash."),
        ("Automated Unit Tests", "python -m unittest -v test_product_predict -> 8/8 unit tests passed (OK in ~4.6s)."),
        ("CLI vs UI Prediction Parity", "python src/compare_step6_predictions.py -> PASS: All 20 inputs, predicted class, and label match identically.")
    ], width_inch=5.9, height_inch=3.6)

    t_s7 = Table([[left_img, c7_right]], colWidths=[5.8 * inch, 6.0 * inch])
    t_s7.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story.append(t_s7)
    story.append(Spacer(1, 10))

    demo_seq = Table([[Paragraph("<b>Live Demonstration Sequence for Viva:</b> 1. Launch app -> 2. Click 'Load one existing example' -> 3. Run prediction -> 4. Review probability & supportive advice -> 5. Download 'step5_prediction.csv' -> 6. Demonstrate boundary rejection (score = 105%).", ParagraphStyle("SeqBot", fontName="Helvetica", fontSize=10.5, leading=14, textColor=DARK_TEXT))]], colWidths=[11.8 * inch])
    demo_seq.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
        ("BOX", (0, 0), (-1, -1), 0.75, BORDER_CLR),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(demo_seq)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 8: Conclusion, contributions and next work
    # ==========================================
    story.extend(slide_header("Conclusion, contributions and next work"))
    c8_1 = make_card("1. Key Findings & Project Impact", [
        ("Performance Superiority", "The ANN achieves 82.82% test accuracy and 78.09% recall, substantially outperforming the 72.74% baseline."),
        ("53.7% Fewer Missed Students", "Cuts false negatives from 1,230 to 570, ensuring early intervention reaches at-risk learners."),
        ("Multi-Modal Advantage", "Proves that combining clickstream engagement with grades detects disengagement weeks before exam failure.")
    ])
    c8_2 = make_card("2. Individual Contributions (NeuroNexus)", [
        ("NUKA DEVASHMITHA REDDY (Lead)", "Data isolation with GroupShuffleSplit (zero leakage across 28,785 students) & pre-prediction cutoff check."),
        ("Modeling & Baseline", "Trained MLPClassifier neural pipeline; engineered 50%-cutoff comparator with paired evaluation."),
        ("Product & Quality", "Developed Streamlit interactive UI, input validator, 8 automated unit tests, and CLI-UI parity checks."),
        ("Viva Readiness", "Prepared for project presentation & viva on 6 December 2026 (Galgotias University, Section 32).")
    ])
    c8_3 = make_card("3. Future Directions (Step 8 & Beyond)", [
        ("Sequential Modeling", "Incorporate recurrent neural architectures (LSTM / GRU) to model temporal trajectories of daily VLE clicks."),
        ("Unstructured Text Data", "Integrate Natural Language Processing (NLP) on discussion forum sentiment and query urgency."),
        ("Live LMS Integration", "Build direct LTI (Learning Tools Interoperability) plugins for Canvas and Moodle platforms.")
    ])
    c8_4 = make_card("4. Verification Evidence & References", [
        ("Deliverables Ready", "Final Report (report/final_report.pdf & .md), 8-slide PPTX/PDF, working Streamlit UI, and 8 unit tests."),
        ("Key References", "1. Kuzilek et al. (2017) Open University Learning Analytics Dataset (OULAD), Scientific Data."),
        ("Library Citations", "2. Pedregosa et al. (2011) Scikit-learn; Streamlit UI Framework; Galgotias Capstone Portal."),
        ("Public Codebase", "GitHub: github.com/devashmitha1308/Academic-Intervention-System (step-8-final-demo)")
    ])
    t_s8 = Table([[c8_1, c8_2], [Spacer(1, 10), Spacer(1, 10)], [c8_3, c8_4]], colWidths=[5.9 * inch, 5.9 * inch])
    t_s8.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(t_s8)

    doc.build(story, canvasmaker=PresentationCanvas)
    print(f"SUCCESS: Generated 8-slide Presentation PDF at {pdf_path}")


if __name__ == "__main__":
    build_pdf_presentation()
