# AI prompt log

CS 513 AI policy: use AI like any other outside help, clearly mark code that AI
generated, and supply the prompts and context used. This file is the team's
record. Add an entry every time AI writes or changes code in this repo.

> Entries 1 to 4 cover the starter code and the `data-run` branch. Entry 5 covers the Teammate 4 files on `main`.

## Entry 1: starter repo

- **Date:** 2026-11-16
- **Tool:** Claude (Anthropic)
- **Who asked:** <fill in>
- **Files generated:** `config.py`, everything in `src/`, `tests/make_fake_data.py`,
  the starter cells in all five notebooks in `notebooks/`, `README.md`,
  `requirements.txt`, `.gitignore`.

**Prompts (in order):**

1. "Set plans for everything for my group of 4"
2. "We havent started it yet but we need to start asap...redo the plan again so
   it's teammate 1 to 4."
3. "let's start the project then"

**Context given to the AI:**

- The course syllabus and the Final Presentation Guidelines (project requirements
  and grading criteria).
- The project idea: predict whether a NYC facade inspection (FISP / Local Law 11)
  comes back Unsafe, from the DOB facade filings, PLUTO and DOB ECB violations.
- The team plan the AI had drafted earlier in the same conversation: four model
  families (Naive Bayes, kNN, decision trees, neural network), a split by
  building, leakage rules, three feature steps, shared metrics.

**What the AI could not do:** it could not download the real data, so the column
names marked GUESS in `config.py` are unverified and every script was tested only
on fake data from `tests/make_fake_data.py`.

**What we changed by hand afterwards:** <fill in as you go>

## Entry 2: report notebook and the remaining syllabus methods

- **Date:** 2026-11-17
- **Tool:** Claude (Anthropic)
- **Who asked:** <fill in>
- **Files or cells changed:** new `notebooks/00_final_report.ipynb`; logistic
  regression cells in `01`; C4.5-style tree in `03`; perceptron and AdaBoost
  cells in `04`; `rate_bars` in `src/plots.py`; a fallback in `src/evaluate.py`
  for models with no predicted probability.

**Prompts (in order):**

1. "how does this look in the preview then? (so that it follows the guidelines
   for my team)" / "the code itself"
2. "This is the previous group's code from 2023 btw" (their notebook was used
   as a format reference only; no code was copied from it)
3. "what methods can each 4 of us can use for our classification project?"
4. "Use our syallbus for the things we covered btw"
5. "we also use jupyiter notebooks too"

**Context given to the AI:** the syllabus schedule (weeks 5 to 12), the Final
Presentation Guidelines, and the layout of a 2023 group's submitted notebook.

**What we changed by hand afterwards:** <fill in as you go>

## Entry 3: deeper individual analysis and the GitHub data run

- **Date:** 2026-11-25
- **Tool:** Claude (Anthropic)
- **Who asked:** <fill in>
- **Files or cells changed:** a "Going deeper" section in notebooks `01` to `04`
  (smoothing sweep, conditional probability table and odds ratios; scaling,
  distance and nearest-neighbor checks; depth sweep, cost-complexity pruning,
  if-then rules and permutation importance; architecture, learning-rate and
  boosting-round sweeps; a confusion matrix and an inspection table in each);
  `test_scores`, `inspection_table` and `sweep` in `src/evaluate.py`;
  `confusion` and `sweep_chart` in `src/plots.py`;
  `.github/workflows/data-pipeline.yml`.

**Prompts (in order):**

1. "Continue with our final project please"
2. "We need to further deepen our individualk parts"

**Context given to the AI:** the team repo as it stood on 2026-11-21, the slide
deck, the project plan and the syllabus schedule.

**What we changed by hand afterwards:** <fill in as you go>

## Entry 4: real data run and the fixes it led to

- **Date:** 2026-11-29
- **Tool:** Claude (Anthropic)
- **Who asked:** <fill in>
- **Files or cells changed:** `config.py` (real wall column names, inspection
  and prior-filing date columns, `VIOLATION_BUFFER_DAYS`); `src/download_data.py`
  (retry on dropped connections); `src/build_table.py` (Class 1 match no longer
  catches "Non-Hazardous", "No Report Filed" kept as its own prior status,
  `v_local_law`, `f_years_since_prior_filing`, violation cut-off moved to 90
  days before the field inspection); `src/make_bundle.py` (new);
  `tests/make_fake_data.py` (real column layout); the data dictionary in
  `notebooks/00_final_report.ipynb`; `.github/workflows/data-pipeline.yml`.

**Prompts (in order):**

1. "add the data now please"
2. "Send me the data here so I can upload directly"

**Context given to the AI:** the team repo, and the output of the first GitHub
data run (`results/data_check_report.txt`, `results/build_table_log.txt` and
the 40-row samples of the three raw files).

**What we changed by hand afterwards:** <fill in as you go>

## Entry 5: Teammate 4 models, beyond-class notebook and slides

- **Date:** 2026-11-29 and 2026-11-30
- **Tool:** Claude (Anthropic), chat with a code workspace
- **Who asked:** Edward Moon (Teammate 4)
- **Files on `main`:** `notebooks/04_neural_network.ipynb` (replaces the unrun
  starter), `notebooks/06_threshold_smote_shap.ipynb` (new), `src/teammate4.py`
  (new helpers for those two notebooks), `results/teammate4_*.csv`,
  `results/cv_neural_network_*.csv`, `results/cv_perceptron_*.csv`,
  `results/cv_boosting_adaboost_*.csv`, nine added rows in
  `results/comparison_table.csv`, `presentations/Teammate_4_Presentation.pptx`,
  `presentations/Teammate_4_Speaking_Notes.txt`, `requirements-teammate4-lock.txt`
  and the Teammate 4 section of `README.md`. No shared file in `src/` and no
  other owner's notebook was changed.

**Prompts (in order):**

1. "Does this contain everything from here: [the list of methods for Teammates 1 to 4]"
2. "Well start on teammate 4 as I'm teammate 4 here...curious if my github has
   the missing parts too."
3. "Please clean it up more"
4. "rename to a different method for beyond class"
5. "Rename the notebook only with the added conclusions too"
6. "Do Question 4 again please...double-recheck so that I can push it into github"
7. "do not change the data yet as we are using the slides too" (with the team deck attached)
8. "we are using this as the official teammate 4 data and for the slides too"
9. "Ensure that they are presentation-ready please"
10. "I need to present these findings onto the slides... please help me add the findings and data onto them (use speaker notes). Add more actual bullet points of concise summaries/ ideas too based on our conclusion for our stuff"
11. "We are using this github repo: https://github.com/EMoon-03/CS513_Final_Project/tree/main/CS513_Final_Project"
12. "New update of https://github.com/EMoon-03/CS513_Final_Project (I need better speaker notes)"
13. "Make the formal similar to Presentation 1 too....retain speaker notes too tho"

**Context given to the AI:** the team repo, the team slide deck, and the
modeling table. The notebooks were first run on two earlier builds of the table
and then rerun on the table used on `main` (53,501 filings, downloads of
November 29, 2026), rebuilt with `src.build_table` and checked against
`results/data_audit.json`, `results/building_split.csv` and the table's SHA-256.

**What we changed by hand afterwards:** <fill in as you go>

## Entry template

- **Date:**
- **Tool:**
- **Who asked:**
- **Files or cells changed:**
- **Prompt:**
- **Context given:**
- **What we changed by hand afterwards:**
