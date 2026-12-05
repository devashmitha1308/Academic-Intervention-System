# Step 4: Baseline Comparison

## Objective

Compare a simple assessment-based threshold baseline with the previously trained Artificial Neural Network (ANN) on the same validation and test splits with strict student-level group isolation.

## Dataset

- Training rows: 22,842 (20,149 unique students)
- Validation rows: 4,857 (4,318 unique students)
- Test rows: 4,894 (4,318 unique students)
- Target column: `risk`
- Positive class: `1` (at-risk student needing intervention)
- Negative class: `0` (not classified as at-risk)
- Cross-split student overlap: **0 (0.00%)**

## Baseline Rule

The baseline predicts risk class `1` when `assessment_average` is less than or equal to 50. Otherwise, it predicts class `0`.

The threshold is fixed at 50 and is not tuned using validation or test outcomes.

## Validation Results

| Metric | Threshold Baseline | Majority Dummy | Decision Tree (d=4) | Logistic Regression | ANN |
|---|---:|---:|---:|---:|---:|
| Accuracy | 0.7186 | 0.5285 | 0.7766 | 0.8112 | **0.8229** |
| Precision | **0.9237** | 0.5285 | 0.8788 | 0.8631 | 0.8853 |
| Recall | 0.5095 | **1.0000** | 0.6697 | 0.7639 | 0.7639 |
| F1 Score | 0.6568 | 0.6915 | 0.7601 | 0.8105 | **0.8202** |
| False Positives | **108** | 2,290 | 237 | 311 | 254 |
| False Negatives | 1,259 | **0** | 848 | 606 | 606 |

## Test Results

| Metric | Threshold Baseline | Majority Dummy | Decision Tree (d=4) | Logistic Regression | ANN |
|---|---:|---:|---:|---:|---:|
| Accuracy | 0.7274 | 0.5315 | 0.7912 | 0.8200 | **0.8282** |
| Precision | **0.9295** | 0.5315 | 0.8961 | 0.8632 | 0.8823 |
| Recall | 0.5271 | **1.0000** | 0.6867 | 0.7859 | 0.7809 |
| F1 Score | 0.6727 | 0.6941 | 0.7775 | 0.8227 | **0.8285** |
| False Positives | **104** | 2,293 | 207 | 324 | 271 |
| False Negatives | 1,230 | **0** | 815 | 557 | 570 |

## Course-Module Subgroup Comparison (Held-Out Test Set)

| Module | Rows | Baseline Acc | ANN Acc | Baseline F1 | ANN F1 | Baseline FN | ANN FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| AAA | 119 | 0.7983 | 0.7815 | 0.4000 | **0.4583** | 20 | **17** |
| BBB | 1,131 | 0.6914 | **0.8019** | 0.6353 | **0.7871** | 283 | **173** |
| CCC | 662 | 0.7568 | **0.8459** | 0.7643 | **0.8756** | 156 | **58** |
| DDD | 943 | 0.7222 | **0.8388** | 0.6781 | **0.8538** | 258 | **90** |
| EEE | 451 | 0.7916 | **0.8625** | 0.7202 | **0.8418** | 93 | **49** |
| FFF | 1,204 | 0.7043 | **0.8430** | 0.6345 | **0.8536** | 352 | **110** |
| GGG | 384 | 0.7708 | **0.7760** | **0.6765** | 0.6692 | **68** | 73 |

## Interpretation

The ANN achieves the highest accuracy (82.82%) and F1 score (0.8285) across all five benchmarked methods on the unseen test split, and outperforms the threshold baseline in F1 score across 6 of 7 individual course modules.

On the test split, the threshold baseline produces 1,230 false negatives compared with 570 for the ANN — meaning the ANN cuts missed at-risk students by more than half (53.66% reduction). For an early academic-support tool, minimizing missed at-risk students is critical for proactive mentoring.

These results support further evaluation of the ANN as a decision-support aid. They do not establish that either model is suitable for automated high-stakes administrative decisions.

## Reproducibility and Outputs

Run the comparison from the repository root:

```powershell
python src/compare_baseline.py
```

Generated files:

- `data/reports/step4_baseline_metrics.csv`
- `data/reports/step4_comparison.csv`
- `data/reports/step4_validation_paired_predictions.csv`
- `data/reports/step4_test_paired_predictions.csv`
- `results/step4_baseline_vs_ann.png`

The script checks that the ANN's actual labels match the split labels row by row before comparing predictions.

## Limitations

The baseline uses only assessment average. It does not account for all student circumstances and should not be used to punish or label students permanently.

The current comparison does not constitute a complete fairness audit. Additional checks across relevant student groups and review by educators are needed before real-world use.
