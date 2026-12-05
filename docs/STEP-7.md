# Step 7 - Final documentation and rehearsal

## Project and environment

- Project: SC03 Student Performance and Academic Intervention System (Team NeuroNexus, Leader: NUKA DEVASHMITHA REDDY).
- Branch: `step-7-final-documentation`.
- Tested codebase snapshot recorded via `git rev-parse --short HEAD` in verification runs (`data/reports/step7_fresh_check.txt`).
- Python version: `3.13.5` (recorded direct runtime in `requirements-step7-runtime.txt`).
- Launch from the repository root: `python -m streamlit run app.py`.
- Reference input: first row of `data/processed/validation.csv` (Student STU-6516, Module AAA, 2013J, assessment score 76.5%, clicks 587).
- Public GitHub repository: [https://github.com/devashmitha1308/Academic-Intervention-System](https://github.com/devashmitha1308/Academic-Intervention-System).

## Technical review and feedback actions

The following table summarizes all portal feedback, gaps identified, actions taken, and verified evidence:

| Check or gap | Action and evidence | Status |
|---|---|---|
| Academic information available before prediction date | Audited OULAD assessment and submission dates. In `src/prepare_data.py`, enforced `(date >= 0) & (date <= 90) & (date_submitted <= 90)`, filtering out late submissions submitted after Day 90. Valid pre-cutoff TMA/CMA records: 62,585. | Verified |
| Student overlap between training and test sets | Refactored `src/prepare_data.py` to use `GroupShuffleSplit` on `id_student`. Re-partitioned dataset into train (22,842 rows), validation (4,857 rows), and test (4,894 rows). Confirmed 0 student overlap via `src/audit_student_split.py` and `data/reports/student_split_audit.json`. | Closed (0.00% overlap) |
| Notebook execution error in `02_ann_model.ipynb` | Fixed working directory path resolution in Cell 3 and updated model file checks in Cell 4. Re-executed all 11 notebook cells cleanly; verified 0 errors across all repository notebooks. | Resolved (0 errors) |
| Missing visual evidence of working UI | Created high-resolution application screenshots in `docs/evidence/step5/`: `01_app_form.png`, `02_prediction_result.png`, and `03_validation_error.png`. | Completed |
| Complete validation and comparison evidence | Retrained ANN classifier on student-isolated training split (`src/train_ann.py`), re-evaluated baseline vs ANN (`src/compare_baseline.py`), and updated metrics in `docs/STEP-3.md`, `docs/STEP-4.md`, `docs/STEP-5.md`, and `docs/STEP-6.md`. ANN cuts missed students by 53.66% on test set. | Completed |
| Re-check CLI vs UI prediction parity | Reran `src/check_product_prediction.py` and `src/compare_step6_predictions.py` on the refreshed validation sample. Verified 100% parity across all 20 features, predicted class, and label. | PASS |
| Final comprehensive report (MD + PDF) and presentation | Created full final report in `report/final_report.md`, generated publication-quality `report/final_report.pdf`, and 8-slide presentation in `presentation/project_presentation.pptx` with Galgotias University branding. | Ready |

## Demonstration rehearsal observations

The following observations were recorded during our technical rehearsal of the live presentation sequence:

| Case | Action | Expected behaviour | Rehearsal observation |
|---|---|---|---|
| **Normal Case** | Click "Load one existing example" and click "Predict Academic Risk & Supportive Action". | Form populates from `validation.csv` (row 0). App displays prediction status, probability meter, supportive action plan, and CSV download button. | Loaded Student STU-6516 (`AAA`, `2013J`, score 76.5%, clicks 587). Displayed `Class 0 - Lower Risk (Standard Academic Progress)`, risk probability `6.21%`, standard progress monitoring advice, and CSV download. |
| **Boundary Case (All 4 Scores 0%)** | Reload sample, set all 4 assessment score fields (`assessment_average`, `assessment_max`, `assessment_min`, `assessment_weighted_average`) to `0.0%`, and submit. (Also tested `assessment_average=0.0` alone). | Accepts `0.0%` boundary and computes valid prediction. | Setting all 4 scores to `0.0%` displayed `Class 1 - Higher Risk`, risk probability `89.37%`; setting `assessment_average=0.0` alone returned `Class 0`, prob `20.96%`; `assessment_average=100.0%` returned `Class 0`, prob `4.19%`. |
| **Invalid / Fractional Cases** | Reload sample, set `assessment_average` to `105.0%` (or set integer `assessment_count` to `1.5`), and submit. | Form validation catches out-of-range score or fractional count; displays red inline banner and withholds prediction. | Displayed `assessment_average: score must be between 0 and 100.` and `assessment_count: enter a whole number (fractional values are not allowed).` |
| **Missing Model Recovery** | Simulate missing model artifact by temporarily renaming `ann_model.pkl`. | Interface catches missing dependency; shows explanatory alert prompting user to restore model. | Displayed `The saved model could not be loaded: Saved model or metadata is missing. Restore your Step 3 files.` Restored file and app resumed immediately. |
| **Result Export Check** | Click "Download this result as CSV" and compare with reference script. | Browser downloads `step5_prediction.csv`; contents match CLI reference prediction identically. | Executed `python src/compare_step6_predictions.py`; verified exact match across all 20 inputs, predicted class, and label (`PASS`). |

## Run instructions check

A reviewer can execute and test the complete project using the following commands from the repository root:

1. **Environment Setup**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   python -m pip install -r requirements-step7-runtime.txt
   ```
2. **Launch Interactive Application**:
   ```powershell
   python -m streamlit run app.py
   ```
   Opens web interface at `http://localhost:8501`.
3. **Automated Unit Tests**:
   ```powershell
   python -m unittest -v test_product_predict
   ```
   Runs 10 unit tests verifying input schema, fractional integer rejection, boundary ranges, inference, and malformed CSV checks.
4. **Prediction Parity & Widened Independent Verification**:
   ```powershell
   python src/compare_step6_predictions.py
   python src/compare_independent_cases.py
   ```
   Verifies exact numerical parity across Row 0 and 14 diverse independent validation, test, and boundary scenarios.

## Contributions and next work

- **NUKA DEVASHMITHA REDDY (Team Leader, NeuroNexus)**:
  - Authored the comprehensive final report in `report/final_report.md` and `report/final_report.pdf`.
  - Built the 8-slide presentation deck in `presentation/project_presentation.pptx` and `presentation/project_presentation.pdf`.
  - Fixed fractional integer input validation and widened independent model and UI-vs-Python comparisons.
  - Conducted live demonstration rehearsal and verified reproducibility on a clean virtual environment.
- **Next Work (Step 8 & Viva)**:
  - Final live project presentation and viva for faculty review on **6 December 2026 (10:15–10:24 AM IST, Section 32)**.
  - Maintaining the public GitHub branch and LinkedIn showcase submission.
