# AI prompt log

CS 513 AI policy: use AI like any other outside help, clearly mark code that AI
generated, and supply the prompts and context used. This file is the team's
record. Add an entry every time AI writes or changes code in this repo.

> Entries 1 to 3 cover the starter code. Entry 4 covers the Teammate 4 files on `main`.
> Teammate 1's AI disclosure is in `docs/teammate1_reproduction.md`.

## Entry 1: starter repo

- **Date:** 2026-11-16
- **Tool:** Claude (Anthropic)
- **Who asked:** Edward Moon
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

**What we changed afterwards:** the fixes listed under "Shared fixes required for these experiments" in `README.md` (wall field names, the hazard filter, bounded parallel workers and saved fold scores).

## Entry 2: report notebook and the remaining syllabus methods

- **Date:** 2026-11-17
- **Tool:** Claude (Anthropic)
- **Who asked:** Edward Moon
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

**What we changed by hand afterwards:** no manual changes are recorded.

## Entry 3: deeper individual analysis and the GitHub data run

- **Date:** 2026-11-25
- **Tool:** Claude (Anthropic)
- **Who asked:** Edward Moon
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

**What we changed by hand afterwards:** no manual changes are recorded.

## Entry 4: Teammate 4 models, beyond-class notebook and slides

- **Date:** 2026-11-29 to 2026-12-01
- **Tool:** Claude (Anthropic), chat with a code workspace
- **Who asked:** Edward Moon (Teammate 4)
- **Files on `main`:** `notebooks/04_neural_network.ipynb` (replaces the unrun
  starter), `notebooks/06_shap.ipynb` (new), `src/teammate4.py`
  (new helpers for those two notebooks), `results/teammate4_*.csv`,
  `results/cv_neural_network_*.csv`, `results/cv_perceptron_*.csv`,
  `results/cv_boosting_adaboost_*.csv`, nine added rows in
  `results/comparison_table.csv`, slides 16 to 22 of
  `presentations/Team_Presentation.pptx`,
  `presentations/Teammate_4_Speaking_Notes.txt`, `requirements-teammate4-lock.txt`,
  `docs/teammate4_report.md`, `docs/teammate4_reproduction.md`, and the project
  overview and Teammate 4 section of `README.md`. The unrun Teammate 4 starter for the comparison notebook was removed; the
  baselines now live in `notebooks/07_baselines_and_forest_smote.ipynb`. No shared file in `src/` was changed.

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
14. "Is it needed to cover all 3 out-of-class methods?"
15. "Which method should I remove then? I feel like 2 methods is enough"
16. "Yes, update everything then send it here so I can check it one more time before pushing....when I mean everything, I also mean the code itself too and the report too."
17. "are there any unnecessary details there too?"
18. "Remove the unneccessary details"
19. "We use this project as our repo. Replace any files here with mine here" (with a zip of `main` attached)
20. "Remove older copies of the deck with my files here as Teammate 4....any old files corresponding to Teammate 4 in the original repo"
21. "Clean my part as teammate 4 again please so it's coherent for our presentation today...with exception of Teammate 2 yet....my part only please...."
22. "Make them official presentation-ready so remove any unncessary wordings that make it seem like a test...for the presentation notes, redo please"
23. "Give me the clean code too"
24. "push into github"
25. "remove the old presentation files"
26. "Give me both presentation notes and speaklng notes too"
27. "can you add speaker notes (bullet points) into the presentation itself?"
28. "what about reports and reproduction.,md?"
29. "Recheck: https://github.com/EMoon-03/CS513_Final_Project/tree/main"
30. (Pasted the TA's "Project Presentation Guidelines" post of November 24, 2026, with no other text.)
31. "Include your source code in the appendix of your presentation, not in the main body"
32. "give me the report and reproduction again for any general computer"
33. "for the beyond class, limit, and next steps....remove the next steps please"
34. "add my files to main and remove any old copies too....also recheck everything so that everything is coherent and clear and well-organized as one unit"
35. "Fix all of these please" (followed by the list of open items from the recheck of the merged `main`: Teammate 4 slide edits, speaker notes, class-technique wording, the AI line on slide 21, unrun notebooks, placeholders and stale references)
36. "Here you go" (with the deck `CS513_Team_Presentation_With_Photo.pptx`; its title slide, Teammate 1 slides 5 and 6, his notes and his code appendix were merged into the team deck)
37. "Check here" (with a second copy of the deck; the title-slide photo it added was merged into the team deck)
38. "Any graphs/models for teammate 4 for my slides"
39. "which model or graph for teammate 4 helps/benefits our project findings the most and the solution to our question? (We will use one in-class method and data graph and 1 outside-class method and graph too."
40. "Use Shap model and data instead of Smote model then....please with added data graph(s) for each…REDO REDO…..we don’t use Smote model!!" (SMOTE was removed from the Teammate 4 notebook, results, slides and documents; notebook 06 is now `06_shap.ipynb`)
41. "SHAP slide should be a seperate slide on itself and it should be right after neural network slides and before our findings and conclusion slides....please" (SHAP became slide 18 of the team deck; the comparison, key findings, limitations and references moved to slides 19 to 22)
42. "Add my code as appendix under Pedro;'s slides as Edward Moon.... Remove slides 23 to 36 please as they are redundant now...Condense my code please" (the 14 code-walkthrough slides were removed from the team deck; the condensed source of notebooks 04 and 06 and `src/teammate4.py` was added as four appendix slides, leaving out imports, charts, table formatting and file saving)
43. "Merge this into the Team Presentation too please" (with the deck `Fa_ade_Inspection_Safety_Program.pptx`; Pedro Correa's photo and student ID on the title slide and his five source-code appendix slides were merged into the team deck as slides 27 to 31; the Teammate 4 appendix is now slides 32 to 35)
44. "Does Neutral Network and Shaps use any references?"
45. "Yes, add these citations and this photo too" (the scikit-learn and SHAP papers were added to the References slide and to `docs/teammate4_report.md`; Edward Moon's photo was placed on the title slide)
46. "For my part 4, does the SHAP help with the findings?"
47. "what other model would help instead of shap or smote?"
48. "Sure run it then" (a trial run of gradient boosting on the three feature stages; test ROC AUC 0.757, 0.804 and 0.812; it was not added to the notebooks, results or slides)
49. "Why did you recommend shap instead of xgboost?"
50. "Recall the project guidelines and the outside class techniques too"
51. "Push my presentation into the project please, replace all old copies of our slides"

Questions asked on December 1 that changed no file are not listed.

**Context given to the AI:** the team repo, the team slide deck, and the
modeling table. The notebooks were first run on two earlier builds of the table
and then rerun on the table used on `main` (53,501 filings, downloads of
November 29, 2026), rebuilt with `src.build_table` and checked against
`results/data_audit.json`, `results/building_split.csv` and the table's SHA-256.

**What we changed by hand afterwards:** no manual changes are recorded.

## Team integration and presentation appendix

- **Date:** December 1, 2026
- **Tool:** OpenAI Codex
- **Prompt:** Check and supplement unfinished project work, complete Pedro
  Correa’s Teammate 2 materials, consolidate the PowerPoints and make the
  branch ready to merge with main.
- **Files or cells changed:** Final report, kNN notebook and speaking notes,
  data downloader and tests, shared comparison and diagnostics, and the team
  PowerPoint’s code walkthrough appendix.
- **Context given:** Team repository, verified November 29 snapshot, saved
  model statistics, and the shared presentation.

## Entry template

- **Date:**
- **Tool:**
- **Who asked:**
- **Files or cells changed:**
- **Prompt:**
- **Context given:**
- **What we changed by hand afterwards:**
