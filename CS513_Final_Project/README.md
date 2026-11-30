# CS 513: Predicting Unsafe NYC Building Facades

Can building characteristics and earlier violation history help predict whether
an initial NYC facade filing receives an Unsafe rating?

## Teammate 3 — Sneh Nada (20047008)

This contribution completes CART, a binary entropy-tree comparison, and Random
Forest across three feature sets: filings only, filings plus PLUTO, and filings
plus PLUTO plus earlier violations. The original notebooks for other owners
remain unchanged.

Sneh Nada is accountable only for Teammate 3's tree models, analysis, presentation,
and references. Teammate 2's data preparation and kNN are assigned to a different
team member; no ownership of that work is attributed to Sneh.

Full-feature held-out ROC AUC is 0.7652 for CART, 0.7711 for the entropy tree,
and 0.8156 for Random Forest. Forest Unsafe recall is 56.3%, precision is 63.0%,
and F1 is 0.5946 at the default decision rule. Its highest-risk 20% of filings
contains 55.7% of the Unsafe holdout cases.

## Files

- `notebooks/03_decision_tree.ipynb`: executed models, tuning, diagrams and interpretation.
- `notebooks/00_final_report.ipynb`: the tree-model section added to the original team template.
- `presentations/Teammate_3_Presentation.pptx`: four verified slides with editable diagrams/chart and speaker notes.
- `presentations/Teammate_3_Speaking_Notes.txt`: five-minute script and questions.
- `results/Teammate_3_Report.html`: measured results, explanations, references and limitations.
- `results/tree_results.csv` and `comparison_table.csv`: nine tree model/feature configurations.
- `results/cv_cart_*.csv`, `cv_c4_5_style_entropy_*.csv`, and `cv_random_forest_*.csv`: all candidate fold scores (900 CV fits).
- `results/tree_figures/`: split diagram, depth curve, importance plots and holdout diagnostics.
- `results/tree_predictions_*.csv`, `tree_first_splits.csv`, `cart_depth_curve.csv`, `rf_*importance.csv`, and `tree_priority_metrics.csv`: supporting evidence.
- `results/data_audit.json`, `data_check_report.txt`, `building_split.csv`, `cv_fold_audit.csv`, `missing_values.csv`, `metadata/`, and `source_row_counts.json`: shared input provenance and split checks used by the tree experiments.
- `requirements-teammate3-lock.txt`: tested package versions (Python 3.12.4).

## Reproduce

Run these commands from this inner project directory:

```bash
pip install -r requirements-teammate3-lock.txt
python -m src.download_data
python -m src.data_check
python -m src.build_table
python -m unittest tests.test_data_rules -v
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/03_decision_tree.ipynb
```

Raw and processed datasets and fitted model binaries are excluded from Git.
The notebook saves local fitted estimators under `results/tree_models/`.
The checked-in results use the November 29, 2026 downloads: 87,829 facade rows,
858,312 PLUTO rows and 1,847,310 ECB rows. The modeling table contains 53,501
filings from 15,795 buildings. Live downloads may change the results.

## Shared fixes required for these experiments

The verified wall source fields are `exterior_wall_type_s_` and
`exterior_wall_material_s_`. The hazard filter excludes Non-Hazardous values.
The evaluation helper bounds parallel workers (default two, configurable through
`CS513_CV_JOBS`) and saves every candidate's cross-validation scores. The fake
fixture uses the corrected wall field names. Regression checks cover initial
labels, strictly prior violation history, severity and building separation.

## Method and limitations

Unsafe is class 1; Safe and SWARMP are class 0. Keep the earliest rated initial
filing per building-cycle, with violations strictly before the filing date.
Seed 513 assigns 80% of buildings to training and 20% to testing. Five-fold
StratifiedGroupKFold tunes on training buildings. Imputation and one-hot encoding
are fitted inside the folds; trees do not require scaling.

The entropy tree is C4.5-style only. It uses binary entropy splits, not full
C4.5 gain ratio or native multiway categorical splitting. Depth and minimum-leaf
limits are pre-pruning. Current PLUTO is not a historical snapshot, the inherited
wall vocabulary is chosen before splitting, missing wall descriptions become
zero flags, and the building holdout spans historical cycles rather than a
future cycle. Importance reflects association, not cause.

## Teammate 4 — Edward Moon (20044852)

This contribution adds a neural network (multi-layer perceptron), a perceptron
and AdaBoost on the same three feature sets, the same seed-513 building split
and the same grouped folds as the tree models. It also applies three techniques
beyond the course to the network: threshold tuning, SMOTE and SHAP. The shared
files in `src/` and the other owners' notebooks are unchanged.
`results/comparison_table.csv` gains nine rows and the tree rows are untouched.

Full-feature held-out ROC AUC is 0.7792 for the neural network, 0.7641 for
AdaBoost and 0.6368 for the perceptron. At the default 0.5 cut-off the network's
Unsafe recall is 38.8% and precision is 71.2%. Its highest-risk 20% of filings
contains 50.8% of the Unsafe holdout cases. A cut-off of 0.131, chosen on the
training buildings for 80% recall, gives 87.1% recall and 31.0% precision on the
holdout and flags 64.5% of filings. SMOTE raises recall to 57.9% at the 0.5
cut-off but lowers ROC AUC to 0.7564.

### Teammate 4 files

- `notebooks/04_neural_network.ipynb`: the three models, three tuning sweeps, holdout diagnostics and conclusions.
- `notebooks/06_threshold_smote_shap.ipynb`: threshold tuning, SMOTE and SHAP on the network, with conclusions.
- `src/teammate4.py`: helpers used only by these two notebooks.
- `presentations/Teammate_4_Presentation.pptx`: slides 16 to 21 of the team deck, with a five-minute spoken script in the speaker notes.
- `presentations/Teammate_4_Speaking_Notes.txt`: the same script as plain text, with likely questions and answers.
- `results/teammate4_results.csv`: nine model and feature-set rows (also added to `comparison_table.csv`).
- `results/cv_neural_network_*.csv`, `cv_perceptron_*.csv` and `cv_boosting_adaboost_*.csv`: all candidate fold scores.
- `results/teammate4_sweeps.csv`, `teammate4_priority_metrics.csv`, `teammate4_predictions_neural_network.csv`, `teammate4_threshold.csv`, `teammate4_smote.csv` and `teammate4_shap_importance.csv`: supporting evidence.
- `requirements-teammate4-lock.txt`: the two extra packages and their tested versions.
- `docs/AI_PROMPT_LOG.md`: the prompts behind the AI-generated code, as the course AI policy requires.

### Reproduce Teammate 4

Build the table as described under "Reproduce", then run from this inner
project directory:

```bash
pip install -r requirements-teammate3-lock.txt -r requirements-teammate4-lock.txt
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/04_neural_network.ipynb
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/06_threshold_smote_shap.ipynb
```

Run notebook 04 first. Notebook 06 reads the network settings it chose. The
checked-in results use the same modeling table as the tree models: the rebuilt
table has the SHA-256 recorded in `results/teammate3_verification.json` (with
Windows line endings), the same building split and the same five folds. They
were produced on Python 3.12.3 on Linux.

### Teammate 4 limitations

The limitations listed for the tree models apply here too. In addition: the
perceptron gives a signed distance, not a probability, so only its ranking is
used. The tuned cut-off came out higher in recall on the holdout than on the
training buildings, so it should be set from inspection capacity, not from a
recall target. SHAP values are averaged over 300 holdout filings and describe
what the network relies on, not causes. In cycles 6 and 7, filings with no prior
result were rated Unsafe 53% of the time, against 18% in cycles 8 to 10, which
looks like a record-keeping pattern a model can learn. Neural network results
can shift slightly with other package versions.

References: https://scikit-learn.org/stable/modules/neural_networks_supervised.html,
https://scikit-learn.org/stable/modules/ensemble.html#adaboost,
https://imbalanced-learn.org/stable/over_sampling.html and https://shap.readthedocs.io/.

## Sources

- NYC DOB facade compliance filings: https://data.cityofnewyork.us/d/xubg-57si
- NYC PLUTO: https://data.cityofnewyork.us/d/64uk-42ks
- NYC DOB ECB violations: https://data.cityofnewyork.us/d/6bgk-3dad
- Decision trees: https://scikit-learn.org/stable/modules/tree.html
- Random Forest: https://scikit-learn.org/stable/modules/ensemble.html#forest
- Permutation importance: https://scikit-learn.org/stable/modules/permutation_importance.html
