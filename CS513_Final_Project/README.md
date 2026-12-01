# CS 513: Predicting Unsafe NYC Building Facades

Can building characteristics and earlier violation history help predict whether
an initial NYC facade filing receives an Unsafe rating?

## Team presentation and report

Use [Team Presentation](presentations/Team_Presentation.pptx) for the combined
presentation. [Edward Moon's section deck](presentations/Teammate_4_Presentation.pptx)
and its speaking notes are the versions from commit `37d97b6`. The other
individual section decks and speaking notes also live alongside the team deck.
[Pedro Correa's Teammate 2 notes](presentations/Teammate_2_Speaking_Notes.txt)
cover data preparation and kNN on slides 7–11.
The [team report](notebooks/00_final_report.ipynb) uses the shared November 29
snapshot. The combined slides preserve an earlier run of the analysis. For
the verified tree run, the report gives CART an AUC of 0.7652 and Random Forest
56.3% recall and 63.0% precision at the default cutoff.

The supplemental rows were reproduced on the November 29 inputs using Python
3.12.16 and scikit-learn 1.6.1. The nine verified tree rows retain their original
run values. See [the shared comparison](results/comparison_table.csv) and
[the diagnostic results](results/supplemental_diagnostics.json).

To reproduce the additional models, use the fixed snapshot documented in
`results/data_audit.json` and rebuild the modeling table. Run the Naive Bayes
and logistic regression notebook with its snapshot guard enabled as described
in [Teammate 1's reproduction notes](docs/teammate1_reproduction.md), then run
the kNN, neural network and comparison notebooks. The existing tree outputs
already cover the three tree models. With `imbalanced-learn==0.13.0` and
`shap==0.47.2` installed alongside the lock file, run
`python -m src.supplemental` after the model notebooks to add the single-layer
network and AdaBoost scores and reproduce the kNN and Random Forest diagnostics.
The threshold and SHAP diagnostics apply to a refit and are reported separately.

See the [AI assistance log](docs/AI_PROMPT_LOG.md) for the team-level disclosure.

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
The tree notebook saves local fitted estimators under `results/tree_models/`.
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

## Sources

- NYC DOB facade compliance filings: https://data.cityofnewyork.us/d/xubg-57si
- NYC PLUTO: https://data.cityofnewyork.us/d/64uk-42ks
- NYC DOB ECB violations: https://data.cityofnewyork.us/d/6bgk-3dad
- Decision trees: https://scikit-learn.org/stable/modules/tree.html
- Random Forest: https://scikit-learn.org/stable/modules/ensemble.html#forest
- Permutation importance: https://scikit-learn.org/stable/modules/permutation_importance.html
