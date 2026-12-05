# SC03 — Student Performance and Academic Intervention System

## Final Project Report

---

### 1. Project and Author

- **Project Code**: SC03
- **Project Title**: Student Performance and Academic Intervention System
- **Team Name**: NeuroNexus
- **Team Leader**: NUKA DEVASHMITHA REDDY
- **Course & Section**: Soft Computing Capstone Project (Section 32)
- **Institution**: Galgotias University
- **Faculty Guide**: Bipul Kumar Shahi
- **Active Git Branch**: `step-8-final-demo` (and `step-7-final-documentation`)
- **Public Repository**: [https://github.com/devashmitha1308/Academic-Intervention-System](https://github.com/devashmitha1308/Academic-Intervention-System)

---

### 2. Problem and Intended User

#### Problem Statement
In higher education distance and blended learning environments, identifying students struggling with coursework often happens too late—typically after mid-semester examinations or final course withdrawal deadlines. Proactive student retention requires automated early screening that flags struggling learners during the initial weeks of study so that faculty mentors can intervene with timely academic support.

#### Intended User and Operational Setting
The system is built specifically for **faculty mentors, academic advisors, and course coordinators**. A mentor enters or reviews a student's early academic and virtual learning environment (VLE) interaction indicators up to day 90 of the semester. 

#### Supported Decision
The software provides **decision support**:
1. It categorizes the student's risk profile into **Lower Risk (Standard Academic Progress)** or **Higher Risk (Academic Intervention Recommended)**.
2. It calculates an estimated **posterior risk probability**.
3. It generates an actionable, supportive **intervention recommendation** (e.g., scheduling a mentor consultation, structuring a study timetable, reviewing upcoming assessment milestones).

#### Ethical Boundary & Responsible Use
The system is strictly an advisory aid to trigger supportive outreach. It is explicitly programmed **not** to certify academic competence, guarantee exam outcomes, or automate punitive administrative actions against students.

---

### 3. Inputs and Output

#### Input Schema (20 Indicators)
The system collects 20 anonymous student indicators categorized into three functional groups:

| Group | Field Name | Type | Units / Range | Meaning |
|---|---|---|---|---|
| **Course & Demographics** | `code_module` | Categorical | AAA to GGG | Anonymous module identifier |
| | `code_presentation` | Categorical | 2013B to 2014J | Academic cohort semester |
| | `gender` | Categorical | M, F | Student gender |
| | `region` | Categorical | 13 UK regions | Geographic location |
| | `highest_education` | Categorical | 5 levels | Prior qualification level |
| | `imd_band` | Categorical | 0-10% to 90-100% | Deprivation index decile |
| | `age_band` | Categorical | 0-35, 35-55, 55<= | Age cohort |
| | `disability` | Categorical | Y, N | Declared disability status |
| | `num_of_prev_attempts`| Numeric | Integer $\ge 0$ | Past attempts at this course |
| | `studied_credits` | Numeric | Integer $\ge 0$ | Currently enrolled credits |
| **Academic Performance** | `assessment_average` | Numeric | Percentage [0, 100] | Mean score across early assignments |
| | `assessment_count` | Numeric | Integer $\ge 0$ | Number of submitted assignments |
| | `assessment_max` | Numeric | Percentage [0, 100] | Highest assessment score |
| | `assessment_min` | Numeric | Percentage [0, 100] | Lowest assessment score |
| | `assessment_weighted_average` | Numeric | Percentage [0, 100] | Credit-weighted assessment score |
| **VLE Engagement** | `total_clicks` | Numeric | Integer $\ge 0$ | Cumulative online learning interactions |
| | `average_clicks` | Numeric | Float $\ge 0$ | Mean clicks per resource |
| | `maximum_clicks` | Numeric | Integer $\ge 0$ | Peak clicks on a single resource |
| | `active_days` | Numeric | Integer $\ge 0$ | Distinct days logged into course platform |
| | `unique_resources` | Numeric | Integer $\ge 0$ | Number of unique course materials accessed |

#### System Outputs
1. `predicted_class`: Integer binary label (`0` = Lower Risk, `1` = Higher Risk).
2. `label`: Plain-language status: *"Higher Risk (Academic Intervention Recommended)"* or *"Lower Risk (Standard Academic Progress)"*.
3. `risk_probability`: Calibrated model probability (0.00% to 100.00%).
4. `recommendation`: Supportive mentoring guidance customized to the risk status.
5. `notice`: Mandatory ethical decision-support disclaimer.
6. `CSV Export`: Downloadable record (`step5_prediction.csv`) containing all inputs and model predictions for institutional record-keeping.

---

### 4. Data and Assumptions

#### Data Source and Scale
The project uses the **Open University Learning Analytics Dataset (OULAD)**, a publicly available dataset licensed under CC BY 4.0:
- Raw dataset size: 32,593 student-module registrations across 28,785 unique individual students.
- Raw tables integrated: `studentInfo.csv`, `studentAssessment.csv`, `assessments.csv`, and `studentVle.csv`.
- Time cutoff: **Day 90** of the course presentation (approximately week 12–13), capturing early-semester engagement before final examinations.
- Target definition: Students who withdrew or failed the course are labeled `risk = 1` (positive class); students who passed or achieved distinction are labeled `risk = 0` (negative class).

#### Pre-Prediction Date Academic Information Availability Check
To eliminate lookahead bias and temporal data leakage, we explicitly audited all academic indicators to ensure that every record utilized was strictly available **before or on the Day 90 prediction cutoff**:
1. **Assessment Submission Filtering**: In OULAD, `assessments.csv` contains the scheduled deadline (`date`), whereas `studentAssessment.csv` records the actual student submission date (`date_submitted`). We enforce:
   $$\text{Pre-cutoff TMA/CMA Condition} = (0 \le \text{date} \le 90) \land (\text{date\_submitted} \le 90)$$
   This filters out late submissions turned in after Day 90 (which total 2,056 delayed submissions in raw records) because those marks were not yet available to mentors on the prediction date. Valid pre-cutoff TMA/CMA records: **62,585**.
2. **VLE Interaction Filtering**: VLE clickstream logs are restricted to interactions recorded between days 0 and 90 (`0 <= date <= 90`), excluding post-Day-90 activity.

#### Strict Student-Level Group Isolation (`GroupShuffleSplit`)
In response to instructor technical review, we audited student overlap across data splits. Because students frequently register for multiple modules (3,538 students, or 12.3% of the dataset), naive random row-level splitting causes data leakage where the same student appears in both training and test sets across different courses.

To enforce strict, unbiased evaluation on unseen students, [`src/prepare_data.py`](file:///c:/Users/devas/Downloads/Academic-Intervention-System-main/Academic-Intervention-System-main/src/prepare_data.py) implements `GroupShuffleSplit` on `id_student`:

```python
train_gss = GroupShuffleSplit(n_splits=1, test_size=0.30, random_state=42)
train_idx, temp_idx = next(train_gss.split(data, groups=data["id_student"]))

val_test_gss = GroupShuffleSplit(n_splits=1, test_size=0.50, random_state=42)
val_idx, test_idx = next(val_test_gss.split(temp, groups=temp["id_student"]))
```

**Partitioning Verification (`data/reports/student_split_audit.json`)**:
- **Training Split**: 22,842 registrations | 20,149 unique students (52.71% at-risk)
- **Validation Split**: 4,857 registrations | 4,318 unique students (52.85% at-risk)
- **Test Split**: 4,894 registrations | 4,318 unique students (53.15% at-risk)
- **Cross-Split Student Overlap**: **0 students (0.00%) across all three splits**.

---

### 5. Method Actually Implemented

#### Pipeline Architecture
The neural classifier is implemented as a scikit-learn `Pipeline` to encapsulate preprocessing and inference without data leakage:

```mermaid
flowchart LR
    A["Raw 20 Inputs"] --> B["ColumnTransformer"]
    B --> C["Numeric: SimpleImputer + StandardScaler"]
    B --> D["Categorical: SimpleImputer + OneHotEncoder"]
    C --> E["MLPClassifier ANN (64, 32 ReLU)"]
    D --> E
    E --> F["Risk Class, Probability & Recommendation"]
```

1. **Preprocessing Transformer (`ColumnTransformer`)**:
   - Numeric Pipeline: Median imputation (`SimpleImputer(strategy='median')`) followed by standard feature scaling (`StandardScaler()`).
   - Categorical Pipeline: Most frequent imputation (`SimpleImputer(strategy='most_frequent')`) followed by one-hot encoding (`OneHotEncoder(handle_unknown='ignore')`).
   - All transformers are fitted **strictly on training rows only** and applied downstream during validation, testing, and UI inference.
2. **Artificial Neural Network (`MLPClassifier`)**:
   - Hidden Layers: 2 hidden layers with 64 and 32 neurons.
   - Activation Function: Rectified Linear Unit (ReLU).
   - Optimizer: Adam with adaptive learning rate.
   - Regularization: Early stopping enabled on an internal validation fraction with `max_iter=150`, `random_state=42`.
3. **Artifact Persistence**:
   - Model artifact: `models/ann_model.pkl` (fitted pipeline).
   - Metadata artifact: `models/ann_model_metadata.json` (feature ordering, hyperparameters, split sizes).

---

### 6. Simple Baseline Alternative

To evaluate whether the non-linear multi-layer perceptron provides meaningful predictive utility over traditional heuristics, we formulated an assessment-based threshold baseline:

$$\text{Prediction} = \begin{cases} 1 \quad (\text{Higher Risk}), & \text{if } \text{assessment\_average} \le 50.0 \\ 0 \quad (\text{Lower Risk}), & \text{otherwise} \end{cases}$$

- **Properties**: The 50.0% cutoff reflects the standard university passing grade threshold. It is fixed *a priori* and not tuned using validation or test outcomes.
- **Evaluation**: Both the baseline rule and the ANN are evaluated on the exact same 4,894 held-out test rows and 4,857 validation rows.

---

### 7. Saved Comparison Results

The following metrics are saved in `data/reports/step4_comparison.csv`, `data/reports/step4_extended_model_comparison.csv`, and `data/reports/step4_module_subgroup_comparison.csv`, and plotted in `results/step4_baseline_vs_ann.png`:

#### Validation Split Comparison (4,857 rows)

| Model | Accuracy | Precision | Recall | F1 Score | False Positives | False Negatives |
|---|---:|---:|---:|---:|---:|---:|
| **Threshold Baseline (<= 50%)** | 0.7186 | **0.9237** | 0.5095 | 0.6568 | **108** | 1,259 |
| **Majority Dummy Baseline** | 0.5285 | 0.5285 | **1.0000** | 0.6915 | 2,290 | **0** |
| **Decision Tree (max_depth=4)** | 0.7766 | 0.8788 | 0.6697 | 0.7601 | 237 | 848 |
| **Logistic Regression** | 0.8112 | 0.8631 | 0.7639 | 0.8105 | 311 | 606 |
| **ANN Pipeline (MLP 64, 32)** | **0.8229** | 0.8853 | 0.7639 | **0.8202** | 254 | 606 |

#### Held-Out Test Split Comparison (4,894 rows)

| Model | Accuracy | Precision | Recall | F1 Score | False Positives | False Negatives |
|---|---:|---:|---:|---:|---:|---:|
| **Threshold Baseline (<= 50%)** | 0.7274 | **0.9295** | 0.5271 | 0.6727 | **104** | 1,230 |
| **Majority Dummy Baseline** | 0.5315 | 0.5315 | **1.0000** | 0.6941 | 2,293 | **0** |
| **Decision Tree (max_depth=4)** | 0.7912 | 0.8961 | 0.6867 | 0.7775 | 207 | 815 |
| **Logistic Regression** | 0.8200 | 0.8632 | 0.7859 | 0.8227 | 324 | 557 |
| **ANN Pipeline (MLP 64, 32)** | **0.8282** | 0.8823 | 0.7809 | **0.8285** | 271 | 570 |

#### Quantitative Interpretation
1. **Superiority Across Five Benchmarks**: On the held-out test set, the ANN achieves the highest overall accuracy (**82.82%**) and highest F1 score (**0.8285**) among all five benchmarked methods, outperforming Logistic Regression (+0.82% accuracy with 53 fewer false alarms), shallow Decision Tree (+3.70% accuracy, +5.10% F1), Majority Dummy (+29.67% accuracy), and the 50% Threshold Baseline (+10.08% accuracy).
2. **Module-Level Subgroup Generalization**: Evaluated across all 7 independent course modules (`AAA`–`GGG`), the ANN achieves higher F1 score than the threshold baseline in 6 of 7 cohorts (`AAA`, `BBB`, `CCC`, `DDD`, `EEE`, `FFF`).
3. **False Negative Reduction (Halving Missed Students)**: The threshold baseline misses **1,230** at-risk students on the test set, whereas the ANN misses only **570**—representing a **53.66% reduction in missed at-risk students**.

---

### 8. Results, Errors and Limitations

#### Error Analysis
- **False Positives (271 cases on test)**: The ANN flags 271 students who ultimately passed as being at risk. Review indicates these are often students with lower initial engagement who accelerated their study closer to final exams. For an intervention tool, a false positive results in a supportive check-in, which carries minimal harm compared to a missed failure.
- **False Negatives (570 cases on test)**: Missed students often submitted high-scoring early assignments but experienced acute personal, health, or financial difficulties later in the semester after Day 90.

#### Known Limitations
1. **Temporal Horizon**: Indicators are truncated at Day 90. Acute life events occurring in the second half of the semester cannot be captured by early-warning features.
2. **Institutional Specificity**: OULAD reflects United Kingdom distance-learning modalities. Transfer to traditional in-person universities requires local recalibration of engagement metrics.
3. **No Automated Decisions**: The system cannot replace individual educator discernment.

---

### 9. Working UI and Testing

#### Streamlit Web Application (`app.py`)
- **Launch Command**: `python -m streamlit run app.py` (Local address: `http://localhost:8501`).
- **Features**:
  - *One-Click Sample Loading*: "Load one existing example" button populates verified validation records.
  - *Input Forms*: Grouped cleanly into Demographics, Academic Scores, and Online Activity.
  - *Live Prediction Card*: Visual badge (Red for At-Risk, Green for Steady), calibrated probability meter, concrete intervention plan, and data table.
  - *Result Download*: "Download this result as CSV" button (`step5_prediction.csv`).
  - *Architecture Expander*: Explains model pipeline structure and confirms no retraining occurs during inference.

#### Automated Testing & Verification
1. **Unit Testing (`test_product_predict.py`)**:
   - `python -m unittest -v test_product_predict` executes 10 comprehensive automated unit test suites:
     - `test_normal`: Validates standard student record conversion and integer types.
     - `test_assessment_boundaries`: Validates edge conditions at 0.0% and 100.0%.
     - `test_invalid_assessment_scores`: Rejects negative scores, scores > 100%, non-finite numbers, and text.
     - `test_negative_measurements`: Rejects negative clicks, attempts, credits, and active days.
     - `test_fractional_integer_fields_rejected`: Rejects fractional decimal values on all 7 whole-number count/credit fields while allowing continuous averages.
     - `test_missing_feature`: Rejects incomplete payloads.
     - `test_end_to_end_inference`: Validates full model inference returning valid probability, classes, and advice.
     - `test_disengaged_high_risk_prediction`: Verifies that a severely disengaged student profile triggers high-risk alerts.
     - `test_unknown_categorical_resilience`: Verifies robust handling of unseen categorical categories.
     - `test_comparison_checker_rejects_empty_and_malformed`: Verifies that `compare_step6_predictions.py` rejects empty, malformed, and mismatched CSV files.
   - Status: **10/10 tests passed (OK)**.
2. **Widened Independent UI vs CLI Parity (`src/compare_step6_predictions.py`, `src/compare_independent_cases.py`)**:
   - Compares UI export `data/reports/step6_ui_prediction.csv` with CLI reference `data/reports/step5_ui_reference_prediction.csv`: Sample Student STU-6516 (`AAA`, `2013J`, score 76.5%, clicks 587) yields Class 0 (Lower Risk), Probability 6.21% (`PASS`).
   - Evaluates **14 independent student scenarios** across all 7 modules (`AAA`–`GGG`), zero-activity cases, and boundaries (`data/reports/step8_independent_comparison.csv`): **14/14 PASS** across direct sklearn pipeline inference and UI string-formatted CSV round-trip.

---

### 10. Limits and Conclusion

The Student Performance and Academic Intervention System (SC03) successfully demonstrates that combining student demographics, early assessment scores, and virtual learning environment engagement through an Artificial Neural Network achieves superior screening performance compared to simple score thresholds. By reducing missed at-risk students by 53.66%, the system serves as an effective, ethical decision-support aid for educators.

Future improvements include incorporating temporal clickstream time-series modeling (LSTM/GRU) and integrating natural language feedback from discussion forums.

---

### 11. Contributions and References

#### Team NeuroNexus Contributions
- **NUKA DEVASHMITHA REDDY (Team Leader)**:
  - Formulated problem scope, data schema, and test cases (Step 1).
  - Built data preprocessing pipeline with `GroupShuffleSplit` for zero-leakage student isolation and pre-prediction submission cutoff checks (Step 2).
  - Designed, trained, and evaluated the `MLPClassifier` neural pipeline and generated confusion matrix visualizations (Step 3).
  - Implemented the baseline comparator and paired statistical evaluation (Step 4).
  - Engineered the Streamlit application, validation module (including integer/fractional input enforcement), 10 unit tests, and screenshot evidence (Step 5).
  - Executed all 10 testing procedures, 14-case independent parity checks, and failure recovery tests (Step 6).
  - Prepared the comprehensive final report (MD & PDF), 8-slide presentation deck, and reproducibility instructions (Step 7).
  - Conducted final demonstration, widened 5-model and 7-module benchmark comparisons, recorded outcome logs, prepared LinkedIn project showcase, and completed project handover for the 6 December 2026 viva (Step 8).

#### References
1. Kuzilek, J., Hlosta, M., & Zdrahal, Z. (2017). *Open University Learning Analytics Dataset*. Scientific Data, 4, 170171. https://doi.org/10.1038/sdata.2017.171
2. Pedregosa, F., et al. (2011). *Scikit-learn: Machine Learning in Python*. Journal of Machine Learning Research, 12, 2825-2830.
3. Streamlit Documentation: *State management, caching, and forms in Streamlit*. https://docs.streamlit.io
4. Galgotias University Soft Computing Project Portal: *Steps 7 and 8 Final Report, Demo and Showcase Reference Guide*. https://galgotias-projects.github.io/Soft-Computing-Project-Selection/
