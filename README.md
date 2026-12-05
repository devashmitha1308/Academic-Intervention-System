# Academic Intervention System (SC03)

**Soft Computing Capstone Project — Team NeuroNexus**  
*Team Leader: NUKA DEVASHMITHA REDDY | Faculty Guide: Bipul Kumar Shahi | Galgotias University (Section 32)*

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Interface-Streamlit-red.svg)](https://streamlit.io/)
[![Scikit-Learn](https://img.shields.io/badge/Model-Scikit--Learn%20ANN-orange.svg)](https://scikit-learn.org/)
[![Status](https://img.shields.io/badge/Status-Steps%207%20%26%208%20Complete-green.svg)]()

---

## Project Overview

The **Academic Intervention System** is an early-warning decision-support tool designed for faculty mentors and academic advisors. By analyzing 20 student indicators spanning academic assessment marks, course registration history, and virtual learning environment (VLE) engagement up to Day 90 of a semester, the system identifies students who may require supportive academic intervention.

### Core Soft Computing Techniques
- **Artificial Neural Network (ANN)**: Multi-Layer Perceptron (`MLPClassifier`, 64 and 32 ReLU hidden units, Adam optimizer) encapsulated in an end-to-end `Pipeline` with automated preprocessing (`ColumnTransformer`).
- **Baseline Comparison**: Fixed threshold rule (`assessment_average <= 50.0`) evaluated on identical held-out test records.
- **Strict Student Group Isolation**: Partitioned using `GroupShuffleSplit` on `id_student` guaranteeing **0.00% student overlap** between training and test sets.

---

## Quick Start on Windows

Open the project root in VS Code. Use Python 3.13 and the recorded model-compatible environment. For a new clone, choose the branch containing the report and saved model:

```powershell
git clone --branch step-8-final-demo https://github.com/devashmitha1308/Academic-Intervention-System.git
cd Academic-Intervention-System
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements-step7-runtime.txt
python -m streamlit run app.py
```

After starting Streamlit, open `http://localhost:8501` in your browser:
1. Click **Load one existing example** to pre-fill the form with a verified validation record.
2. Click **Predict Academic Risk & Supportive Action** to view the risk classification, calibrated risk probability, and customized mentoring guidance.
3. Click **Download this result as CSV** to export the decision-support record.

---

## Automated Verification & Tests

To execute the automated verification test suite:

```powershell
# 1. Run unit test suite (10 validation, fractional-input, inference, and checker tests)
python -m unittest -v test_product_predict

# 2. Verify parity between CLI reference and browser UI download
python src/compare_step6_predictions.py

# 3. Run widened independent 14-case UI/CSV vs direct pipeline verification
python src/compare_independent_cases.py

# 4. Run widened 5-model and 7-module independent benchmark comparison
python src/compare_baseline.py

# 5. Verify student-level zero overlap across splits
python src/audit_student_split.py
```

---

## Key Milestone Deliverables

| Deliverable | Location | Description |
|---|---|---|
| **Final Project Report (PDF)** | [`report/final_report.pdf`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/report/final_report.pdf) | Official printable publication-quality final report with Galgotias University branding. |
| **Final Project Report (Markdown)** | [`report/final_report.md`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/report/final_report.md) | Complete final capstone report detailing problem, data, methodology, comparison, and limitations. |
| **Presentation Deck (16:9 PDF)** | [`presentation/project_presentation.pdf`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/presentation/project_presentation.pdf) | Official 8-slide presentation PDF ready for browser presentation with Galgotias branding. |
| **Presentation Deck (PPTX)** | [`presentation/project_presentation.pptx`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/presentation/project_presentation.pptx) | PowerPoint source deck with Galgotias branding and demo sequence. |
| **Step 8 Demonstration Record** | [`docs/STEP-8.md`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/docs/STEP-8.md) | Final live demonstration records, handover checklist, and LinkedIn post verification. |
| **Step 7 Milestone Record** | [`docs/STEP-7.md`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/docs/STEP-7.md) | Technical review action list, demonstration rehearsal observations, and environment log. |
| **Working Application** | [`app.py`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/app.py) | Streamlit interactive decision-support application. |
| **Saved Model Pipeline** | [`models/ann_model.pkl`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/models/ann_model.pkl) | Fitted preprocessing transformers and neural network classifier. |
| **Visual UI Evidence** | [`docs/evidence/step5/`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/docs/evidence/step5/) | High-resolution screenshots of input form, prediction result card, and validation error handling. |

---

## Evaluation Summary (Held-Out Test Set)

| Metric | Threshold Baseline | ANN Model | Improvement |
|---|---:|---:|---|
| **Accuracy** | 72.74% | **82.82%** | +10.08 percentage points |
| **Recall (At-Risk)** | 52.71% | **78.09%** | +25.38 percentage points |
| **F1 Score** | 0.6727 | **0.8285** | +0.1558 |
| **False Negatives (Missed Students)** | 1,230 | **570** | **53.66% reduction** |

---

## Responsible Use Statement

This application is an educational screening aid designed to assist faculty mentors with proactive outreach. It does not certify academic capability, grade outcomes, or degree completion, and must never be used for automated punitive decisions or negative administrative actions against students.
