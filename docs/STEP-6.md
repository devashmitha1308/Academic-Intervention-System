# Step 6 - Testing and validation

## Project and environment

- Project: SC03 Student Performance and Academic Intervention System (Team NeuroNexus).
- Branch: `step-6-testing`.
- Commit tested: `7663843`.
- Python version: `3.13.5` (dependencies: `streamlit 1.64.0`, `scikit-learn 1.9.1`, `pandas 2.2.3`, `numpy 2.2.3`).
- Launch from the repository root: `python -m streamlit run app.py`.
- Reference input: first data row in `data/processed/validation.csv` (Student STU-6516, Module AAA, Presentation 2013J, assessment score 76.5%, clicks 587).
- Split Isolation: `GroupShuffleSplit` on `id_student` with **0 (0.00%) student overlap** between training and evaluation splits.

## Planned tests and results

PASS means the app or script behaved as expected. An error message can be a PASS when the test is checking whether the app rejects invalid input.

| ID | Input or action | Expected behaviour | Actual result | Status |
| --- | --- | --- | --- | --- |
| T01 | Load existing sample and predict | Display a class, label, probability, educational notice, and supportive intervention recommendation. Allow CSV download. | Showed class 0, Lower Risk (Standard Academic Progress), risk probability 6.21%, standard progress monitoring guidance, and the educational notice. The CSV downloaded successfully. | PASS |
| T02 | Reload sample and set all 4 assessment score fields (or `assessment_average`) to 0.0 | Accept the lower limit (0.0%) and display a valid prediction. | Setting `assessment_average = 0.0` returned class 0 (prob 0.2096); setting all 4 assessment scores to `0.0` returned class 1 (prob 0.8937). | PASS |
| T03 | Reload sample and set assessment average to 100.0 | Accept the upper limit (100.0%) and display a valid prediction. | Accepted assessment average 100.0% and returned class 0 (probability 0.0419). | PASS |
| T04 | Reload sample and set assessment average to 105.0 (or `assessment_count = 1.5`) | Show the allowed range/integer error message and withhold the prediction. | Displayed `assessment_average: score must be between 0 and 100.` and `assessment_count: enter a whole number (fractional values are not allowed).` | PASS |
| T05 | Reload sample and enter abc as assessment average | Ask for a number and withhold the prediction. | Displayed `assessment_average: enter a number.` No prediction was shown. | PASS |
| T06 | Reload sample and clear total clicks | Ask for a value and withhold the prediction. | Displayed `total_clicks: enter a value.` No prediction was shown. | PASS |
| T07 | Rename the saved model in a temporary copy and start copy on port 8502 | Explain that the model or metadata is missing and hide the prediction form. | The browser showed `The saved model could not be loaded: Saved model or metadata is missing. Restore your Step 3 files.` The prediction form was unavailable. | PASS |
| T08 | Restore the model filename, restart the copy and predict using the existing sample | Show the form again and return a prediction for the same sample. | The form returned and showed `Lower Risk (Standard Academic Progress)` and `Model class: 0`. | PASS |
| T09 | Run `python src/compare_step6_predictions.py` and `python src/compare_independent_cases.py` | All twenty inputs, predicted class, probability, and label should match across all checked scenarios. | Matched across Row 0 (`prob=0.0621`) and all 14 diverse independent validation/test/boundary cases. | PASS |
| T10 | Run `python -m unittest -v test_product_predict` | All 10 input validation, fractional rejection, inference, and checker tests should pass. | All 10 tests showed `ok` and ended with `OK`. | PASS |

## Evidence

| Test ID | File path or exact observed output |
| --- | --- |
| T01 | Browser download saved as `data/reports/step6_ui_prediction.csv`. Form interface and prediction cards documented in `docs/evidence/step5/01_app_form.png` and `docs/evidence/step5/02_prediction_result.png`. |
| T02–T03 | Terminal & UI evaluation: `assessment_average = 0.0` returned class 0 (prob 0.2096); all 4 scores `0.0` returned class 1 (prob 0.8937); `assessment_average = 100.0` returned class 0 (prob 0.0419). |
| T04–T06 | Validation rejection: T04 raised `assessment_average: score must be between 0 and 100.` and integer check rejected `1.5`; T05 raised `assessment_average: enter a number.`; T06 raised `total_clicks: enter a value.` Captured in `docs/evidence/step5/03_validation_error.png`. |
| T07–T08 | Missing-model simulation: terminal reported `Saved model or metadata is missing. Restore your Step 3 files.` Restored model successfully reloaded and predicted class 0. |
| T09 | `src/compare_step6_predictions.py` output `PASS` for Row 0 (`prob=0.0621`), and `src/compare_independent_cases.py` verified 14/14 independent scenarios in `data/reports/step8_independent_comparison.csv`. |
| T10 | `test_product_predict.py`: 10 named tests (including fractional-input rejection and empty/malformed CSV rejection) showed `ok` and `OK`. |

## Failures, fixes and retests

| Test ID | What failed | What changed and where | Result of repeating the case and a normal case |
| --- | --- | --- | --- |
| Notebook | `notebooks/02_ann_model.ipynb` Cell 3 threw `UnpicklingError` due to inconsistent working directory resolution and temporary corrupt file. | Fixed `PROJECT` path resolution to detect project root reliably from either root or `notebooks/`, removed obsolete file dependencies in Cell 4, and re-executed all 11 cells. | All 11 notebook cells executed with zero errors and populated clean outputs. |
| Data Split | Naive random split allowed 812 students with multiple module registrations to span both train and test sets. | Refactored `src/prepare_data.py` to use `GroupShuffleSplit` on `id_student`, guaranteeing strict student isolation. Retrained model and updated all evaluation artifacts. | Verification via `src/audit_student_split.py` confirmed 0 overlapping students (0.00%) across train, validation, and test sets. |
| T09 | Comparison script `src/compare_step6_predictions.py` required update for new reference output. | Maintained `math.isclose` numerical tolerance (`rel_tol=1e-9`) and exact string matching for categories. | Script confirmed 100% parity across all 20 features, predicted class (0), and intervention label. |

No defect was observed across normal, boundary, or invalid input execution paths.

## Known limits

- **Simulated vs Interactive Browser Checks**: Automated batch comparison in `src/compare_independent_cases.py` validates 14 independent scenarios via UI string formatting and CSV round-trip alongside direct sklearn pipeline inference; live Streamlit button clicks are rehearsed manually on Row 0 and boundary cases.
- **Unit Testing Scope**: Unit tests in `test_product_predict.py` cover schema validation, integer/fractional enforcement, boundary ranges, model inference, and malformed-CSV checks; fairness across all 7 course modules is audited separately in `data/reports/step4_module_subgroup_comparison.csv`.
- **Educational Decision-Support Nature**: SC03 is designed strictly as a supportive decision-assistance system for academic mentors. It does not certify academic capability, grade outcomes, or degree completion, and must never be utilized for automated punitive decisions.

## Contributions

- **Team NeuroNexus (Devashmitha)**:
  - Eliminated student overlap across data partitions using `GroupShuffleSplit`.
  - Resolved notebook error and path resolution in `notebooks/02_ann_model.ipynb`.
  - Retrained ANN classifier and updated baseline comparison metrics.
  - Executed and verified all 10 test procedures (T01–T10).
  - Authored complete test report and evidence in `docs/STEP-6.md`.
