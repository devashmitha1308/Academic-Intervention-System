# Step 8 — Final Demonstration, Outcome Record, and Project Handover

## Project and Environment

- **Project Code**: SC03
- **Project Title**: Student Performance and Academic Intervention System
- **Team Name**: NeuroNexus
- **Team Leader**: NUKA DEVASHMITHA REDDY
- **Course & Section**: Soft Computing Capstone Project (Section 32)
- **Institution**: Galgotias University
- **Faculty Guide**: Bipul Kumar Shahi
- **Active Git Branch**: `step-8-final-demo`
- **Public GitHub Repository**: [https://github.com/devashmitha1308/Academic-Intervention-System](https://github.com/devashmitha1308/Academic-Intervention-System)
- **Runtime Environment**: Python `3.13.5` (Windows x64), pinned in `requirements-step7-runtime.txt`
- **Application Framework**: Streamlit `1.64.0`, scikit-learn `1.9.1`, NumPy `2.4.6`, Pandas `3.0.6`, ReportLab `5.1.0`

---

## Action 10: Tested Code Snapshot & Verification Record

All tests and comparisons were executed on the committed codebase:

- **Git Tested Branch**: `step-8-final-demo`
- **Automated Unit Tests**: `python -m unittest -v test_product_predict` $\rightarrow$ **10/10 tests passed (OK)** (including fractional integer rejection and empty/malformed CSV rejection).
- **Widened UI vs CLI Prediction Parity**: `python src/compare_step6_predictions.py` $\rightarrow$ **PASS** (Row 0 match) AND `python src/compare_independent_cases.py` $\rightarrow$ **PASS across all 14 diverse independent validation, test, and boundary scenarios** (`data/reports/step8_independent_comparison.csv`).
- **Widened Independent Model & Subgroup Comparison**: Evaluated Threshold Baseline (`<= 50%`), Majority Dummy, Decision Tree (`d=4`), Logistic Regression, and ANN across 4,894 unseen test rows (`step4_extended_model_comparison.csv`) and across all 7 independent course modules `AAA`–`GGG` (`step4_module_subgroup_comparison.csv`).
- **Student-Level Group Isolation**: `python src/audit_student_split.py` $\rightarrow$ **0 overlapping students (0.00%)** across Train (22,842 rows / 20,149 students), Validation (4,857 rows / 4,318 students), and Test (4,894 rows / 4,318 students).
- **Pre-Prediction Date Availability Check**: Verified that all included assessment records satisfy `(date >= 0) & (date <= 90) & (date_submitted <= 90)` (62,585 records), strictly filtering out 2,056 post-Day-90 late submissions.
- **Verification Log**: Recorded in `data/reports/step7_fresh_check.txt`.

---

## Action 11: Final Demonstration Sequence & Observations

The live demonstration was rehearsed following the standard educator interaction workflow:

| Step / Case | User Action in UI | Expected System Response | Actual Rehearsal Observation | Status |
|---|---|---|---|---|
| **1. Normal Input** | Click "Load one existing example" and click "Predict Academic Risk & Supportive Action". | Form populates from `validation.csv` (row 0: Student STU-6516, Module AAA, 2013J, score 76.5%, clicks 587). App displays risk card, probability meter, and recommendation. | Displayed `Class 0 - Lower Risk (Standard Academic Progress)`, calibrated probability **6.21%**, and standard monitoring guidance. | **PASS** |
| **2. CSV Result Export** | Click "Download this result as CSV" button. | Browser downloads `step5_prediction.csv` containing all 20 features and prediction outputs. | Saved as `data/reports/step8_ui_prediction.csv`; verified parity against CLI reference (`step5_ui_reference_prediction.csv`) and across 14 diverse independent cases in `step8_independent_comparison.csv`. | **PASS** |
| **3. Boundary Case (Score 0%)** | Set all 4 assessment score fields (`assessment_average`, `assessment_max`, `assessment_min`, `assessment_weighted_average`) to `0.0%` (and also test `assessment_average=0.0` alone). | App accepts valid edge score within [0, 100] and computes valid prediction. | All 4 scores = `0.0%`: `Class 1 - Higher Risk`, probability **89.37%** (`assessment_average=0.0` alone returned `Class 0`, prob **20.96%**). | **PASS** |
| **4. Boundary Case (Score 100%)** | Set `assessment_average` to `100.0%`, keeping other Row 0 fields intact, and submit. | App accepts 100% boundary score and computes low-risk prediction. | Output: `Class 0 - Lower Risk`, probability **4.19%**, displaying standard coursework maintenance guidance. | **PASS** |
| **5. Invalid & Fractional Inputs** | Set `assessment_average` to `105.0%` or enter fractional count `1.5` in `assessment_count` and submit. | App intercepts out-of-range value or fractional count, blocks inference, and displays clear inline red alert. | Inline banners: `assessment_average: score must be between 0 and 100.` and `assessment_count: enter a whole number (fractional values are not allowed).` | **PASS** |
| **6. Invalid Input (Negative Clicks)** | Set `total_clicks` to `-10` and submit. | Rejects negative engagement metric with validation message. | Inline banner: `total_clicks: negative values are invalid.` Prediction withheld safely. | **PASS** |
| **7. Missing Model Fault Tolerance** | Simulate missing `ann_model.pkl`. | App catches missing model and presents helpful instructions rather than a raw Python stack trace. | Displayed: `The saved model could not be loaded: Saved model or metadata is missing. Restore your Step 3 files.` Restored file and app resumed immediately. | **PASS** |

---

## Action 12: Individual Contributions & Viva Readiness

### NUKA DEVASHMITHA REDDY (Team Leader, NeuroNexus)

- **Ownership & Design Decisions**:
  - Implemented `GroupShuffleSplit` on `id_student` in `src/prepare_data.py` to prevent multi-course student data leakage, solving the single biggest data integrity flaw in educational analytics.
  - Formulated the pre-prediction date availability audit `(date <= 90) & (date_submitted <= 90)`, eliminating temporal lookahead bias caused by late assessment submissions.
  - Designed the end-to-end `Pipeline` combining median/most-frequent `ColumnTransformer` with `MLPClassifier` (64 and 32 neurons, ReLU, Adam optimizer).
  - Built the passing-mark threshold baseline (`score <= 50.0%`) and conducted paired statistical evaluations on 4,894 test cases.
  - Engineered the interactive Streamlit UI (`app.py`), input validator (including strict integer enforcement), 10 automated unit test suites (`test_product_predict.py`), and 14-scenario independent parity checker (`src/compare_independent_cases.py`).
  - Authored the comprehensive Final Report (`report/final_report.md` & `report/final_report.pdf`), 8-slide presentation deck (`presentation/project_presentation.pptx` & `.pdf`), and project showcase.
- **Key Viva Defense Points**:
  - *Data Isolation*: 12.3% of students take multiple modules; group splitting guarantees zero leakage across splits (audited 0.00% overlap).
  - *Cutoff Integrity*: Submissions made after Day 90 were not available on the prediction date; enforcing `date_submitted <= 90` guarantees realistic early warning.
  - *Educational Value*: ANN cuts missed at-risk students from 1,230 to 570 (**53.66% reduction**), directly rescuing learners who slip past conventional grade thresholds.
  - *Responsible AI*: Strict advisory boundary; the system never automates sanctions or certifies competence.

---

## Action 13: Demonstration Outcome Record

- **Rehearsal Date**: 5 December 2026
- **Tested Version**: Branch `step-8-final-demo` (latest verified code recorded in `data/reports/step7_fresh_check.txt`)
- **Rehearsal Outcome**: All live validation, fractional-input rejection, boundary cases, and 14/14 independent comparison checks passed cleanly.
- **Viva Presentation Slot**: **6 December 2026, 10:15 AM – 10:24 AM IST** (Section 32, Galgotias University)
- **Status**: Submitted for Final Evaluation & Viva Defense (pending faculty grade confirmation after viva)

---

## Action 14: Project Handover Checklist

- [x] **Codebase**: Clean, PEP 8-compliant Python scripts in `src/` and interactive application in `app.py`.
- [x] **Models**: Pre-trained, serialized scikit-learn pipeline in `models/ann_model.pkl` with metadata in `models/ann_model_metadata.json`.
- [x] **Final Report (PDF)**: Printable publication-quality report in `report/final_report.pdf` (with Markdown source in `report/final_report.md`).
- [x] **Presentation Deck (8 Slides)**: Both `.pptx` (`presentation/project_presentation.pptx`) and printable 16:9 `.pdf` (`presentation/project_presentation.pdf`) with Galgotias University branding.
- [x] **Visual Evidence**: High-resolution application screenshots in `docs/evidence/step5/`.
- [x] **Verification Suites**: 10 automated unit tests in `test_product_predict.py`, CSV parity checker in `src/compare_step6_predictions.py`, and 14-scenario independent verification in `src/compare_independent_cases.py`.
- [x] **Run Instructions**: Documented in `README.md` for clean Windows installation.

---

## Action 15: Project Showcase Record (LinkedIn)

- **Audience**: Public (Anyone)
- **Post Title**: Student Performance & Academic Intervention System (SC03)
- **Clickable Mentions**: Faculty Guide (@Bipul Shahi / Bipul Kumar Shahi) and University (@Galgotias University)
- **Public Code Link**: `https://github.com/devashmitha1308/Academic-Intervention-System`
- **Submitted Link**: Copied via post three-dot menu (*"Copy link to post"*).
