# Teammate 4: reproduction and AI disclosure

Edward Moon, CS 513, Fall 2026

These steps work on Windows, macOS and Linux. Every command after step 2 is the same on all three.

## What is reproduced

The neural network, perceptron and AdaBoost results and the SHAP analysis in `teammate4_report.md`. The saved results use the team's November 29, 2026 data build: 53,501 filings from 15,795 buildings, with 42,795 training and 10,706 holdout filings.

## What you need

- Python 3.12 (the python.org installer, Anaconda and Homebrew all work).
- Git, or the repository downloaded as a ZIP file from GitHub.
- An internet connection for the packages and the three public datasets.
- No GPU. Everything runs on an ordinary laptop processor.

## Step 1. Get the code

```bash
git clone https://github.com/EMoon-03/CS513_Final_Project.git
cd CS513_Final_Project
```

All later commands are run from this repository root folder.

## Step 2. Create an environment

Windows (PowerShell):

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS or Linux (Terminal):

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Then, on any system:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-teammate3-lock.txt -r requirements-teammate4-lock.txt
```

The two lock files pin the versions behind the saved results: numpy 2.2.5, pandas 2.2.3, scipy 1.15.2, scikit-learn 1.6.1, matplotlib 3.10.0, imbalanced-learn 0.13.0 and shap 0.54.1.

## Step 3. Build the data

Raw and processed data are not stored in Git. These commands download the public NYC Open Data files, check them, build the modeling table and run the unit tests:

```bash
python -m src.download_data
python -m src.data_check
python -m src.build_table
python -m unittest tests.test_data_rules -v
```

The downloads total about 2.8 million rows, so the first command takes a while. NYC Open Data is updated over time, so a fresh download can differ from the November 29 files. To match the saved results exactly, use the November 29 raw files from the team's data owner, place them in `data/raw/`, and compare the build with `results/data_audit.json`, `results/building_split.csv` and `results/cv_fold_audit.csv`.

## Step 4. Run the notebooks

```bash
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/04_neural_network.ipynb
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/06_shap.ipynb
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 notebooks/08_xgboost.ipynb
```

Run notebook 04 first. Notebook 06 reads the selected network settings from `results/comparison_table.csv`, and notebook 08 reads notebook 06's SHAP shares.

You can also open each notebook in Jupyter or VS Code and choose "Run All", in the same order.

Notebook 04 took about ten minutes, notebook 06 under a minute and notebook 08 about twelve minutes on the Linux machine used for the saved results. Allow more time on a slower laptop. Cross-validation uses two parallel jobs by default. To use more, set `CS513_CV_JOBS` before running:

- Windows (PowerShell): `$env:CS513_CV_JOBS = "4"`
- macOS or Linux: `export CS513_CV_JOBS=4`

## Expected results

Holdout ROC AUC, as saved in `results/teammate4_results.csv`:

| Model | Filings only | + PLUTO | + Violations |
|---|---:|---:|---:|
| Neural network | 0.7563 | 0.7772 | 0.7792 |
| AdaBoost | 0.7073 | 0.7526 | 0.7641 |
| Perceptron | 0.5993 | 0.6197 | 0.6368 |

The first SHAP input in `results/teammate4_shap_importance.csv` is "Prior rating: Safe" at 0.0630. In `results/teammate4_shap_by_source.csv` the shares of impact are 57.5% for filings, 33.2% for PLUTO and 9.3% for violations.

These figures were produced on Linux with Python 3.12.3. The random seeds are fixed, but small floating-point differences between operating systems and processors are possible, so compare results to three decimals.

## If something goes wrong

| Message | Fix |
|---|---|
| `python` or `py` is not recognized | Install Python 3.12, then reopen the terminal. On macOS and Linux the command may be `python3`. |
| PowerShell will not run `Activate.ps1` | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then activate again. |
| `No module named 'src'` or `'config'` | Run the command from the repository root folder. |
| `Run 04_neural_network.ipynb first` | Notebook 06 was run before notebook 04. Run 04, then 06. |
| A file under `data/` is not found | Repeat step 3. |
| Results differ from the table above | The download is probably newer than November 29. See step 3. |

## Checks performed

- **Same data as the team.** The modeling table was rebuilt with the team's `src.build_table`. Its SHA-256 matches the `dataset_sha256` in `results/teammate3_verification.json`, and its building split and folds match the team's audit files.
- **No leakage across the split.** Notebook 04 asserts that no building is in both the training and holdout sets. Tuning and the three sweeps use the training buildings only.
- **Consistency between notebooks.** Notebook 06 refits the network and asserts that its holdout ROC AUC equals the value saved by notebook 04.
- **Clean runs.** Both notebooks run from a fresh kernel with no errors. A repeat run gave the same scores; only the fit-time columns in the `results/cv_*.csv` files changed.
- **Unit tests.** `tests.test_data_rules` passes.

These checks were run on Linux. The Windows and macOS steps use the same commands and package versions, but they were not run on those systems for this contribution.

## Not covered

- The Naive Bayes, logistic regression and kNN figures on the comparison slide come from notebooks 01 and 02, not from this contribution.
- The "repeat prior rating" baseline (0.574) is computed in `notebooks/07_baselines_and_forest_smote.ipynb`, not in notebooks 04 or 06.
- No test on a later inspection cycle, and no confidence intervals.

## AI disclosure

The code in `notebooks/04_neural_network.ipynb`, `notebooks/06_shap.ipynb`, `notebooks/08_xgboost.ipynb` and `src/teammate4.py`, the Teammate 4 slides and speaking notes, and these two documents were generated with Claude (Anthropic) at Edward Moon's request. Each code file states this in its header. The prompts and the context given are recorded in `docs/AI_PROMPT_LOG.md`, entries 4 and 5.
