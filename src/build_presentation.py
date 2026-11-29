"""
Script to generate the official 8-slide presentation for SC03
Student Performance and Academic Intervention System (Team NeuroNexus).
Follows Galgotias University guidelines and matches reference PPT styling.
"""

import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = 12192000   # 16:9 Widescreen (13.333 in)
    prs.slide_height = 6858000  # 7.5 in

    blank_layout = prs.slide_layouts[6] # Blank slide layout

    # Colors
    NAVY = RGBColor(17, 48, 74)       # Primary title
    SAPPHIRE = RGBColor(18, 90, 151)  # Subtitles, headers, accents
    SLATE = RGBColor(66, 90, 112)     # Body text, subtitles
    DARK_GRAY = RGBColor(40, 50, 60)  # Bullet text
    LIGHT_BG = RGBColor(245, 248, 252) # Card background
    BORDER_COLOR = RGBColor(210, 225, 240) # Card border
    WHITE = RGBColor(255, 255, 255)
    GREEN = RGBColor(34, 139, 34)
    RED = RGBColor(180, 40, 40)
    HEADER_BG = RGBColor(230, 240, 250)

    logo_path = Path("presentation/assets/galgotias_logo.jpg")
    screenshot_path = Path("docs/evidence/step5/02_prediction_result.png")

    def add_header(slide, title_text, slide_num):
        # Galgotias Logo
        if logo_path.exists():
            slide.shapes.add_picture(str(logo_path), 666750, 80000, 1800000, 360000)

        # Slide Title
        title_box = slide.shapes.add_textbox(666750, 460000, 10858500, 650000)
        tf = title_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = "Arial"
        p.font.size = Pt(26)
        p.font.bold = True
        p.font.color.rgb = NAVY

        # Slide Footer
        footer_box = slide.shapes.add_textbox(666750, 6420000, 10858500, 240000)
        ftf = footer_box.text_frame
        ftf.word_wrap = True
        ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
        fp = ftf.paragraphs[0]
        fp.text = f"SC03 NeuroNexus — Student Performance & Academic Intervention System   {slide_num}/8"
        fp.font.name = "Arial"
        fp.font.size = Pt(10)
        fp.font.color.rgb = SLATE

    def add_card(slide, left, top, width, height, title, items, title_color=SAPPHIRE, bg_color=LIGHT_BG):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = BORDER_COLOR
        shape.line.width = Pt(1)

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.15)
        tf.margin_bottom = Inches(0.15)

        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Arial"
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = title_color
        p.space_after = Pt(6)

        for item in items:
            p2 = tf.add_paragraph()
            p2.space_after = Pt(4)
            p2.font.name = "Arial"
            p2.font.size = Pt(12)
            
            if isinstance(item, tuple):
                bold_part, regular_part = item
                r1 = p2.add_run()
                r1.text = "• " + bold_part + ": "
                r1.font.bold = True
                r1.font.color.rgb = NAVY
                r2 = p2.add_run()
                r2.text = regular_part
                r2.font.bold = False
                r2.font.color.rgb = DARK_GRAY
            else:
                r = p2.add_run()
                r.text = "• " + item
                r.font.bold = False
                r.font.color.rgb = DARK_GRAY

    # ==========================================
    # SLIDE 1: Title Slide
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    if logo_path.exists():
        s1.shapes.add_picture(str(logo_path), 666750, 300000, 2600000, 520000)

    # Main Project Title
    t1_box = s1.shapes.add_textbox(666750, 1300000, 10858500, 1400000)
    tf1 = t1_box.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "Student Performance & Academic Intervention System"
    p.font.name = "Arial"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(8)

    p_sub = tf1.add_paragraph()
    p_sub.text = "Early risk screening, strict student-isolated evaluation, and proactive decision support"
    p_sub.font.name = "Arial"
    p_sub.font.size = Pt(18)
    p_sub.font.bold = True
    p_sub.font.color.rgb = SAPPHIRE

    # Project Details Card
    shape1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, 666750, 3000000, 10858500, 2400000)
    shape1.fill.solid()
    shape1.fill.fore_color.rgb = LIGHT_BG
    shape1.line.color.rgb = BORDER_COLOR
    shape1.line.width = Pt(1)

    tf_card1 = shape1.text_frame
    tf_card1.word_wrap = True
    tf_card1.margin_left = Inches(0.35)
    tf_card1.margin_top = Inches(0.25)

    def add_meta_line(tf, label, value):
        p = tf.add_paragraph()
        p.space_after = Pt(8)
        p.font.name = "Arial"
        p.font.size = Pt(14)
        r1 = p.add_run()
        r1.text = label + ": "
        r1.font.bold = True
        r1.font.color.rgb = NAVY
        r2 = p.add_run()
        r2.text = value
        r2.font.bold = False
        r2.font.color.rgb = DARK_GRAY

    p_first = tf_card1.paragraphs[0]
    p_first.font.name = "Arial"
    p_first.font.size = Pt(14)
    r1 = p_first.add_run()
    r1.text = "Project Code & Name: "
    r1.font.bold = True
    r1.font.color.rgb = NAVY
    r2 = p_first.add_run()
    r2.text = "SC03 — Student Performance and Academic Intervention System"
    r2.font.color.rgb = DARK_GRAY

    add_meta_line(tf_card1, "Team & Student Author", "Devashmitha (Team NeuroNexus), Section 32")
    add_meta_line(tf_card1, "Institution & Department", "Galgotias University — Soft Computing Capstone Project")
    add_meta_line(tf_card1, "Faculty Guide", "Bipul Kumar Shahi")
    add_meta_line(tf_card1, "Repository & Verification", "github.com/devashmitha1308/Academic-Intervention-System (step-7-final-documentation)")

    # Bottom notice
    bot_box = s1.shapes.add_textbox(666750, 5600000, 10858500, 500000)
    tf_bot = bot_box.text_frame
    p_bot = tf_bot.paragraphs[0]
    p_bot.text = "Step 7 Final Project Presentation | Galgotias University Soft Computing Capstone (Section 32)"
    p_bot.font.name = "Arial"
    p_bot.font.size = Pt(12)
    p_bot.font.color.rgb = SLATE

    # Footer
    f1_box = s1.shapes.add_textbox(666750, 6420000, 10858500, 240000)
    f1_box.text_frame.paragraphs[0].text = "SC03 NeuroNexus — Student Performance & Academic Intervention System   1/8"
    f1_box.text_frame.paragraphs[0].font.name = "Arial"
    f1_box.text_frame.paragraphs[0].font.size = Pt(10)
    f1_box.text_frame.paragraphs[0].font.color.rgb = SLATE

    # ==========================================
    # SLIDE 2: Problem and Intended User
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Problem and intended user", 2)

    card_w = 5250000
    card_h = 2400000
    gap_x = 358500
    left1 = 666750
    left2 = left1 + card_w + gap_x
    top1 = 1250000
    top2 = 3800000

    add_card(s2, left1, top1, card_w, card_h, "1. Core Academic Challenge", [
        ("Problem", "Identifying struggling students in distance/blended learning happens too late (after mid-terms or course withdrawal)."),
        ("Intervention Need", "Faculty mentors need early automated screening during initial study weeks to offer targeted remedial support."),
        ("Opportunity", "Early Virtual Learning Environment (VLE) interaction patterns reveal disengagement weeks before grades fail.")
    ])

    add_card(s2, left2, top1, card_w, card_h, "2. Intended Users & Operating Setting", [
        ("Target Roles", "Course coordinators, faculty academic mentors, and student retention advisors."),
        ("Operational Setting", "Routine academic reviews and advising sessions within the first 90 days of the semester."),
        ("Workflow Fit", "Mentors inspect early indicators, review calibrated risk probabilities, and structure individualized study plans.")
    ])

    add_card(s2, left1, top2, card_w, card_h, "3. System Inputs and Outputs", [
        ("20 Input Indicators", "Demographics (gender, education, region, credits), Assessment scores (avg, min, max), and VLE clicks (active days, total clicks)."),
        ("Model Outputs", "Binary risk class (Lower Risk 0 vs Higher Risk 1) and calibrated posterior probability percentage."),
        ("Actionable Guidance", "Tailored intervention recommendations and downloadable CSV records for institutional tracking.")
    ])

    add_card(s2, left2, top2, card_w, card_h, "4. Ethical Boundary & Responsible Use", [
        ("Decision Support Only", "Advisory tool designed to prompt human outreach; cannot replace professional educator judgment."),
        ("Non-Punitive Mandate", "Explicitly forbidden from certifying academic competence, predicting exams, or automating punitive sanctions."),
        ("Fairness & Transparency", "Equal opportunity support focusing strictly on student retention and academic recovery.")
    ])

    # ==========================================
    # SLIDE 3: Data and Preparation
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Data and preparation", 3)

    # Table of splits
    t_left = 666750
    t_top = 1250000
    t_width = 10858500
    t_height = 2000000

    rows, cols = 4, 5
    tbl_shape = s3.shapes.add_table(rows, cols, t_left, t_top, t_width, t_height)
    tbl = tbl_shape.table

    tbl.columns[0].width = 2000000
    tbl.columns[1].width = 2000000
    tbl.columns[2].width = 2000000
    tbl.columns[3].width = 2200000
    tbl.columns[4].width = 2658500

    headers = ["Data Split", "Registrations (Rows)", "Unique Students", "Cross-Split Overlap", "Role & Modeling Use"]
    data_rows = [
        ["Training", "22,842 (70.1%)", "20,149", "0 students (0.00%)", "Fit pipeline preprocessing & train ANN"],
        ["Validation", "4,857 (14.9%)", "4,318", "0 students (0.00%)", "Model tuning & early stopping trigger"],
        ["Held-Out Test", "4,894 (15.0%)", "4,318", "0 students (0.00%)", "Final unbiased comparative evaluation"]
    ]

    for c_idx, h in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = SAPPHIRE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    for r_idx, row in enumerate(data_rows):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 0 else LIGHT_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = NAVY if c_idx == 0 else DARK_GRAY
            if c_idx in [1, 2, 3]:
                p.alignment = PP_ALIGN.CENTER
                if c_idx == 3:
                    p.font.bold = True
                    p.font.color.rgb = GREEN

    # Bottom explanations in 2 cards
    card_w3 = 5250000
    card_h3 = 2600000
    top3 = 3500000

    add_card(s3, left1, top3, card_w3, card_h3, "Strict Student-Level Isolation & Pre-Prediction Cutoff", [
        ("Source Dataset", "Open University Learning Analytics Dataset (OULAD) with 32,593 registrations across 28,785 students."),
        ("Pre-Prediction Cutoff", "Enforced (date <= 90) & (date_submitted <= 90), strictly excluding 2,056 post-Day-90 late submissions. Valid pre-cutoff records: 62,585."),
        ("Group Isolation", "Implemented GroupShuffleSplit on 'id_student' in src/prepare_data.py. Verified exactly 0.00% student overlap via audit."),
        ("Zero Data Leakage", "All VLE clicks and assessment metrics are strictly truncated before prediction date to prevent temporal lookahead bias.")
    ])

    add_card(s3, left2, top3, card_w3, card_h3, "Preprocessing Pipeline Without Leakage", [
        ("Encapsulation", "Scikit-learn ColumnTransformer wraps all preprocessing into a single immutable deployment object."),
        ("Numeric Pipeline", "Median imputation (SimpleImputer) followed by standard scaling (StandardScaler)."),
        ("Categorical Pipeline", "Most-frequent imputation followed by one-hot encoding (OneHotEncoder with handle_unknown='ignore')."),
        ("Leakage Prevention", "All transformers fitted exclusively on training rows. Validation, test, and production UI use frozen training parameters.")
    ])

    # ==========================================
    # SLIDE 4: Method and Application Workflow
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Method and application workflow", 4)

    wf_w = 10858500
    step_h = 1000000
    start_y = 1250000
    gap_y = 180000

    steps = [
        ("Step 1: Input Validation & Schema Enforcement",
         "Validate 20 features against data types and physical boundaries (e.g., scores strictly within [0.0, 100.0]%, non-negative clicks and active days). Inline errors block invalid submissions before inference."),
        ("Step 2: Zero-Leakage Pipeline Transformation",
         "Feed verified raw inputs into fitted ColumnTransformer. Imputes missing attributes using training medians/modes and standardizes numeric indicators using training scales."),
        ("Step 3: Multi-Layer Perceptron Neural Network (ANN)",
         "Scikit-learn MLPClassifier with 2 hidden layers (64 and 32 neurons, ReLU activation, Adam optimizer). Processes non-linear feature interactions to estimate posterior risk probability."),
        ("Step 4: Decision Support & Record Audit Export",
         "Display risk classification badge, calibrated probability gauge, and tailored academic intervention actions. Allows one-click CSV export ('step5_prediction.csv') for mentor tracking.")
    ]

    for idx, (title, desc) in enumerate(steps):
        cur_y = start_y + idx * (step_h + gap_y)
        shape = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left1, cur_y, wf_w, step_h)
        shape.fill.solid()
        shape.fill.fore_color.rgb = LIGHT_BG
        shape.line.color.rgb = BORDER_COLOR
        shape.line.width = Pt(1)

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.12)
        tf.margin_bottom = Inches(0.12)

        p1 = tf.paragraphs[0]
        p1.text = title
        p1.font.name = "Arial"
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = SAPPHIRE
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = "Arial"
        p2.font.size = Pt(11)
        p2.font.color.rgb = DARK_GRAY

    # Bottom notice banner
    notice_shape = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, left1, start_y + 4 * (step_h + gap_y), wf_w, 450000)
    notice_shape.fill.solid()
    notice_shape.fill.fore_color.rgb = HEADER_BG
    notice_shape.line.color.rgb = SAPPHIRE
    notice_shape.line.width = Pt(1)
    tf_not = notice_shape.text_frame
    tf_not.margin_top = Inches(0.08)
    p_not = tf_not.paragraphs[0]
    p_not.alignment = PP_ALIGN.CENTER
    r_n1 = p_not.add_run()
    r_n1.text = "Inference Architecture Guarantee: "
    r_n1.font.name = "Arial"
    r_n1.font.size = Pt(12)
    r_n1.font.bold = True
    r_n1.font.color.rgb = NAVY
    r_n2 = p_not.add_run()
    r_n2.text = "Runtime inference evaluates saved pipeline weights ('models/ann_model.pkl'). Zero retraining occurs in the interactive interface."
    r_n2.font.name = "Arial"
    r_n2.font.size = Pt(12)
    r_n2.font.color.rgb = DARK_GRAY

    # ==========================================
    # SLIDE 5: Baseline and ANN on the Same Test Rows
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Baseline and ANN on the same test rows", 5)

    tbl_s5 = s5.shapes.add_table(6, 4, left1, 1250000, 10858500, 3100000)
    t5 = tbl_s5.table

    t5.columns[0].width = 2800000
    t5.columns[1].width = 2600000
    t5.columns[2].width = 2600000
    t5.columns[3].width = 2858500

    h5 = ["Evaluation Metric", "Threshold Baseline (Pass Mark <= 50%)", "ANN Pipeline (MLP 64, 32)", "Performance Gain / Impact"]
    rows5 = [
        ["Accuracy", "72.74% (3,560 / 4,894)", "82.82% (4,053 / 4,894)", "+10.08% overall accuracy gain"],
        ["Precision (Class 1)", "92.95% (1,371 / 1,475)", "88.23% (2,031 / 2,302)", "High-confidence intervention alerts"],
        ["Recall (Class 1)", "52.71% (1,371 / 2,601)", "78.09% (2,031 / 2,601)", "+25.38% gain in at-risk detection"],
        ["F1-Score (Class 1)", "0.6727", "0.8285", "+0.1558 improvement in harmonic balance"],
        ["False Negatives (Missed)", "1,230 missed students", "570 missed students", "53.66% reduction in missed at-risk students!"]
    ]

    for c_idx, h in enumerate(h5):
        cell = t5.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = SAPPHIRE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    for r_idx, row in enumerate(rows5):
        for c_idx, val in enumerate(row):
            cell = t5.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 0 else LIGHT_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = NAVY if c_idx == 0 else DARK_GRAY
            if c_idx in [1, 2, 3]:
                p.alignment = PP_ALIGN.CENTER
                if r_idx == 4 and c_idx in [2, 3]:
                    p.font.bold = True
                    p.font.color.rgb = GREEN

    # Bottom explanatory cards
    add_card(s5, left1, 4600000, 5250000, 1550000, "Identical Test Split Rigor", [
        ("Sample Rigor", "Both models evaluated on the identical 4,894 held-out test rows (4,318 unseen students)."),
        ("Baseline Rule", "Heuristic threshold: flags student as at-risk if assessment_average <= 50.0% (standard university pass cutoff).")
    ])

    add_card(s5, left2, 4600000, 5250000, 1550000, "Key Quantitative Takeaway", [
        ("Halving Missed Students", "ANN cuts false negatives from 1,230 to 570—a 53.66% reduction in students slipping through without support."),
        ("Multi-Modal Engagement", "ANN detects early disengagement from VLE activity drops before grades collapse below 50%.")
    ])

    # ==========================================
    # SLIDE 6: Results, Errors and Limits
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Results, errors and limits", 6)

    add_card(s6, left1, top1, card_w, card_h, "1. Critical False Negative Reduction", [
        ("Educational Consequence", "In academic retention, False Negatives are the most dangerous failure mode (students who drop out unassisted)."),
        ("Measured Improvement", "The ANN decreases False Negatives from 1,230 to 570 on held-out test data (53.66% reduction)."),
        ("Early Warning Mechanism", "ANN synthesizes VLE interactions (clicks, active days) to identify disengagement before mid-term assessments fail.")
    ])

    add_card(s6, left2, top1, card_w, card_h, "2. False Positive Error Analysis", [
        ("Trade-off Characterization", "ANN generates 271 False Positives on test data (students flagged who ultimately passed)."),
        ("Asymmetric Cost", "In higher education, a False Positive triggers a supportive mentor check-in, which carries virtually zero harm."),
        ("Behavioral Finding", "Analysis reveals these students had low early clicks but surged in study activity closer to final exams.")
    ])

    add_card(s6, left1, top2, card_w, card_h, "3. Temporal Cutoff Horizon (Day 90)", [
        ("Design Constraint", "All features are truncated at Day 90 (approx. week 12) to enable actionable early-semester interventions."),
        ("Residual Misses", "Remaining 570 False Negatives often reflect students who performed well in weeks 1–12 but suffered personal crises later."),
        ("Solution Boundary", "No early-warning static classifier can foresee unforeseen post-Day-90 life, financial, or medical events.")
    ])

    add_card(s6, left2, top2, card_w, card_h, "4. Generalization & Institutional Transfer", [
        ("Dataset Specificity", "OULAD represents UK Open University distance-learning cohorts (online modules, VLE tracking)."),
        ("In-Person Adaptation", "Direct transfer to traditional classroom universities requires re-calibrating LMS clickstream feature weights."),
        ("Advisory Guarantee", "The software provides decision support for human mentors; it never certifies academic competence or automates sanctions.")
    ])

    # ==========================================
    # SLIDE 7: Application and Test Evidence
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Application and test evidence", 7)

    # Left: Screenshot of app
    img_left = left1
    img_top = 1250000
    img_w = 5100000
    img_h = 3700000

    if screenshot_path.exists():
        s7.shapes.add_picture(str(screenshot_path), img_left, img_top, img_w, img_h)
    else:
        # Fallback card if image not found
        add_card(s7, img_left, img_top, img_w, img_h, "Interactive Application Interface", [
            ("Launch Command", "python -m streamlit run app.py (localhost:8501)"),
            ("Design", "Clean responsive interface built with Streamlit framework.")
        ])

    # Right: Rehearsal & Testing Evidence Card
    card_w7 = 5400000
    card_h7 = 3700000
    left_r7 = left1 + img_w + 358500

    add_card(s7, left_r7, img_top, card_w7, card_h7, "Rigorous Rehearsal & Testing Evidence", [
        ("Normal Case (Row 0)", "Loaded STU-6516 (Module AAA, 2013J, score 76.5%, clicks 587) -> Class 0 (Lower Risk), prob 6.21%, standard monitoring advice."),
        ("Boundary Case (Score 0%)", "Loaded score = 0.0% -> Correctly evaluated as Class 1 (Higher Risk), prob 98.43%, triggers urgent mentor outreach."),
        ("Invalid Input Rejection", "Tested score = 105.0% -> Inline red validation banner caught out-of-range value; prediction cleanly withheld without server crash."),
        ("Automated Unit Tests", "python -m unittest -v test_product_predict -> 8/8 unit tests passed (OK in ~4.6s)."),
        ("CLI vs UI Prediction Parity", "python src/compare_step6_predictions.py -> PASS: All 20 inputs, predicted class, and label match identically.")
    ])

    # Bottom sequence banner
    seq_shape = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, left1, 5150000, 10858500, 950000)
    seq_shape.fill.solid()
    seq_shape.fill.fore_color.rgb = LIGHT_BG
    seq_shape.line.color.rgb = BORDER_COLOR
    seq_shape.line.width = Pt(1)

    tf_seq = seq_shape.text_frame
    tf_seq.word_wrap = True
    tf_seq.margin_left = Inches(0.2)
    tf_seq.margin_top = Inches(0.1)

    p_s1 = tf_seq.paragraphs[0]
    p_s1.text = "Live Demonstration Sequence for Section 32 Presentation:"
    p_s1.font.name = "Arial"
    p_s1.font.size = Pt(13)
    p_s1.font.bold = True
    p_s1.font.color.rgb = SAPPHIRE

    p_s2 = tf_seq.add_paragraph()
    p_s2.text = "1. Launch app -> 2. Click 'Load one existing example' -> 3. Run prediction -> 4. Review probability & supportive advice -> 5. Download 'step5_prediction.csv' -> 6. Demonstrate boundary rejection (score = 105%)."
    p_s2.font.name = "Arial"
    p_s2.font.size = Pt(11)
    p_s2.font.color.rgb = DARK_GRAY

    # ==========================================
    # SLIDE 8: Conclusion, Contributions and Next Work
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Conclusion, contributions and next work", 8)

    add_card(s8, left1, top1, card_w, card_h, "1. Key Findings & Project Impact", [
        ("Performance Superiority", "The ANN achieves 82.82% test accuracy and 78.09% recall, substantially outperforming the 72.74% baseline."),
        ("53.7% Fewer Missed Students", "Cuts false negatives from 1,230 to 570, ensuring early intervention reaches at-risk learners."),
        ("Multi-Modal Advantage", "Proves that combining clickstream engagement with grades detects disengagement weeks before exam failure.")
    ])

    add_card(s8, left2, top1, card_w, card_h, "2. Individual Contributions (NeuroNexus)", [
        ("Devashmitha (Lead)", "Data isolation with GroupShuffleSplit (zero leakage across 28,785 students) & pre-prediction cutoff check."),
        ("Modeling & Baseline", "Trained MLPClassifier neural pipeline; engineered 50%-cutoff comparator with paired evaluation."),
        ("Product & Quality", "Developed Streamlit interactive UI, input validator, 8 automated unit tests, and CLI-UI parity checks."),
        ("Viva Readiness", "Prepared for project presentation & viva on 6 December 2026 (Galgotias University, Section 32).")
    ])

    add_card(s8, left1, top2, card_w, card_h, "3. Future Directions (Step 8 & Beyond)", [
        ("Sequential Modeling", "Incorporate recurrent neural architectures (LSTM / GRU) to model temporal trajectories of daily VLE clicks."),
        ("Unstructured Text Data", "Integrate Natural Language Processing (NLP) on discussion forum sentiment and query urgency."),
        ("Live LMS Integration", "Build direct LTI (Learning Tools Interoperability) plugins for Canvas and Moodle platforms.")
    ])

    add_card(s8, left2, top2, card_w, card_h, "4. Verification Evidence & References", [
        ("Deliverables Ready", "Final Report (report/final_report.md), 8-slide PPTX, working Streamlit UI, and unit tests."),
        ("Key References", "1. Kuzilek et al. (2017) Open University Learning Analytics Dataset (OULAD), Scientific Data."),
        ("Library Citations", "2. Pedregosa et al. (2011) Scikit-learn; Streamlit UI Framework; Galgotias Capstone Portal."),
        ("Public Codebase", "GitHub: github.com/devashmitha1308/Academic-Intervention-System (step-7-final-documentation)")
    ])

    # Save presentation
    output_path = Path("presentation/project_presentation.pptx")
    alt_path = Path("presentation/SC03_NeuroNexus_Project_Presentation.pptx")
    try:
        prs.save(str(output_path))
        print(f"SUCCESS: Created {output_path} with {len(prs.slides)} slides.")
    except PermissionError:
        prs.save(str(alt_path))
        print(f"SUCCESS: Created {alt_path} with {len(prs.slides)} slides (original file was open/locked).")

if __name__ == "__main__":
    build_presentation()
