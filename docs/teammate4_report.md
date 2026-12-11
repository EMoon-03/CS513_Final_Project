# Teammate 4: neural network, perceptron and AdaBoost

Edward Moon, CS 513, Fall 2026

## Research question

Does adding PLUTO building characteristics and earlier DOB ECB violations to the façade filing improve the ranking of filings rated Unsafe? The label is 1 for an Unsafe rating and 0 for Safe or SWARMP. Each row is one initial filing, and the study is retrospective.

## Methods

Three classifiers are trained on the team's three feature stages (filings only, + PLUTO, + violations):

- **Neural network.** A multi-layer perceptron (`MLPClassifier`) with ReLU units, the Adam optimizer and early stopping on a 10% validation split of the training data. Grid: hidden layers (32), (64) or (64, 32), and weight penalty `alpha` 0.0001 or 0.01.
- **Perceptron.** A single-layer linear model with no hidden units, used as the baseline for the network. Grid: penalty none or L2, `alpha` 0.0001 or 0.001, class weights none or balanced. It returns a signed distance from its boundary, which `ScoredPerceptron` maps to the range 0 to 1 without changing the order of the filings, so ROC AUC is unaffected.
- **AdaBoost.** scikit-learn's `AdaBoostClassifier` with its default depth-1 trees. Grid: 100 or 300 rounds, learning rate 0.5 or 1.0.

All three use the team's shared code: the seed-513 split by building (42,795 training and 10,706 holdout filings, with no building on both sides), five stratified folds grouped by building, and selection by cross-validated ROC AUC. Inputs are imputed and one-hot encoded by the shared preprocessor, and scaled for the network and the perceptron. The holdout is scored once per model and feature stage.

## Results

Holdout ROC AUC by feature stage, with recall and precision for the Unsafe class at the default 0.5 decision rule on all features:

| Model | Filings only | + PLUTO | + Violations | Recall | Precision | Selected settings (all features) |
|---|---:|---:|---:|---:|---:|---|
| Neural network | 0.756 | 0.777 | 0.779 | 38.8% | 71.2% | layers 64 + 32, alpha 0.01 |
| AdaBoost | 0.707 | 0.753 | 0.764 | 28.5% | 66.7% | 300 rounds, rate 1.0 |
| Perceptron | 0.599 | 0.620 | 0.637 | 58.3% | 31.9% | no penalty, balanced class weights |

- The neural network is the strongest of the three, and most of its gain comes with PLUTO.
- The hidden layers add 0.142 ROC AUC over the perceptron on the same inputs, so the relationship between the inputs and an Unsafe rating is not linear.

### Tuning (cross-validation on the training buildings only)

| Setting | Values tested | Result |
|---|---|---|
| Network size | (32), (64), (64, 32) | 0.7736, 0.7762, 0.7784; a range of 0.005 |
| Learning rate | 0.0001, 0.001, 0.01, 0.1 | 0.7655, 0.7784, 0.7769, 0.7375; best at 0.001 |
| Boosting rounds | 25 to 400 | 0.7629 at 200 and 0.7648 at 400; gains level off |

### Practical performance of the network on the holdout

| Highest-risk share reviewed | Unsafe filings included | Precision |
|---:|---:|---:|
| 10% | 33.8% | 77.6% |
| 20% | 50.8% | 58.3% |
| 30% | 61.7% | 47.2% |

## Beyond class

One technique beyond the course is applied to the neural network: SHAP.

- **Method.** The model-agnostic permutation explainer is applied to 300 holdout filings with 100 training filings as the reference group. The inputs with the largest average impact are a prior Safe rating (0.063, lowers the score), no prior result (0.045, raises it), ever altered (0.034, lowers it), a prior Unsafe rating (0.032, raises it) and building age (0.029, raises it).
- **By data source.** Adding up the average impact of every input from each source, filing inputs account for 57.5% of the total, PLUTO inputs for 33.2% and violation inputs for 9.3%. The network uses the added data and leans on PLUTO far more than on violations, which matches its scores: PLUTO adds 0.021 ROC AUC and violations add 0.002.

## Comparison with the team's models

On all features, Random Forest (0.816, Teammate 3) is ahead of the neural network (0.779). The network is ahead of both single trees (CART 0.765, entropy tree 0.771), and AdaBoost (0.764) is level with CART. SHAP agrees with the tree models' permutation importance, which also ranks the prior rating first.

The comparison slide also lists Naive Bayes, logistic regression and kNN. Those models are run by Teammates 1 and 2 on the same November 29 table, and their scores are in `results/comparison_table.csv`.

## Added after the presentation: XGBoost

The team had not tried gradient boosting with a modern library, so `notebooks/08_xgboost.ipynb` adds XGBoost on the same split, folds and feature steps. Inputs use the `plain` preparation (no scaling), each tree sees 80% of the rows and 80% of the inputs, and cross-validation chooses the depth (5, 7, 9 or 11), learning rate (0.03 or 0.05) and rounds (300 or 600).

| Features | Test ROC AUC | Recall | Precision | CV ROC AUC | Chosen settings |
|---|---:|---:|---:|---:|---|
| Filings only | 0.759 | 29.7% | 75.8% | 0.750 | depth 7, rate 0.03, 300 rounds |
| + PLUTO | 0.817 | 44.8% | 80.7% | 0.805 | depth 11, rate 0.03, 600 rounds |
| + Violations | 0.824 | 43.2% | 80.9% | 0.816 | depth 11, rate 0.03, 300 rounds |

- XGBoost has the highest held-out ROC AUC of any model (0.824, against 0.816 for Random Forest and 0.779 for the network). Cross-validation agrees on the order (0.816 against 0.812), but the gap is smaller than the spread across folds (about 0.006), so XGBoost and Random Forest are close to level.
- The chosen settings sit at the edge of the grid, but the best few differ by under 0.002 in cross-validation, inside the fold noise.
- Reviewing the riskiest 10% of filings finds 37.3% of the Unsafe holdout cases at 85.5% precision (the network: 33.8% at 77.6%).
- Exact SHAP (TreeExplainer) on all 10,706 holdout filings ranks the prior rating first, as for the network. By source, filing inputs carry 55.2% of the impact, PLUTO 27.7% and violations 17.1%, so XGBoost uses the violation history more than the network does (9.3%).

## Limitations

- The rating is an engineer's professional judgment, so the models learn recorded ratings, not structural condition.
- Only buildings that filed are in the data.
- PLUTO describes each building as it is today, not at the time of filing.
- The holdout is a set of unseen buildings, not a future inspection cycle.
- Results come from one split. No confidence intervals were computed.
- SHAP shows what the network relies on. It does not show causes.

## References

- Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830. Used for the perceptron, the neural network and AdaBoost.
- Chen, T., & Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. *Proceedings of KDD 2016*, 785–794. Used for XGBoost.
- Lundberg, S. M., & Lee, S.-I. (2017). A Unified Approach to Interpreting Model Predictions. *Advances in Neural Information Processing Systems 30*. The source for SHAP.
- Larose, D. T. *Discovering Knowledge in Data*. Wiley. The course text.

## Files

- `presentations/Team_Presentation.pptx`: slides 16 to 22 (SHAP is slide 18), with the condensed Teammate 4 source code in the appendix (slides 32 to 35).
- `notebooks/04_neural_network.ipynb`: the three models, the tuning sweeps and the practical-performance table.
- `notebooks/06_shap.ipynb`: SHAP on the network, by input and by data source.
- `notebooks/08_xgboost.ipynb`: XGBoost, added after the presentation, with SHAP.
- `src/teammate4.py`: helpers used only by these two notebooks.
- `results/teammate4_*.csv` and `results/cv_{neural_network,perceptron,boosting_adaboost}_*.csv`: the numbers behind this report.

See `teammate4_reproduction.md` for run instructions, the checks performed and the AI disclosure.
