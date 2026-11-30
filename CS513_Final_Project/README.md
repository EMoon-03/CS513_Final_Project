## Teammate 3: Sneh Nada (20047008), November 30, 2026

Tree-model work is complete on the shared real-data table. CART, the entropy-based
C4.5-style comparison and Random Forest were tuned on all three feature sets.
Full-feature test ROC AUC: CART 0.7652; entropy 0.7711; Random Forest 0.8156.
See `notebooks/03_decision_tree.ipynb`, `results/Teammate_3_Report.html`,
`tree_results.csv`, `tree_first_splits.csv`, `cart_depth_curve.csv`,
`rf_permutation_importance.csv`, `tree_priority_metrics.csv`, and `tree_figures/`.
All CV candidate scores and the holdout predictions are saved. The slide section
and five-minute speaking script use measured results. Other owners' supplied
slides are retained in the group deck and are not independently rerun here.
The earlier Teammate 2 files remain available as shared data/kNN work.

# CS 513 Final Project: Predicting Unsafe NYC Building Facades

Stevens Institute of Technology, CS 513 (Data Mining & Machine Learning), Fall 2026.

**Question.** Can building traits and construction-safety history predict whether a
New York City facade inspection (FISP / Local Law 11) comes back **Unsafe**?

**Status (November 30, 2026): data preparation, kNN, and Teammate 3 tree experiments have real-data outputs.**
Sneh Nada (20047008) downloaded and validated all three datasets, built the shared
table, and executed uniform and distance-weighted kNN. Sneh is now assigned to
Teammate 3, with completed CART, entropy-tree and Random Forest experiments.
The Naive Bayes and neural-network templates still need their owners' runs.

The shared table contains 53,501 filings from 15,795 buildings. PLUTO matches
98.13% of buildings in the rated initial-filings check. The strongest kNN
configuration by training CV uses filings + PLUTO, distance weights and k=51:
held-out ROC AUC 0.7899, recall 30.39%, precision 82.54%. Adding violations lowered
the kNN score. These are retrospective results with limitations documented in
`results/Teammate_2_Report.html` and `notebooks/02_knn.ipynb`.

Data preparation and kNN results:

- `data/processed/facade_table.csv`: shared real-data modeling table.
- `results/data_check_report.txt`, `data_audit.json`, `missing_values.csv`:
  data quality and provenance; all raw row counts match the official API counts.
- `results/building_split.csv`, `cv_fold_audit.csv`: fixed building split and fold checks.
- `notebooks/02_knn.ipynb`: executed experiment, figures and interpretation.
- `results/knn_results.csv`, `knn_cv_selection.csv`, `cv_knn_*.csv`: test results,
  training-CV selection and all candidate fold scores.
- `results/knn_best_test_predictions.csv`: predictions for the CV-selected
  filings + PLUTO model; `knn_test_predictions.csv` is the full-feature model.
- `results/figures/`: both models' diagnostics and comparison figures.
- `results/Teammate_2_Report.html`: report and presentation content.
- `requirements-teammate2-lock.txt`: tested Python package versions.

Recheck with `python -m src.teammate2_audit` and
`python -m unittest tests.test_data_rules -v`. Run the other models on this exact
table with the existing shared `prep` and `evaluate` helpers. The complete
team report still requires the other owners' sections and final conclusions.

## Start here (first day)

```bash
pip install -r requirements.txt

python -m src.download_data      # 1. download the three raw files (large, be patient)
python -m src.data_check         # 2. the go / no-go numbers -> results/data_check_report.txt
python -m src.build_table        # 3. join everything -> data/processed/facade_table.csv
jupyter notebook notebooks/      # 4. one notebook per model
```

The current column mappings were verified against the official schemas.
If a future dataset version changes them, fix them in `FACADE_COLS` and run the check again.

Post `results/data_check_report.txt` in the group chat. It holds the numbers for
the go / no-go decision:

1. How many initial filings are rated Safe, SWARMP and Unsafe.
2. What share of buildings match a PLUTO record (target: 90% or more).
3. What share of filings have a readable date.

## Who does what

| Teammate | Model notebook | Shared job |
| --- | --- | --- |
| 1 | `01_naive_bayes.ipynb` | Domain lead: problem statement, feature review |
| 2 | `02_knn.ipynb` | Data owner: `download_data`, `data_check`, `build_table` |
| 3 | `03_decision_tree.ipynb` | Deck owner: slides, references |
| 4 | `04_neural_network.ipynb`, `05_comparison.ipynb` | Project lead: repo, helpers, comparison, extras |

## Layout

```
config.py              settings everyone shares: seed, paths, dataset IDs, column names
src/download_data.py   downloads the raw files from NYC Open Data
src/data_check.py      the go / no-go check
src/build_table.py     joins filings + PLUTO + violations into one table
src/prep.py            the split by building and the data preparation
src/evaluate.py        tuning, scoring, baselines, the comparison table
src/plots.py           one chart style for all figures
notebooks/             00_final_report is the one notebook to hand in (problem,
                       data, exploration, results, conclusion); 01-04 are one
                       per model; 05 is the comparison
results/               comparison_table.csv and the data check report
tests/make_fake_data.py  fake raw files for testing the code
```

## Rules built into the code

- **Split by building.** 80% of buildings train, 20% test, seed 513. No building is
  in both. Tuning uses 5-fold cross-validation grouped by building.
- **Initial filings only.** Amended and subsequent filings reveal the answer.
- **No future information.** Violations count only if issued before the filing
  date. A PLUTO alteration counts only if it happened before the filing year.
- **Three feature steps.** Every model is trained on filing features only (`f_`),
  then with PLUTO (`p_`), then with violation history (`v_`). The change between
  steps answers our question.
- **Same metrics for everyone.** ROC AUC, recall, precision and F1 on the Unsafe
  class, plus the confusion matrix. Accuracy is reported but is not the headline.
- **Label.** `is_unsafe` = 1 for Unsafe, 0 for Safe or SWARMP. The three-way rating
  is kept in the `rating` column for a possible second experiment.

One change from the written plan: there is no "open violations" feature. The
open or closed status in the violations file is today's status, which nobody
knew on the inspection date, so using it would leak the future.

## What is verified and what is not

| Item | Status |
| --- | --- |
| Data pipeline and kNN | Executed on the complete real downloads on November 29, 2026 |
| Facade columns `bin`, `cycle`, `filing_type`, `current_status` | Seen on the dataset page |
| Other facade column names in `config.py` | Verified against the API schema; wall mappings corrected |
| PLUTO column names | Selected columns verified against the API schema |
| ECB columns `bin`, `issue_date`, `severity`, `violation_type` | Seen in a published schema |
| kNN and baseline scores | Real-data held-out results saved in `results/` |
| Tree model scores | Nine real-data model/feature configurations executed November 30, 2026 |
| Naive Bayes and neural-network scores | Original templates remain |

## Test the code without the real data

```bash
python -m tests.make_fake_data data_fake
CS513_DATA_DIR=data_fake CS513_RESULTS_DIR=data_fake/results python -m src.data_check
CS513_DATA_DIR=data_fake CS513_RESULTS_DIR=data_fake/results python -m src.build_table
```

Never put fake-data results in the slides.

## Sources

- DOB NOW: Safety, Facades Compliance Filings, NYC Open Data, dataset `xubg-57si`.
- Primary Land Use Tax Lot Output (PLUTO), NYC Dept. of City Planning, dataset `64uk-42ks`.
- DOB ECB Violations, NYC Open Data, dataset `6bgk-3dad`.
- Published filings-only model used as a reference point (ROC AUC 0.766):
  https://huggingface.co/iaac-maai/day2-team1-unsafe-facade
-Plus any other data sources too
