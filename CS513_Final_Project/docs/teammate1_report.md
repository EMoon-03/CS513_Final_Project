# Teammate 1: probabilistic and linear classifiers

## Research question
Can filing attributes, PLUTO building characteristics and strictly earlier violations improve ranking of UNSAFE facade filings? The experiment predicts recorded professional ratings retrospectively.

## Methods
Bernoulli Naive Bayes uses binary indicators and assumes conditional independence given the class. The alpha grid tests smoothing. Logistic regression uses imputed, scaled numeric and one-hot encoded categorical inputs with L2 regularization; C controls the inverse regularization strength. Both run all three feature stages with the shared seed-513 building holdout and five training-only stratified group folds. The notebook exports ROC AUC, average precision, recall, precision, F1, accuracy and confusion counts, as well as conditional probabilities, odds ratios, tuning scores, ROC and precision-recall curves, and fixed-budget ranking metrics. OLAP-style training pivots report cell counts and Unsafe rates by borough/cycle and borough/age.

## Latest presentation-reported findings (pending reproduction)
Naive Bayes AUC: 0.690, 0.685, 0.707. Logistic Regression AUC: 0.710, 0.726, 0.732. The latter consistently improves as the feature sources are added. Correlated inputs may contribute to the Naive Bayes pattern, but the experiment does not establish that explanation. The deck reports that prior Unsafe status is a strong signal. A reported odds ratio of 4.05 describes odds, not probability or causation; confirm the coding, model and estimate when the matching dataset is available.

## Limitations
The November 29 snapshot is excluded from Git. Do not mix the separately tested November 27 results with the current shared comparison. Current PLUTO is not historical, and a building holdout is not a future-cycle test. This model must not replace a qualified inspector.

See `teammate1_reproduction.md` for AI disclosure, provenance and run instructions.
