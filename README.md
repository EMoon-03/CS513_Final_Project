# NYC Facade Safety Prediction

Predicting which New York City building facade inspections will be rated **Unsafe**, using three public city datasets.

A team project for CS 513 (Data Mining and Machine Learning) at Stevens Institute of Technology, Fall 2026, by Alessandro Koufos, Pedro Correa, Sneh Nada and Edward Moon.

## The short version

New York City requires an exterior wall inspection every five years for buildings taller than six stories. Each inspection is filed with the Department of Buildings and rated Safe, SWARMP (safe, but needs repairs) or Unsafe. About 23% of filings are rated Unsafe.

We asked two questions:

1. Can a model tell, from public records alone, which filings are likely to be rated Unsafe?
2. Does adding more public data about each building make that prediction better?

The answer to both is yes.

- **Data:** 53,501 inspection filings from 15,795 buildings, joined with city records on building characteristics and past violations.
- **Models:** 11 models compared on the same data, from Naive Bayes to XGBoost.
- **Best result:** XGBoost, with a ROC AUC of 0.824 on buildings it had never seen. (ROC AUC measures how well a model ranks risky filings above safe ones: 0.5 is a coin flip and 1.0 is perfect.)
- **What that means in practice:** of the 10% of filings the model scores as riskiest, 85.5% were rated Unsafe. That is 3.7 times the overall rate.
- **What helped most:** adding building characteristics such as age, height and number of units. Past violations added a little more.

This is a retrospective study of past ratings. It is not a tool for replacing an inspector. See [Limitations](#limitations).

![ROC AUC on held-out buildings for four models as data sources are added](results/xgboost_figures/xgboost_feature_steps.png)

*Each line is one model. Moving right adds a data source. The dashed line is a [published filings-only model](https://huggingface.co/iaac-maai/day2-team1-unsafe-facade), measured on its own test split, so it is a reference point and not a like-for-like comparison.*

## What the best model could do for inspectors

Suppose inspectors could review only part of the filings first, starting with the ones the model scores as riskiest. On the 10,706 held-out filings, 2,458 of which were rated Unsafe, XGBoost gives:

| Riskiest share reviewed | Filings reviewed | Rated Unsafe among them | Share of all Unsafe filings found |
|---:|---:|---:|---:|
| 5% | 535 | 95.1% | 20.7% |
| 10% | 1,071 | 85.5% | 37.3% |
| 20% | 2,141 | 65.2% | 56.8% |
| 30% | 3,212 | 51.5% | 67.3% |
| 50% | 5,353 | 38.2% | 83.2% |

Reviewing filings in random order would find Unsafe ratings 23.0% of the time in every row. Source: `results/xgboost_priority_metrics.csv`.

## How it works

```mermaid
flowchart LR
    A["Facade filings<br/>87,829 rows"] --> D["Modeling table<br/>53,501 filings<br/>15,795 buildings"]
    B["PLUTO building data<br/>858,312 rows"] --> D
    C["ECB violations<br/>1,847,310 rows"] --> D
    D --> E["Split by building<br/>80% train, 20% held out"]
    E --> F["11 models tuned with<br/>5-fold grouped<br/>cross-validation"]
    F --> G["Each model scored once<br/>on held-out buildings"]
```

1. **Download** three NYC Open Data sets (November 29, 2026 snapshot): facade filings, PLUTO and ECB violations.
2. **Build one table** with a row per filing. Unsafe is class 1; Safe and SWARMP are class 0. Only the earliest rated initial filing per building and inspection cycle is kept.
3. **Add features in three stages**, so each data source's contribution can be measured:

   | Feature stage | Source added | Inputs |
   |---|---|---:|
   | Filings only | DOB facade compliance filings | 19 |
   | + PLUTO | Building characteristics from the PLUTO tax-lot file | 28 |
   | + Violations | Each building's earlier DOB ECB violations | 34 |

4. **Split by building.** 12,636 buildings (42,795 filings) are used for training and 3,159 buildings (10,706 filings) are held out, with seed 513.
5. **Tune every model** with the same five folds, grouped by building, on the training buildings only.
6. **Score once** on the held-out buildings.

### Why the scores can be trusted

A model can look better than it is when information from the test data leaks into training. Four rules guard against that here:

- **No building is on both sides.** The split and the cross-validation folds are grouped by building, so a model is always tested on buildings it has not seen.
- **No information from the future.** Only violations dated strictly before a filing count toward that filing.
- **Preprocessing is fitted inside each fold.** Imputation, one-hot encoding and scaling are learned from the training part only.
- **The rules are tested.** Unit tests in `tests/` cover the label, the prior-violation rule, severity and building separation.

## Results

ROC AUC on the held-out buildings, from `results/comparison_table.csv`:

| Model | Filings only | + PLUTO | + Violations | Owner |
|---|---:|---:|---:|---|
| **XGBoost** | 0.759 | 0.817 | **0.824** | Edward Moon |
| Random Forest | 0.758 | 0.810 | 0.816 | Sneh Nada |
| Neural network | 0.756 | 0.777 | 0.779 | Edward Moon |
| Entropy tree (C4.5-style) | 0.752 | 0.766 | 0.771 | Sneh Nada |
| CART | 0.751 | 0.766 | 0.765 | Sneh Nada |
| AdaBoost | 0.707 | 0.753 | 0.764 | Edward Moon |
| kNN (distance-weighted) | 0.732 | 0.790 | 0.761 | Pedro Correa |
| kNN (uniform) | 0.725 | 0.742 | 0.736 | Pedro Correa |
| Logistic regression | 0.709 | 0.726 | 0.731 | Alessandro Koufos |
| Naive Bayes | 0.690 | 0.685 | 0.708 | Alessandro Koufos |
| Perceptron | 0.599 | 0.620 | 0.637 | Edward Moon |

For reference, two simple baselines score 0.574 (repeat each building's prior rating) and 0.500 (always predict "not Unsafe").

What the table shows:

- **XGBoost and Random Forest are close to level.** XGBoost scores higher on the held-out buildings (0.824 against 0.816) and in cross-validation (0.816 against 0.812), but the gap is smaller than the spread across folds.
- **More data helps.** Every model scores higher with all three sources than with filings alone. For XGBoost, PLUTO adds 0.057 and violations add a further 0.007.
- **The relationship is not linear.** The neural network beats the perceptron by 0.142 on the same inputs.
- **At the default decision rule**, XGBoost flags 43.2% of Unsafe filings, and 80.9% of the filings it flags are Unsafe.

XGBoost was added after the class presentation, so it is not in the slides.

### What drives the predictions

SHAP values show how much each input moves a model's score. For XGBoost, computed on all 10,706 held-out filings:

- The five inputs with the most influence are a prior Safe rating, years since the last violation, a prior Unsafe rating, building age and number of units.
- By data source, filing inputs carry 55.2% of the influence, PLUTO 27.7% and violations 17.1%.

The neural network and the tree models' permutation importance agree that the prior rating matters most. These are associations, not causes.

## Limitations

- **Retrospective.** The models predict ratings that were already recorded. They are not validated for use on new inspections and must not replace a qualified inspector.
- **Not a future test.** The held-out set contains unseen buildings across past inspection cycles, not a later cycle.
- **PLUTO is current, not historical.** It describes each building today, which may differ from its state at the time of an older filing.
- **Possible record-keeping pattern.** In cycles 6 and 7, filings with no prior result were rated Unsafe 53% of the time, against 18% in cycles 8 to 10. A model can learn that pattern.
- **Wall descriptions.** The frequent wall categories were chosen before splitting, and missing wall descriptions become zero flags.
- **The entropy tree is C4.5-style only.** It uses binary entropy splits, not full C4.5 gain ratio or multiway categorical splits. Depth and minimum-leaf limits are pre-pruning.
- **Live data changes.** Results come from the November 29, 2026 downloads. A fresh download may give different numbers.

## Team

| Member | Work | Code |
|---|---|---|
| Alessandro Koufos | Background, Naive Bayes, logistic regression | `notebooks/01_naive_bayes.ipynb` |
| Pedro Correa | Data preparation, kNN | `notebooks/02_knn.ipynb` |
| Sneh Nada | CART, entropy tree, Random Forest | `notebooks/03_decision_tree.ipynb` |
| Edward Moon | Neural network, perceptron, AdaBoost, SHAP, model comparison, XGBoost | `notebooks/04_neural_network.ipynb`, `notebooks/06_shap.ipynb`, `notebooks/08_xgboost.ipynb`, `src/teammate4.py` |

Slides, speaking notes and written reports for each part:

| Member | Slides | Write-up |
|---|---|---|
| Alessandro Koufos | 1–6 | `docs/teammate1_report.md`, `docs/teammate1_reproduction.md` |
| Pedro Correa | 7–11 | `presentations/Teammate_2_Speaking_Notes.txt` |
| Sneh Nada | 12–15 | `results/Teammate_3_Report.html` |
| Edward Moon | 16–22 | `docs/teammate4_report.md`, `docs/teammate4_reproduction.md` |

The [team PowerPoint](presentations/Team_Presentation.pptx) is the combined deck. Its appendix holds source code: Teammate 1's on slides 23–26, Teammate 2's on slides 27–31 and Teammate 4's, condensed, on slides 32–35. Individual speaking notes live alongside it.

## Built with

Python 3.12, pandas, NumPy, scikit-learn, XGBoost, SHAP, imbalanced-learn, matplotlib and Jupyter.

## Repository layout

- `src/`: shared code to download the data, check it, build the modeling table, prepare features and evaluate models. `src/teammate4.py` holds helpers for notebooks 04, 06 and 08 only.
- `notebooks/`: model notebooks and the executed team report, `00_final_report.ipynb`. Notebook 07 contains the simple baselines and the supplementary Random Forest SMOTE experiment. Notebook 08 adds XGBoost.
- `results/`: saved scores, cross-validation fold scores, predictions and the data audit files.
- `presentations/`: the team deck and individual speaking notes.
- `docs/`: written reports, reproduction guides and `AI_PROMPT_LOG.md`, the AI disclosure.
- `tests/`: unit tests for the data rules, with a small generated fixture.
- `config.py`, `requirements.txt` and the two `requirements-teammate*-lock.txt` files: settings and package versions.

The raw and processed data are not stored in Git. The next section rebuilds them.

## Reproduce

Run these commands from the repository root. They download the data, check it, build the modeling table, run the data tests and re-run the tree notebook. The other notebooks run the same way; see each contributor's notes below.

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

### Data snapshot (November 29, 2026)

`results/data_bundle/` holds the data behind the checked-in results, so the
table can be rebuilt without a live download: every facade filing, plus only
the PLUTO lots (13,088) and ECB violations (384,224) that belong to the
project's buildings. `results/samples/` holds the first 40 rows of each raw
file. To rebuild the modeling table from the snapshot:

```bash
python -c "import gzip, shutil, pathlib; raw = pathlib.Path('data/raw'); raw.mkdir(parents=True, exist_ok=True); [shutil.copyfileobj(gzip.open(f'results/data_bundle/{n}.csv.gz', 'rb'), open(raw / f'{n}.csv', 'wb')) for n in ('facades', 'pluto', 'ecb')]"
python -m src.build_table
```

This gives the same 53,501 filings and the same values as the table used for
the results.

## Glossary

| Term | Meaning |
|---|---|
| FISP | Facade Inspection Safety Program, the city rule that requires these inspections |
| DOB | New York City Department of Buildings |
| SWARMP | Safe With a Repair and Maintenance Program: safe now, but repairs are needed |
| PLUTO | The city's tax-lot database, with each building's age, size, floors and use |
| ECB violations | Violations issued by the DOB and heard by the Environmental Control Board |
| Held-out buildings | Buildings kept aside during training and used only to test the finished model |
| ROC AUC | How well a model ranks Unsafe filings above the rest: 0.5 is chance, 1.0 is perfect |
| Precision | Of the filings a model flags, the share that really are Unsafe |
| Recall | Of all Unsafe filings, the share the model flags |
| Cross-validation | Repeatedly training on part of the training data and checking on the rest, to choose settings |
| SHAP | A method that shows how much each input moves a model's score |

## Contributor notes

Details, file lists and reproduction steps for individual parts.

<details>
<summary><strong>Teammate 3: Sneh Nada (CART, entropy tree, Random Forest)</strong></summary>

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

#### Files

- `notebooks/03_decision_tree.ipynb`: executed models, tuning, diagrams and interpretation.
- `notebooks/00_final_report.ipynb`: the tree-model section added to the original team template.
- `presentations/Team_Presentation.pptx`: verified tree slides in the combined deck.
- `presentations/Teammate_3_Speaking_Notes.txt`: five-minute script and questions.
- `results/Teammate_3_Report.html`: measured results, explanations, references and limitations.
- `results/tree_results.csv` and `comparison_table.csv`: nine tree model/feature configurations.
- `results/cv_cart_*.csv`, `cv_c4_5_style_entropy_*.csv`, and `cv_random_forest_*.csv`: all candidate fold scores (900 CV fits).
- `results/tree_figures/`: split diagram, depth curve, importance plots and holdout diagnostics.
- `results/tree_predictions_*.csv`, `tree_first_splits.csv`, `cart_depth_curve.csv`, `rf_*importance.csv`, and `tree_priority_metrics.csv`: supporting evidence.
- `results/data_audit.json`, `data_check_report.txt`, `building_split.csv`, `cv_fold_audit.csv`, `missing_values.csv`, `metadata/`, and `source_row_counts.json`: shared input provenance and split checks used by the tree experiments.
- `requirements-teammate3-lock.txt`: tested package versions (Python 3.12.4).

#### Shared fixes required for these experiments

The verified wall source fields are `exterior_wall_type_s_` and
`exterior_wall_material_s_`. The hazard filter excludes Non-Hazardous values.
The evaluation helper bounds parallel workers (default two, configurable through
`CS513_CV_JOBS`) and saves every candidate's cross-validation scores. The fake
fixture uses the corrected wall field names. Regression checks cover initial
labels, strictly prior violation history, severity and building separation.

</details>

<details>
<summary><strong>Teammate 4: Edward Moon (neural network, perceptron, AdaBoost, SHAP, XGBoost)</strong></summary>

This contribution adds a neural network (multi-layer perceptron), a perceptron
and AdaBoost on the same three feature sets, the same seed-513 building split
and the same grouped folds as the tree models. It also applies one technique
beyond the course to the network: SHAP. The shared
files in `src/` and the other owners' notebooks are unchanged.
`results/comparison_table.csv` gains nine rows and the tree rows are untouched.

Full-feature held-out ROC AUC is 0.7792 for the neural network, 0.7641 for
AdaBoost and 0.6368 for the perceptron. At the default 0.5 decision rule the network's
Unsafe recall is 38.8% and precision is 71.2%. Its highest-risk 20% of filings
contains 50.8% of the Unsafe holdout cases. SHAP shows that the prior rating
moves the network's score most, which agrees with the tree models' permutation
importance. By data source, filing inputs carry 57.5% of the network's SHAP
impact, PLUTO inputs 33.2% and violation inputs 9.3%.

**XGBoost (added after the presentation).** `notebooks/08_xgboost.ipynb` adds
gradient-boosted trees with the same split, folds and feature steps. Cross-validation
chose depth 11, learning rate 0.03 and 300 rounds on all features. Held-out ROC AUC
is 0.824 (0.759 filings only, 0.817 with PLUTO), the highest of any model, with Unsafe
precision 80.9% and recall 43.2% at the default rule. The riskiest 10% of filings by
its score contain 37.3% of the Unsafe holdout cases, 85.5% of them Unsafe. Exact SHAP
(TreeExplainer) on all 10,706 holdout filings again ranks the prior rating first; by
source, filing inputs carry 55.2% of the impact, PLUTO 27.7% and violations 17.1%.

#### Teammate 4 files

- `notebooks/04_neural_network.ipynb`: the three models, three tuning sweeps, holdout diagnostics and conclusions.
- `notebooks/06_shap.ipynb`: SHAP on the network (which inputs and which data source move its score), with conclusions.
- `src/teammate4.py`: helpers used only by these two notebooks.
- `presentations/Team_Presentation.pptx`: slides 16–22 cover the Teammate 4 methods, SHAP, the comparison, findings and limitations. The appendix (slides 32–35) holds the condensed source of notebooks 04 and 06 and `src/teammate4.py`; the full code is in those files.
- `presentations/Teammate_4_Speaking_Notes.txt`: the full spoken script as plain text.
- `results/teammate4_results.csv`: nine model and feature-set rows (also added to `comparison_table.csv`).
- `results/cv_neural_network_*.csv`, `cv_perceptron_*.csv` and `cv_boosting_adaboost_*.csv`: all candidate fold scores.
- `results/teammate4_sweeps.csv`, `teammate4_priority_metrics.csv`, `teammate4_predictions_neural_network.csv`, `teammate4_shap_importance.csv` and `teammate4_shap_by_source.csv`: supporting evidence.
- `notebooks/08_xgboost.ipynb`: XGBoost on the three feature steps, the comparison with the team's models, the inspection ranking and SHAP, with conclusions.
- `results/xgboost_results.csv`, `xgboost_priority_metrics.csv`, `xgboost_shap_importance.csv`, `xgboost_shap_by_source.csv`, `cv_xgboost_*.csv` and `results/xgboost_figures/`: XGBoost evidence (its three rows are also in `comparison_table.csv`).
- `requirements-teammate4-lock.txt`: the extra packages and their tested versions.
- `docs/teammate4_report.md`: methods, results, beyond-class work and limitations.
- `docs/teammate4_reproduction.md`: run instructions, checks performed and the AI disclosure.
- `docs/AI_PROMPT_LOG.md`: the prompts behind the AI-generated code, as the course AI policy requires.

#### Reproduce Teammate 4

Build the table as described under "Reproduce", then run from the repository root:

```bash
pip install -r requirements-teammate3-lock.txt -r requirements-teammate4-lock.txt
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/04_neural_network.ipynb
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/06_shap.ipynb
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/08_xgboost.ipynb
```

Run notebook 04 first, because notebook 06 reads the network settings it chose
and notebook 08 compares against notebook 06's SHAP shares.
The checked-in results use the same modeling table, building split and folds as
the tree models.

#### Teammate 4 limitations

The limitations listed for the tree models apply here too. In addition: the
perceptron gives a signed distance, not a probability, so only its ranking is
used. SHAP values are averaged over 300 holdout filings and describe
what the network relies on, not causes. In cycles 6 and 7, filings with no prior
result were rated Unsafe 53% of the time, against 18% in cycles 8 to 10, which
looks like a record-keeping pattern a model can learn. Neural network results
can shift slightly with other package versions.

References: https://scikit-learn.org/stable/modules/neural_networks_supervised.html,
https://scikit-learn.org/stable/modules/ensemble.html#adaboost,
https://imbalanced-learn.org/stable/over_sampling.html, https://shap.readthedocs.io/
and https://xgboost.readthedocs.io/.

</details>

## Sources

- NYC DOB facade compliance filings: https://data.cityofnewyork.us/d/xubg-57si
- NYC PLUTO: https://data.cityofnewyork.us/d/64uk-42ks
- NYC DOB ECB violations: https://data.cityofnewyork.us/d/6bgk-3dad
- Decision trees: https://scikit-learn.org/stable/modules/tree.html
- Random Forest: https://scikit-learn.org/stable/modules/ensemble.html#forest
- Permutation importance: https://scikit-learn.org/stable/modules/permutation_importance.html
- Published filings-only reference model: https://huggingface.co/iaac-maai/day2-team1-unsafe-facade

## AI disclosure and license

`docs/AI_PROMPT_LOG.md` lists the prompts behind the AI-generated code, as the course AI policy requires. The code is released under the [MIT License](LICENSE).
