# Teammate 1 — Reproduction and AI disclosure

The earlier team presentation reported the AUCs below. They are superseded by the November 29 reproduction described at the end of this file and in `teammate1_report.md`.

| Model | Filings | + PLUTO | + Violations |
|---|---:|---:|---:|
| Naive Bayes | .690 | .685 | .707 |
| Logistic Regression | .710 | .726 | .732 |

The repository contains the November 29 audit but excludes raw and processed data. Obtain the exact raw files from the team data owner and place them under `data/raw/`; compare hashes against `results/data_audit.json`. The November 27 export is different and must not be mixed with the current results. From the inner project directory, install the team lock file, run `python -m src.build_table`, and execute `notebooks/01_naive_bayes.ipynb` using the matching environment. Individual results and figures go to `results/teammate1/`. Review the scores, provenance and slides; only then set `CS513_MERGE_TEAMMATE1=1` and rerun the final cell to merge results (without deleting other models). The final cell additionally checks the raw hashes, cohort size and building split. The processed table must be rebuilt from those same raw exports. Do not use live downloads as proof of exact reproduction.

The notebook uses the shared evaluation helpers, Bernoulli NB smoothing grid and L2 logistic regression C grid, grouped CV and fixed test ranking budget. Odds ratios describe associations conditional on the encoded inputs, not causal effects. Current PLUTO creates historical availability concerns.

AI disclosure: ChatGPT assisted with code, methodology, documentation and speaker notes after the request to complete the Teammate 1 contribution, including Naive Bayes, Logistic Regression, model comparisons, conditional probabilities, odds ratios, fixed-budget ranking and diagnostics. The starter notebook was attributed to Claude. The presentation figures are from the team deck; do not represent them as new independently verified measurements. Review all generated code and interpretations before submission.

## Validation performed
The expanded model notebook was executed on the older supplied November 27 processed table (53,498 rows, 10,705 test rows, scikit-learn 1.8.0). The exploratory pivot additions were tested separately on the same table, and the repository's three existing unit tests passed. This is a smoke test only: the newer shared preprocessing and severity corrections are not recreated by using the older processed CSV. The shared snapshot guard returned false, as expected. No current shared comparison rows were written. The executed notebook and generated diagnostics are packaged separately for local inspection, not for merging into the current results.

The subsequent integration run used the matching November 29 raw files and a
fresh table rebuild with scikit-learn 1.6.1. The snapshot guard passed, and the
six verified model rows were merged into the shared comparison. See
`teammate1_report.md` for the reproduced values.

The checked-in outputs of `notebooks/01_naive_bayes.ipynb` and the files in
`results/teammate1/` come from a December 1 run on a rebuild of the November 29
table (53,501 rows, 10,706 test rows, scikit-learn 1.6.1). Its scores equal the
integration run's. The full raw downloads were not present in that environment,
so `snapshot_checks_pass` in `results/teammate1/provenance.json` reads false;
the table's row counts, building split and scores match the audited build.
