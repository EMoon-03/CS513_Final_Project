# Teammate 1: probabilistic and linear classifiers

## Research question
Can filing attributes, PLUTO building characteristics and strictly earlier violations improve ranking of UNSAFE facade filings? The experiment predicts recorded professional ratings retrospectively.

## Methods
Bernoulli Naive Bayes uses binary indicators and assumes conditional independence given the class. The alpha grid tests smoothing. Logistic regression uses imputed, scaled numeric and one-hot encoded categorical inputs with L2 regularization; C controls the inverse regularization strength. Both run all three feature stages with the shared seed-513 building holdout and five training-only stratified group folds. The notebook exports ROC AUC, average precision, recall, precision, F1, accuracy and confusion counts, as well as conditional probabilities, odds ratios, tuning scores, ROC and precision-recall curves, and fixed-budget ranking metrics. OLAP-style training pivots report cell counts and Unsafe rates by borough/cycle and borough/age.

## Earlier presentation-reported findings (superseded)
The earlier team deck reported Naive Bayes AUC of 0.690, 0.685, 0.707 and Logistic Regression AUC of 0.710, 0.726, 0.732. The November 29 reproduction below replaces these figures. Logistic Regression consistently improves as the feature sources are added. Correlated inputs may contribute to the Naive Bayes pattern, but the experiment does not establish that explanation. The deck reports that prior Unsafe status is a strong signal. The earlier deck reported an odds ratio of 4.05; the reproduced value is 3.67. An odds ratio describes odds, not probability or causation.

## Limitations
The November 29 snapshot is excluded from Git. Do not mix the separately tested November 27 results with the current shared comparison. Current PLUTO is not historical, and a building holdout is not a future-cycle test. This model must not replace a qualified inspector.

## November 29 snapshot reproduction

The integration run reproduced the two models using scikit-learn 1.6.1, the
matching raw-file hashes, the audited building split, and the corrected severity
feature. The shared comparison now includes these results.

| Model | Filings | + PLUTO | + Violations |
|---|---:|---:|---:|
| Naive Bayes | 0.690 | 0.685 | 0.708 |
| Logistic Regression | 0.709 | 0.726 | 0.731 |

The leading positive indicator in both models was a previous Unsafe rating.
For the reproduced logistic model the corresponding odds ratio was 3.67 per
encoded unit, holding the other encoded inputs fixed.

See `teammate1_reproduction.md` for AI disclosure, provenance and run instructions.
