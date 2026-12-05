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
        topMargin=30,
        bottomMargin=38,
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
        fontSize=22,
        leading=25,
        textColor=NAVY,
        spaceAfter=8,
    )

    card_title_style = ParagraphStyle(
        "CardTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=SAPPHIRE,
        spaceAfter=4,
    )

    bullet_style = ParagraphStyle(
        "CardBullet",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=12.8,
        textColor=DARK_TEXT,
        spaceAfter=3,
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
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                    ("LEFTPADDING", (0, 0), (-1, -1), 9),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 9),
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
    story.append(Paragraph("Final Project Presentation & Viva (6 December 2026, 10:15 AM IST) | Galgotias University (Section 32)", ParagraphStyle("S1Bot", fontName="Helvetica", fontSize=11, leading=14, textColor=SLATE)))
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
        ("Step 1: Input Validation & Fractional Guard", "Validate 20 features for non-blank entries, percentage bounds [0.0, 100.0]%, non-negative metrics, and strict whole-integer enforcement on all 7 count/credit fields (rejects fractions like 1.5)."),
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
        [Paragraph("Model (Held-Out Test: 4,894 rows)", tb_hdr), Paragraph("Accuracy", tb_hdr), Paragraph("Precision / Recall", tb_hdr), Paragraph("F1 Score & Missed Students", tb_hdr)],
        [Paragraph("Threshold Baseline (Score <= 50%)", tb_cell), Paragraph("72.74%", tb_cell_center), Paragraph("92.95% / 52.71%", tb_cell_center), Paragraph("0.6727 | 1,230 missed (FN)", tb_cell)],
        [Paragraph("Majority-Class Dummy Baseline", tb_cell), Paragraph("53.15%", tb_cell_center), Paragraph("53.15% / 100.00%", tb_cell_center), Paragraph("0.6941 | 2,293 false alarms", tb_cell)],
        [Paragraph("Decision Tree Baseline (d=4)", tb_cell), Paragraph("79.12%", tb_cell_center), Paragraph("89.61% / 68.67%", tb_cell_center), Paragraph("0.7775 | 815 missed (FN)", tb_cell)],
        [Paragraph("Logistic Regression (Linear)", tb_cell), Paragraph("82.00%", tb_cell_center), Paragraph("86.32% / 78.59%", tb_cell_center), Paragraph("0.8227 | 557 FN (324 FP)", tb_cell)],
        [Paragraph("<b>ANN Pipeline (MLP 64, 32)</b>", tb_cell), Paragraph("<b>82.82% (#1)</b>", tb_cell_center), Paragraph("88.23% / 78.09%", tb_cell_center), Paragraph("<b>0.8285 (#1) | 570 FN (-53.66%)</b>", tb_cell)],
    ]
    t_s5_tbl = Table(s5_tbl_data, colWidths=[3.0 * inch, 2.2 * inch, 2.8 * inch, 3.8 * inch])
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

    c5_1 = make_card("Widened 5-Model & 7-Module Rigor", [
        ("Identical Test Rows", "All 5 methods evaluated on identical 4,894 held-out test rows (4,318 unseen students, 0% overlap)."),
        ("Module Subgroups", "ANN beats Threshold Baseline F1 across 6 of 7 independent course modules (AAA through FFF).")
    ], width_inch=5.8, height_inch=1.8)

    c5_2 = make_card("Key Quantitative Takeaway", [
        ("Highest Accuracy & F1", "ANN outperforms Logistic Regression (+0.82% acc, 53 fewer false alarms), Decision Tree, and Threshold rule."),
        ("53.66% Fewer Missed Students", "ANN cuts false negatives from 1,230 to 570 using combined grades + VLE engagement.")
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
        ("Normal Case (Row 0)", "STU-6516 (AAA, 2013J, score 76.5%, clicks 587) -> Class 0 (Lower Risk), prob 6.21%."),
        ("Boundary Cases", "All 4 assessment scores = 0.0% -> Class 1, prob 89.37%; assessment_average = 100.0% -> Class 0, prob 4.19%."),
        ("Invalid & Fractional Guard", "Score = 105.0% -> range error; count = 1.5 -> whole-number error; prediction safely withheld."),
        ("Automated Unit Tests", "python -m unittest -v test_product_predict -> 10/10 unit tests passed (OK)."),
        ("Widened Independent Check", "14/14 independent validation/test/boundary cases & malformed-CSV checks PASS (step8_independent_comparison.csv).")
    ], width_inch=5.9, height_inch=3.6)

    t_s7 = Table([[left_img, c7_right]], colWidths=[5.8 * inch, 6.0 * inch])
    t_s7.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story.append(t_s7)
    story.append(Spacer(1, 10))

    demo_seq = Table([[Paragraph("<b>Live Demonstration Sequence for 6 December Viva:</b> 1. Load existing example -> 2. Predict (Class 0, 6.21%) -> 3. Export CSV -> 4. Reject invalid score (105%) & fractional count (1.5).", ParagraphStyle("SeqBot", fontName="Helvetica", fontSize=10.5, leading=14, textColor=DARK_TEXT))]], colWidths=[11.8 * inch])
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
        ("Performance Superiority", "The ANN achieves 82.82% test accuracy and 0.8285 F1, ranking #1 across all 5 tested models."),
        ("53.66% Fewer Missed Students", "Cuts false negatives from 1,230 to 570, ensuring early intervention reaches at-risk learners."),
        ("Multi-Modal Advantage", "Combines clickstream engagement with grades to detect disengagement before exam failure.")
    ])
    c8_2 = make_card("2. Individual Contributions (NeuroNexus)", [
        ("NUKA DEVASHMITHA REDDY (Lead)", "GroupShuffleSplit data isolation (0% overlap) & pre-prediction submission cutoff checks."),
        ("Widened Modeling", "Trained ANN MLPClassifier; benchmarked 5 models + 7 module subgroups on identical test splits."),
        ("UI & Strict Validation", "Built Streamlit UI, integer/fractional input guard, 10 unit tests, and 14-case parity checker."),
        ("Viva & Handover", "Completed PDF report, 8-slide deck, and LinkedIn showcase for 6 December 2026 viva.")
    ])
    c8_3 = make_card("3. Future Directions (Beyond Capstone)", [
        ("Sequential Modeling", "Incorporate recurrent neural architectures (LSTM / GRU) to model temporal trajectories of daily VLE clicks."),
        ("Unstructured Text Data", "Integrate Natural Language Processing (NLP) on discussion forum sentiment and query urgency."),
        ("Live LMS Integration", "Build direct LTI (Learning Tools Interoperability) plugins for Canvas and Moodle platforms.")
    ])
    c8_4 = make_card("4. Verification Evidence & References", [
        ("Deliverables Ready", "Final Report (report/final_report.pdf & .md), 8-slide PPTX & PDF, working Streamlit UI, and 10 unit tests."),
        ("Key References", "1. Kuzilek et al. (2017) Open University Learning Analytics Dataset (OULAD), Scientific Data."),
        ("Library Citations", "2. Pedregosa et al. (2011) Scikit-learn; Streamlit UI Framework; Galgotias Capstone Portal."),
        ("Public Codebase", "GitHub: github.com/devashmitha1308/Academic-Intervention-System (step-8-final-demo)")
    ])
    t_s8 = Table([[c8_1, c8_2], [Spacer(1, 6), Spacer(1, 6)], [c8_3, c8_4]], colWidths=[5.9 * inch, 5.9 * inch])
    t_s8.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(t_s8)

    doc.build(story, canvasmaker=PresentationCanvas)
    print(f"SUCCESS: Generated 8-slide Presentation PDF at {pdf_path}")


if __name__ == "__main__":
    build_pdf_presentation()
