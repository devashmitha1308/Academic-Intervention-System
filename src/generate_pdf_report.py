"""
Script to generate the official publication-quality Final Project Report PDF
for SC03 Student Performance and Academic Intervention System (Team NeuroNexus).
Follows Galgotias University format and includes all 11 required sections.
"""

from pathlib import Path
from reportlab.lib.pagesizes import letter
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
    KeepTogether,
    HRFlowable,
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """Canvas that computes total pages dynamically for 'Page X of Y' footers."""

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
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#425A70"))

        # Running header (on pages after cover/page 1)
        if self._pageNumber > 1:
            self.drawString(
                54,
                750,
                "SC03 — Student Performance & Academic Intervention System | Final Report",
            )
            self.setStrokeColor(colors.HexColor("#D2E1F0"))
            self.setLineWidth(0.5)
            self.line(54, 744, 558, 744)

        # Running footer
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(558, 36, page_text)
        self.drawString(
            54,
            36,
            "Galgotias University | Team NeuroNexus (Section 32) | Faculty Guide: Bipul Kumar Shahi",
        )
        self.setStrokeColor(colors.HexColor("#D2E1F0"))
        self.setLineWidth(0.5)
        self.line(54, 48, 558, 48)
        self.restoreState()


def generate_pdf():
    pdf_path = Path("report/final_report.pdf")
    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54,
    )

    styles = getSampleStyleSheet()

    # Custom palette
    NAVY = colors.HexColor("#11304A")
    SAPPHIRE = colors.HexColor("#125A97")
    SLATE = colors.HexColor("#425A70")
    DARK_TEXT = colors.HexColor("#222831")
    LIGHT_BG = colors.HexColor("#F5F8FC")
    BORDER_CLR = colors.HexColor("#D2E1F0")
    HEADER_BG = colors.HexColor("#E6F0FA")

    # Typography styles
    styles.add(
        ParagraphStyle(
            "DocTitle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=26,
            textColor=NAVY,
            spaceAfter=6,
        )
    )

    styles.add(
        ParagraphStyle(
            "DocSubTitle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=17,
            textColor=SAPPHIRE,
            spaceAfter=14,
        )
    )

    styles.add(
        ParagraphStyle(
            "SectionHeader",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=17,
            textColor=NAVY,
            spaceBefore=14,
            spaceAfter=6,
            keepWithNext=True,
        )
    )

    styles.add(
        ParagraphStyle(
            "SubSectionHeader",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10.5,
            leading=14,
            textColor=SAPPHIRE,
            spaceBefore=8,
            spaceAfter=4,
            keepWithNext=True,
        )
    )

    styles.add(
        ParagraphStyle(
            "ReportBody",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13.5,
            textColor=DARK_TEXT,
            spaceAfter=6,
        )
    )

    styles.add(
        ParagraphStyle(
            "BulletText",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=13,
            textColor=DARK_TEXT,
            leftIndent=12,
            spaceAfter=3,
        )
    )

    styles.add(
        ParagraphStyle(
            "MetaLabel",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=12,
            textColor=NAVY,
        )
    )

    styles.add(
        ParagraphStyle(
            "MetaVal",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            textColor=DARK_TEXT,
        )
    )

    styles.add(
        ParagraphStyle(
            "TableHeader",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.5,
            leading=11,
            textColor=colors.white,
            alignment=1,
        )
    )

    styles.add(
        ParagraphStyle(
            "TableCell",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=8,
            leading=10.5,
            textColor=DARK_TEXT,
        )
    )

    styles.add(
        ParagraphStyle(
            "TableCellCenter",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=8,
            leading=10.5,
            textColor=DARK_TEXT,
            alignment=1,
        )
    )

    story = []

    # 1. Header with Galgotias Logo
    logo_path = Path("presentation/assets/galgotias_logo.jpg")
    if logo_path.exists():
        story.append(Image(str(logo_path), width=2.4 * inch, height=0.48 * inch))
        story.append(Spacer(1, 10))

    story.append(
        Paragraph(
            "Student Performance & Academic Intervention System",
            styles["DocTitle"],
        )
    )
    story.append(
        Paragraph(
            "Final Capstone Project Report — Soft Computing (SC03)",
            styles["DocSubTitle"],
        )
    )
    story.append(
        HRFlowable(
            width="100%",
            thickness=1.5,
            color=SAPPHIRE,
            spaceBefore=0,
            spaceAfter=10,
        )
    )

    # Metadata Summary Box
    meta_data = [
        [
            Paragraph("<b>Project Code & Title:</b>", styles["MetaLabel"]),
            Paragraph("SC03 — Student Performance and Academic Intervention System", styles["MetaVal"]),
        ],
        [
            Paragraph("<b>Team Name & Leader:</b>", styles["MetaLabel"]),
            Paragraph("NUKA DEVASHMITHA REDDY (Team Leader, NeuroNexus), Section 32", styles["MetaVal"]),
        ],
        [
            Paragraph("<b>Institution & Course:</b>", styles["MetaLabel"]),
            Paragraph("Galgotias University | Soft Computing Capstone Project", styles["MetaVal"]),
        ],
        [
            Paragraph("<b>Faculty Guide:</b>", styles["MetaLabel"]),
            Paragraph("Bipul Kumar Shahi", styles["MetaVal"]),
        ],
        [
            Paragraph("<b>Active Git Branch:</b>", styles["MetaLabel"]),
            Paragraph("step-7-final-documentation", styles["MetaVal"]),
        ],
        [
            Paragraph("<b>Public Repository:</b>", styles["MetaLabel"]),
            Paragraph("https://github.com/devashmitha1308/Academic-Intervention-System", styles["MetaVal"]),
        ],
    ]

    meta_table = Table(meta_data, colWidths=[1.8 * inch, 5.2 * inch])
    meta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
                ("BOX", (0, 0), (-1, -1), 0.5, BORDER_CLR),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(meta_table)
    story.append(Spacer(1, 12))

    # SECTION 1
    story.append(Paragraph("1. Project and Author", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "This final report presents the implementation and empirical evaluation of project "
            "<b>SC03: Student Performance and Academic Intervention System</b>, developed by "
            "<b>NUKA DEVASHMITHA REDDY (Team Leader, NeuroNexus)</b> under the faculty guidance of <b>Bipul Kumar Shahi</b> "
            "at Galgotias University for Section 32. All code, datasets, unit tests, models, and presentation "
            "materials are maintained in the public GitHub repository at "
            "<code>https://github.com/devashmitha1308/Academic-Intervention-System</code> under active "
            "branches <code>step-7-final-documentation</code> and <code>step-8-final-demo</code>.",
            styles["ReportBody"],
        )
    )

    # SECTION 2
    story.append(Paragraph("2. Problem and Intended User", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "<b>Problem Statement:</b> In blended and distance higher education, identifying learners who are "
            "falling behind frequently occurs after mid-semester examinations or course withdrawal deadlines. "
            "Effective academic retention requires automated early screening that alerts faculty mentors "
            "during the initial weeks of study so that personalized academic assistance can be deployed in time.",
            styles["ReportBody"],
        )
    )
    story.append(
        Paragraph(
            "<b>Intended Users and Operational Setting:</b> The system is built for <b>faculty mentors, academic advisors, "
            "and course coordinators</b>. Mentors inspect early indicators up to Day 90 of the semester during regular advising "
            "cycles to trigger proactive outreach.",
            styles["ReportBody"],
        )
    )
    story.append(
        Paragraph(
            "<b>Ethical Boundary & Responsible Use:</b> The software is strictly an advisory decision-support tool. "
            "It is explicitly programmed not to certify academic competence, guarantee exam outcomes, or automate "
            "punitive administrative sanctions against students.",
            styles["ReportBody"],
        )
    )

    # SECTION 3
    story.append(Paragraph("3. Inputs and Output Schema", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "The system ingests 20 student indicators categorized into Course Demographics, Academic Performance, "
            "and Virtual Learning Environment (VLE) Engagement, producing calibrated risk classifications, probabilities, "
            "actionable mentoring advice, and an audit CSV export:",
            styles["ReportBody"],
        )
    )

    input_data = [
        [
            Paragraph("Category", styles["TableHeader"]),
            Paragraph("Field Name", styles["TableHeader"]),
            Paragraph("Type / Range", styles["TableHeader"]),
            Paragraph("Description", styles["TableHeader"]),
        ],
        [
            Paragraph("Demographics", styles["TableCell"]),
            Paragraph("code_module, code_presentation, gender, region, highest_education, imd_band, age_band, disability, num_of_prev_attempts, studied_credits", styles["TableCell"]),
            Paragraph("Categorical & Integer >= 0", styles["TableCellCenter"]),
            Paragraph("Student background, module cohort, prior qualifications, and enrollment credits.", styles["TableCell"]),
        ],
        [
            Paragraph("Academic Scores", styles["TableCell"]),
            Paragraph("assessment_average, assessment_count, assessment_max, assessment_min, assessment_weighted_average", styles["TableCell"]),
            Paragraph("Float [0.0, 100.0] & Count >= 0", styles["TableCellCenter"]),
            Paragraph("Early assignment marks submitted on or before Day 90.", styles["TableCell"]),
        ],
        [
            Paragraph("VLE Activity", styles["TableCell"]),
            Paragraph("total_clicks, average_clicks, maximum_clicks, active_days, unique_resources", styles["TableCell"]),
            Paragraph("Numeric >= 0", styles["TableCellCenter"]),
            Paragraph("Online learning interactions and platform engagement up to Day 90.", styles["TableCell"]),
        ],
    ]
    t_inputs = Table(input_data, colWidths=[1.2 * inch, 2.8 * inch, 1.4 * inch, 1.6 * inch])
    t_inputs.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), SAPPHIRE),
                ("BOX", (0, 0), (-1, -1), 0.5, BORDER_CLR),
                ("GRID", (0, 0), (-1, -1), 0.5, BORDER_CLR),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(t_inputs)
    story.append(Spacer(1, 8))

    # SECTION 4
    story.append(Paragraph("4. Data and Assumptions", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "<b>Dataset Source & Scale:</b> Built on the Open University Learning Analytics Dataset (OULAD), comprising "
            "32,593 registrations across 28,785 unique students. The prediction cutoff is set strictly at <b>Day 90</b>.",
            styles["ReportBody"],
        )
    )
    story.append(
        Paragraph(
            "<b>Pre-Prediction Date Information Availability Check:</b> To eliminate temporal data leakage, our cleaning pipeline "
            "audits both scheduled dates and actual student submission timestamps: "
            "<code>(date >= 0) & (date <= 90) & (date_submitted <= 90)</code>. Late submissions turned in after Day 90 "
            "(2,056 raw records) are strictly excluded because they were not available at prediction time. Valid pre-cutoff TMA/CMA records: <b>62,585</b>.",
            styles["ReportBody"],
        )
    )
    story.append(
        Paragraph(
            "<b>Strict Student-Level Isolation (GroupShuffleSplit):</b> Because 12.3% of students take multiple modules, naive row-level "
            "splitting leaks student profiles. We implemented <code>GroupShuffleSplit</code> on <code>id_student</code>. Audited results:",
            styles["ReportBody"],
        )
    )

    split_data = [
        [
            Paragraph("Split Partition", styles["TableHeader"]),
            Paragraph("Registrations", styles["TableHeader"]),
            Paragraph("Unique Students", styles["TableHeader"]),
            Paragraph("Cross-Split Overlap", styles["TableHeader"]),
            Paragraph("Purpose", styles["TableHeader"]),
        ],
        [
            Paragraph("Training Split", styles["TableCell"]),
            Paragraph("22,842 (70.1%)", styles["TableCellCenter"]),
            Paragraph("20,149", styles["TableCellCenter"]),
            Paragraph("<b>0 students (0.00%)</b>", styles["TableCellCenter"]),
            Paragraph("Pipeline transformation & ANN weight training", styles["TableCell"]),
        ],
        [
            Paragraph("Validation Split", styles["TableCell"]),
            Paragraph("4,857 (14.9%)", styles["TableCellCenter"]),
            Paragraph("4,318", styles["TableCellCenter"]),
            Paragraph("<b>0 students (0.00%)</b>", styles["TableCellCenter"]),
            Paragraph("Hyperparameter tuning & early stopping", styles["TableCell"]),
        ],
        [
            Paragraph("Held-Out Test", styles["TableCell"]),
            Paragraph("4,894 (15.0%)", styles["TableCellCenter"]),
            Paragraph("4,318", styles["TableCellCenter"]),
            Paragraph("<b>0 students (0.00%)</b>", styles["TableCellCenter"]),
            Paragraph("Final unbiased comparative evaluation", styles["TableCell"]),
        ],
    ]
    t_split = Table(split_data, colWidths=[1.4 * inch, 1.2 * inch, 1.2 * inch, 1.4 * inch, 1.8 * inch])
    t_split.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), SAPPHIRE),
                ("BOX", (0, 0), (-1, -1), 0.5, BORDER_CLR),
                ("GRID", (0, 0), (-1, -1), 0.5, BORDER_CLR),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(t_split)
    story.append(Spacer(1, 8))

    # SECTION 5
    story.append(Paragraph("5. Method Actually Implemented", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "The neural classifier is implemented as an end-to-end scikit-learn <code>Pipeline</code> containing: "
            "(1) <code>ColumnTransformer</code> with median imputation and <code>StandardScaler</code> for numeric features, and "
            "most-frequent imputation with <code>OneHotEncoder(handle_unknown='ignore')</code> for categorical features; and "
            "(2) <code>MLPClassifier</code> featuring 2 hidden layers (64 and 32 neurons, ReLU activation, Adam optimizer, early stopping). "
            "Transformers are fitted strictly on training data; runtime inference operates on frozen weights (<code>models/ann_model.pkl</code>) "
            "with zero retraining.",
            styles["ReportBody"],
        )
    )

    # SECTION 6 & 7
    story.append(Paragraph("6. Simple Baseline Alternative", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "We formulated a heuristic passing-grade cutoff baseline: <i>Classify as At-Risk (1) if <code>assessment_average <= 50.0%</code>, "
            "otherwise Lower Risk (0)</i>. Both the baseline heuristic and the ANN pipeline are evaluated on identical held-out rows.",
            styles["ReportBody"],
        )
    )

    story.append(Paragraph("7. Saved Comparison Results (Widened Benchmarks)", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "Saved results in <code>step4_comparison.csv</code>, <code>step4_extended_model_comparison.csv</code>, and "
            "<code>step4_module_subgroup_comparison.csv</code> compare the ANN against four independent baselines on identical "
            "student-isolated splits (4,857 validation and 4,894 unseen test rows). On held-out test data, the ANN ranks #1 on both "
            "Accuracy (82.82%) and F1 Score (0.8285), beating the threshold baseline in 6 of 7 course modules:",
            styles["ReportBody"],
        )
    )
    comp_data = [
        [
            Paragraph("Model (Held-Out Test)", styles["TableHeader"]),
            Paragraph("Accuracy", styles["TableHeader"]),
            Paragraph("Precision", styles["TableHeader"]),
            Paragraph("Recall", styles["TableHeader"]),
            Paragraph("F1 Score", styles["TableHeader"]),
            Paragraph("FP / FN Errors", styles["TableHeader"]),
        ],
        [
            Paragraph("Threshold Baseline (&lt;=50%)", styles["TableCell"]),
            Paragraph("72.74%", styles["TableCellCenter"]),
            Paragraph("<b>92.95%</b>", styles["TableCellCenter"]),
            Paragraph("52.71%", styles["TableCellCenter"]),
            Paragraph("0.6727", styles["TableCellCenter"]),
            Paragraph("104 FP / 1,230 FN", styles["TableCellCenter"]),
        ],
        [
            Paragraph("Majority Dummy", styles["TableCell"]),
            Paragraph("53.15%", styles["TableCellCenter"]),
            Paragraph("53.15%", styles["TableCellCenter"]),
            Paragraph("<b>100.00%</b>", styles["TableCellCenter"]),
            Paragraph("0.6941", styles["TableCellCenter"]),
            Paragraph("2,293 FP / 0 FN", styles["TableCellCenter"]),
        ],
        [
            Paragraph("Decision Tree (max_depth=4)", styles["TableCell"]),
            Paragraph("79.12%", styles["TableCellCenter"]),
            Paragraph("89.61%", styles["TableCellCenter"]),
            Paragraph("68.67%", styles["TableCellCenter"]),
            Paragraph("0.7775", styles["TableCellCenter"]),
            Paragraph("207 FP / 815 FN", styles["TableCellCenter"]),
        ],
        [
            Paragraph("Logistic Regression", styles["TableCell"]),
            Paragraph("82.00%", styles["TableCellCenter"]),
            Paragraph("86.32%", styles["TableCellCenter"]),
            Paragraph("78.59%", styles["TableCellCenter"]),
            Paragraph("0.8227", styles["TableCellCenter"]),
            Paragraph("324 FP / 557 FN", styles["TableCellCenter"]),
        ],
        [
            Paragraph("<b>ANN Pipeline (MLP 64, 32)</b>", styles["TableCell"]),
            Paragraph("<b>82.82%</b>", styles["TableCellCenter"]),
            Paragraph("88.23%", styles["TableCellCenter"]),
            Paragraph("78.09%", styles["TableCellCenter"]),
            Paragraph("<b>0.8285</b>", styles["TableCellCenter"]),
            Paragraph("<b>271 FP / 570 FN (-53.66% FN)</b>", styles["TableCellCenter"]),
        ],
    ]
    t_comp = Table(comp_data, colWidths=[1.7 * inch, 0.85 * inch, 0.85 * inch, 0.85 * inch, 0.85 * inch, 1.9 * inch])
    t_comp.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), SAPPHIRE),
                ("BOX", (0, 0), (-1, -1), 0.5, BORDER_CLR),
                ("GRID", (0, 0), (-1, -1), 0.5, BORDER_CLR),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    story.append(t_comp)
    story.append(Spacer(1, 8))

    # SECTION 8
    story.append(Paragraph("8. Results, Errors and Limitations", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "<b>Error Trade-off:</b> The ANN cuts False Negatives by 53.66% (from 1,230 to 570 on test data). "
            "In higher education, failing to identify an at-risk student carries high educational cost. Conversely, the 271 False Positives "
            "represent students who ultimately passed; in practice, a false alarm triggers a helpful mentoring check-in, causing minimal friction. "
            "<br/><b>Limitations:</b> Day 90 truncation cannot anticipate second-half personal/medical crises. Institutional transfer to "
            "in-person universities requires local recalibration of clickstream weights.",
            styles["ReportBody"],
        )
    )

    # SECTION 9
    story.append(Paragraph("9. Working UI and Testing", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "The interactive Streamlit app (<code>app.py</code>) provides 1-click sample loading, whole-integer enforcement on count/credit fields, "
            "percentage bounds checking, risk meters, and CSV export. "
            "<br/><b>Automated Test Suite (<code>test_product_predict.py</code>):</b> 10 unit tests verify normal parsing, 0% and 100% boundaries, "
            "fractional integer rejection, negative rejection, missing features, invalid strings, end-to-end inference, disengaged profiles, "
            "unseen categorical resilience, and malformed CSV rejection in the comparison checker (10/10 OK). "
            "<br/><b>Widened Independent Comparison:</b> CLI reference and UI CSV export match on Row 0 (Class 0, 6.21%), and "
            "<code>compare_independent_cases.py</code> confirms 14/14 independent validation, test, and boundary scenarios match 100%.",
            styles["ReportBody"],
        )
    )

    # SECTION 10 & 11
    story.append(Paragraph("10. Limits and Conclusion", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "The SC03 system demonstrates that combining early grades with online engagement using an Artificial Neural Network achieves "
            "82.82% accuracy and reduces missed struggling students by 53.66%. It provides a reliable, ethical early-warning foundation for educators.",
            styles["ReportBody"],
        )
    )

    story.append(Paragraph("11. Contributions and References", styles["SectionHeader"]))
    story.append(
        Paragraph(
            "<b>Team NeuroNexus Contributions (NUKA DEVASHMITHA REDDY):</b> Designed problem scope and schema (Step 1); implemented zero-leakage "
            "<code>GroupShuffleSplit</code> and pre-prediction submission cutoff checks (Step 2); trained and evaluated MLPClassifier neural pipeline (Step 3); "
            "widened baseline and 7-module subgroup comparisons (Step 4); built Streamlit UI, fractional-input rejection, 10 automated unit tests, and screenshots (Step 5); "
            "executed 10 testing procedures and 14-case independent parity checks (Step 6); authored final report PDF/MD and 8-slide deck (Step 7); "
            "conducted final demonstration rehearsal, LinkedIn project showcase, and handover for the <b>6 December 2026</b> viva (Step 8).<br/>"
            "<b>References:</b> (1) Kuzilek et al. (2017), Open University Learning Analytics Dataset, <i>Scientific Data</i>; "
            "(2) Pedregosa et al. (2011), Scikit-learn; (3) Streamlit Framework Docs; (4) Galgotias Soft Computing Capstone Guide.",
            styles["ReportBody"],
        )
    )

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"SUCCESS: Generated publication-quality PDF report at {pdf_path}")


if __name__ == "__main__":
    generate_pdf()
