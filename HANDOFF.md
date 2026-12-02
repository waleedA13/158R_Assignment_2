# HANDOFF.md: 158R Assignment 2

> Single source of truth for every collaborator and every AI agent. Read this first; update it last (see §6).
> Issue details live in [`ISSUES.md`](ISSUES.md).

_Last updated: 2026-12-02 (gradient test added) · Repo state: `main` at `fc0f52e`; `workbook.html` committed._

---

## 0. Assumptions (verify, then edit this list when confirmed)

| # | Assumption | Why it matters | Confirm with |
|---|---|---|---|
| A1 | **Submission due Tue 2026-12-01** (Tuesday of week 10: UCSD Fall '26 instruction began Thu Sep 24). Exact time not yet checked. Peer grading due in week 11. | Drives every deadline below | Gradescope (time of day) |
| A9 | **Thanksgiving Thu to Fri, Nov 26 to 27.** Planned as buffer days, not work days | Schedule in ISSUES.md "Day-by-day plan" | Team |
| A2 | **Late submissions not accepted** (OSD-only late window) | No slack, so the internal freeze is 2 days early | Spec |
| A3 | **Team of 2:** Waleed (`waleedA13`) and Aditya (`AdityaJadhav17`, not yet a collaborator) | Aditya's issues are assigned once he accepts the invite (`scripts/assign_aditya.py`) | Team |
| A4 | **Confirmed 2026-11-24:** Rent the Runway, predict fit (small / fit / large); average AUC + macro-F1; random 80/10/10 split. Full record: `docs/decision.md` | Every issue follows it | Waleed + Aditya on #25 |
| A5 | **Python 3.12** (3.10 is end of life and blocks security fixes). Jupyter, pandas 3, numpy 2, scikit-learn, matplotlib; versions pinned in `requirements.txt`, tools in `requirements-dev.txt` | Everyone uses a 3.12 venv | Confirmed by Waleed |
| A6 | Spec is in the repo: `docs/spec.pdf`, summarized in `docs/requirements.md` (the PDF wins on conflicts) | Agents read requirements.md | Done (I-02) |
| A7 | GitHub issues are the live tracker, titled `[I-NN] ...`. `docs/github_issue_map.md` maps IDs to issue numbers. Issues are #23 to #44. After editing ISSUES.md, run `scripts/sync_issues.py` (updates in place); `create_github_issues.py` is only for a full rebuild. Run both on your own machine only | Find work by I-NN | Repo owner |
| A8 | Work split Waleed/Aditya (see ISSUES.md "Parts and roles"), tracked by `Waleed` / `Aditya` labels | Filter by label to see your queue | Team |

**Internal milestones:** Sun 11-22 decision locked · Wed 11-25 models + eval done, slides started · Fri 11-27 notebook frozen · Sat 11-28 slides done + 2 rehearsals · Sun 11-29 video recorded · **Mon 11-30 submitted** (Tue 12-01 spare). Full day-by-day plan and talk time budget: ISSUES.md "Parts and roles".

---

## 1. Project Snapshot

- **What we're building:** a peer-graded ML project for CSE 158R: one predictive task on a dataset of our choice, delivered as
  1. `workbook.html`: Jupyter notebook exported to HTML (graders read it, don't run it)
  2. `video_url.txt`: one line: Google Drive ("anyone with link") or YouTube link to a **~20 min MP4** (≤ ~22 min)
  3. Peer grading `responses.txt` (each student, ~1 week later)
- **Grading:** 29 marks = 5 sections × 5 + 4 for peer grading. Video and notebook are graded **together**, so what's said must match the code.
- **The 5 graded sections:** (1) Predictive task · (2) EDA / data / preprocessing · (3) Modeling · (4) Evaluation · (5) Related work.
- **Hard rule from the rubric:** a presentation that "seems to be automatically generated" scores **1/5**. Agents may draft code and analysis; **slides wording and narration are written and spoken by humans.**
- **Current state:** planning is done, project work not started. In the repo: `AGENTS.md`, `HANDOFF.md`, `ISSUES.md`, `scripts/` (GitHub issue tools), `docs/github_issue_map.md`, a minimal `.gitignore`. `docs/spec.pdf` is on disk but uncommitted (it goes in with I-02). No code, data, dependencies or feature branches yet.
- **Key entry points (once built):** `workbook.ipynb` (final deliverable source) · `src/data.py` (shared loader + split) · `scripts/check_submission.py` (local autograder).

## 2. Architecture & Key Paths (proposed, created by I-01)

```
158R_Assignment_2/
├── HANDOFF.md              # this file
├── ISSUES.md               # issue backlog + label system
├── AGENTS.md              # shared agent instructions; both maintain it. Every issue prompt says to read it
├── README.md
├── requirements.txt        # pinned deps
├── .gitignore              # ignores data/, *.mp4, .ipynb_checkpoints, __pycache__
├── docs/
│   ├── spec.pdf            # copy of assignment spec (I-02)
│   ├── decision.md         # dataset + task + metric decision record (I-03)
│   └── related_work.md     # notes + citations (I-14)
├── data/                   # NOT committed. raw/ and processed/ ; download script documents source
├── src/
│   ├── data.py             # load(), split(seed=158) -> train/valid/test  ← the ONE split everyone uses
│   ├── metrics.py          # every metric used in the report
│   └── models.py           # baselines + models with a common fit/predict interface
├── notebooks/              # per-section DRAFT notebooks, one owner each
│   ├── 01_task.ipynb  02_eda.ipynb  03_models.ipynb  04_eval.ipynb
├── workbook.ipynb          # FINAL assembled notebook (I-16). Sections 1 to 5 as top-level headings
├── workbook.html           # export of the above (submitted)
├── video_url.txt           # submitted
├── slides/                 # deck source/export (I-19)
└── scripts/
    ├── check_submission.py # replicates the autograder from the spec (I-18)
    └── export.sh           # execute + export workbook (I-17)
```

- **Core logic:** `src/` (shared). **Schemas/config:** split seed + paths as constants at top of `src/data.py`. **Tests:** `scripts/check_submission.py` + "notebook runs top-to-bottom" (§3).
- **Why `src/` + inlining:** graders only see `workbook.html`, so code in `src/` must be **inlined or `%load`-ed into `workbook.ipynb`** during assembly. `src/` exists so drafts share one split and one metric implementation.

## 3. Agent & Collaborator Protocol

**Claiming work**
0. Your queue is the label with your name (`Waleed` or `Aditya`) on GitHub. Work it in milestone order; help the other person only within the same Part.
1. Pick an issue labelled `status:ready` with no open dependencies.
2. Put your name/agent tag in its **Owner** field in `ISSUES.md` *and* set `status:in-progress`. Commit that change alone, push it **before** starting. First push wins.
3. One owner per issue. One owner per notebook file. Never edit a notebook you don't own. Leave a note in `HANDOFF.md §5` instead.

**Branches & commits**
- Branch: `i<NN>-<short-slug>` → e.g. `i09-latent-factor`. Branch from up-to-date `main`.
- Commit: `[I-09] add latent factor model with bias terms` (imperative, issue ID first).
- Small PRs into `main`; another person (or the issue owner's partner) skims before merge. Squash-merge.
- **Notebooks:** clear outputs before committing drafts (`jupyter nbconvert --clear-output --inplace notebooks/*.ipynb`) to keep diffs mergeable. Exception: `workbook.ipynb` is committed **with outputs** once frozen.
- Never commit `data/`, videos, credentials, or the Drive link's private sharing settings.

**Shared invariants (don't break)**
- Everyone uses `src/data.split()` with the fixed seed. No private splits. Test set touched only in I-12/I-13.
- All metrics come from `src/metrics.py`. Report numbers only from code that's in the repo.
- Every number shown in slides must appear in `workbook.html`.

**Commands**
```bash
pip install -r requirements-dev.txt     # inside a Python 3.12 venv
bash scripts/check.sh                   # same 6 stages as CI; must pass before every push
bash scripts/export.sh                  # -> workbook.html (after I-17)
python scripts/check_submission.py      # local autograder (after I-18)
```
**CI** (`.github/workflows/ci.yml`, I-23): 1 format, 2 lint, 3 dependency audit, 4 unit, 5 integration + notebooks, 6 e2e workbook HTML. Each stage runs only if the previous passed. Code issues are test-first.

**Agent-specific rules** (full list in `AGENTS.md`)
- Each issue ends with an **Agent prompt**: paste it into your coding agent. Prompts start with "Read AGENTS.md and HANDOFF.md first".
- Never write to GitHub from a remote or hosted agent session that adds attribution footers; run GitHub scripts locally with your own `gh` login.
- Ground claims in repo files; don't invent results, citations, or dataset facts. Cite related work with real links in `docs/related_work.md`.
- Issues labelled `owner:human` (video, slides wording, peer grading, Gradescope upload, Drive sharing) are **off-limits to agents** except for checklists or tooling.
- If blocked, set `status:blocked`, write why in §5, and stop. Don't work around a team decision.

## 4. Current Priorities & Active Work

| State | Issues |
|---|---|
| ✅ Done | I-01 to I-18, I-23 |
| 🟢 Ready now | **I-19** slides (#41, Aditya and Waleed) |
| ⏳ Blocked | I-20 video (on I-19) · I-21 upload and submit (on I-20) · I-22 peer grading (on I-21) |
| 🧱 Critical path | I-19 → I-20 → I-21 |

## 5. Session Log & Open Notes (append newest on top)

- **2026-12-02 · agent (gradient test):** Checking the speaker notes against the repo found that workbook Section 3.3 and slide 8 say the `LatentFactorFit` gradient is "checked against finite differences in the unit tests", but no such test existed (I-10 only ran the check once, error 2e-5). Added `test_latent_gradient_matches_finite_differences` to `tests/unit/test_models.py` for K=0 and K=2: it captures the objective `fit()` passes to `scipy.optimize.minimize` and compares its exact gradient with central differences (eps 1e-6, rtol 1e-4) at a random point. No change to `src/` or the workbook, so the claim is now true as written. Verified it can fail: dropping the user-bias penalty from the gradient fails both cases, and scaling the interaction gradient by 0.9 fails K=2 (K=0 has no interaction term and still passes). `bash scripts/check.sh` passes.

- **2026-11-30 · agent (I-17 merged, I-18 closed):** #67 squash-merged as `673da2e`; I-17 closed. I-18's checker was already on `main` from #58. Rerun on `673da2e`: the real `workbook.html` with a YouTube link passes (exit 0); a renamed `workbook.ipynb` fails with "is not a html file"; a Drive link without an ID fails with "Couldn't determine the Google Drive file ID"; its 19 unit tests pass. I-18 is closed; its last criterion (pass on a real MP4 Drive link) moves to I-21's first box, which runs the same script on the uploaded video. Next: I-19 slides, then I-20 video, then I-21.

- **2026-11-30 · agent (I-17):** On `i17-export`, test-first (failing tests committed alone as `3667aaa`). New `scripts/export.sh`: executes a notebook in place on a fresh kernel (default `workbook.ipynb`, `DATA_DIR=data/raw`), then `jupyter nbconvert --to html` next to it; it stops at the first error, so a failing cell leaves no HTML. `workbook.html` (1.0 MB, starts with `<!DOCTYPE html>`, 8 plots) is committed from one full-data run (2654 s). Opened in a browser: all 8 images load and the five section headings show. **Aditya's four review notes on #66 are fixed here:** (1) 1.4 now says the course model lands next to the published 0.61 and the main model above 0.719. (2) 3.5 no longer prints `matches models.BEST_PARAMS: False`; it prints `LatentFactorFit grid best matches models.BEST_PARAMS: True` and a second line with the logistic regression grid best (C=10, balanced, 0.6189), the stored setting (C=0.01, balanced, 0.6188) and the gap (0.0001). (3) 3.6 cites our own cross-machine evidence from I-09 (0.2880 against 0.2874, same pinned versions) instead of a general claim. (4) The 2.3 table counts the dropped fields with `len(data.POST_RENTAL)`. All validation and test numbers match the I-16 run; only training seconds changed, so the 3.4 text now says K=4 takes about five times as long as K=0 (305.8 s against 57.0 s in this run). After the run, that one markdown fix was made and the HTML regenerated from the executed notebook with `jupyter nbconvert --to html workbook.ipynb` (no re-execution). New tests: `export.sh` on a two-cell notebook (writes HTML; fails and writes none on a cell error), the committed HTML contains every printed line of the committed notebook, and one check per review note. `bash scripts/check.sh` passes; the committed-HTML e2e test now runs instead of skipping. Not met: "committed to `main`" waits for the merge. Next: Aditya reviews the PR; after merge, I-19 takes final numbers from `workbook.html`.

- **2026-11-29 · agent (Piazza check):** Read every post in the Piazza `assignment2` folder and the announcements. Staff answers: one video for the whole group (@260); speaking can be delegated (@261); the Gradescope submission is the only and final one, and peer grading is a separate Gradescope assignment afterwards (@252); 25 marks are the median of the peer graders, 4 marks for submitting our own peer reports (@250); each of us will probably review 4 submissions (@242), due around early exam week (@236); AI voiceover is allowed but discouraged because peers score it lower (@248); camera is optional, notebook walkthroughs are fine but most groups use slides, and heavy AI use is unlikely to get top marks (@245); presentations are pre-recorded (@131); user-data classification and non-course main models are allowed (@235, @266). None of this changes the plan. **Still open:** how a team submits on Gradescope (@265, no staff answer; check the Assignment 2 page and add the teammate as a group member) and the exact due time (assumption A1). Two unanswered questions match choices we already made: how much code to walk through in the video (@270) and whether related work needs notebook markdown (@269; our Section 5 has it). Example projects from last year: https://cseweb.ucsd.edu/classes/fa25/cse258-a/a2/ (@263, student answer).

- **2026-11-29 · agent (I-16):** On `i16-assemble`, test-first (7 structure tests in `tests/unit/test_workbook.py`, failing before the workbook existed). `workbook.ipynb` assembles `notebooks/01` to `04` and `docs/related_work.md` under the five headings `1 Predictive Task`, `2 Exploratory Analysis and Preprocessing`, `3 Modeling`, `4 Evaluation`, `5 Related Work`, with an intro cell (task, data, headline result) and markdown before and after every code cell. One setup cell replaces the per-notebook imports and data loading. `show()` prints the source of the `src/` functions where they are first used (`load`, `split`, `parse`, `preprocess`, the three models, `average_auc`, `macro_f1`, `bootstrap_ci`), so the HTML shows the real implementation. I-15's comparison is now Section 5.4. Committed **with outputs** from one fresh-kernel run on the full data (`DATA_DIR=data/raw`, 1869 s). **Changes from the drafts:** (1) `fit()` wraps every fit and silences only the "LatentFactorFit did not converge" warning; each table reports `iterations` and `converged` for those fits instead. (2) The Section 3.4 comparison and the ablation now run at `MAX_ITER = 2000` instead of the 200 default, so their numbers differ from `03_models.ipynb`: K=0 balanced 0.7564 / 0.5089 (687 iterations, converged), K=4 balanced 0.7359 / 0.5278 (not converged), item biases only 0.7505 / 0.4752, user biases only 0.6308 / 0.4000. **Take Section 3 numbers for the slides from the workbook, not from `03_models.ipynb`.** (3) On this machine the logistic regression grid picks `C=10` balanced (0.6189) over the stored `C=0.01` balanced (0.6188), so Section 3.5 prints `matches models.BEST_PARAMS: False`; the main model matches (lam=2, 799 iterations, 0.7576). We kept the stored value and Section 3.6 explains why. Test numbers are unchanged: the workbook scores the test split once with the stored `BEST_PARAMS`, reproducing I-12 (0.7585 / 0.5294 for the main model). Every number typed in the markdown was checked against the outputs, including the values drawn in plots. `bash scripts/check.sh` passes, and the e2e test now executes and exports the workbook. Not met: the 11-27 freeze date; "every slide number appears" waits for I-19. Next: Aditya reviews the PR; after merge, I-17 exports `workbook.html`.

- **2026-11-27 · agent (I-15):** On `i15-compare` (stacked on `i13-analysis`). `workbook.ipynb` does not exist yet, so the "Comparison with reported results" section sits at the end of `notebooks/04_eval.ipynb` and **I-16 moves it into Section 5**. It reads the saved `test_proba`: a code cell builds the table from constants copied out of `docs/related_work.md` plus our test scores, and a markdown cell gives the paragraph and caveats. The same table, shorter, is at the end of `docs/related_work.md`. **Real data, ours vs reported (converged I-12 predictions, read from the saved pickle):** LogisticRegression average AUC 0.620 vs 0.61 (Misra 1-LV-LR); LatentFactorFit 0.758 vs 0.719 (Misra K-LF-ML). **Changed after review:** the two Sheikh et al. micro-AUC rows are gone. The comparison cell prints our micro AUC for every model on test: MajorityClass 0.804, LogisticRegression 0.601, LatentFactorFit 0.801. The majority baseline's 0.804 is above SFnet's 0.749 and the MLP baseline's 0.692, because micro averaging pools the one-vs-rest problems and constant class-frequency scores already rank "fit" rows high, so Sheikh et al. appear as text only, with that reason, in both places. The split caveat now names who shares the random 80/10/10 split (ours, Misra et al., Sheikh et al.; Sembium et al. use a time-based split). Other caveats: different averaging, our loader drops 189 duplicates, different models. The ISSUES.md criterion "Added to workbook.ipynb Section 5" stays unticked with a note. Micro AUC is computed in the notebook only, not in `src/metrics.py`, because it is used once and only as evidence for leaving it out. `bash scripts/check.sh` passes. PR #65 after #64; I-16 moves the section.

- **2026-11-27 · agent (I-13):** On `i13-analysis` (stacked on `i12-eval`). No new code: `notebooks/04_eval.ipynb` gets a section after the I-12 results that reads the same `test_proba` (no refit, no second scoring). It has a metric paragraph (accuracy against average AUC and macro-F1) with an accuracy column, three plots each with a takeaway, and a negative-results list. **Real data numbers:** always answering "fit" has test accuracy 0.7377, above the main model (0.6169) and logistic regression (0.3521), which is why accuracy is not the metric. Plot 1, ROC per class for LatentFactorFit: small 0.789, fit 0.686, large 0.800. Plot 2, average AUC by training rows of the item (0: 0.62, 1 to 4: 0.71, 5 to 19: 0.76, 20 to 99: 0.77, 100+: 0.74) and of the user (0: 0.75, 1: 0.74, 2+: 0.77); the course model stays at 0.56 to 0.63. Plot 3, confusion matrix: about 60% of each class recovered, small and large swapped only 5% to 6%, errors run through "fit". Negative results explained: K>0 did not help (70.8% of training users appear once; 58.5% of test rows have a user seen in train), user terms add about 0.018 AUC, logistic regression is flat under tuning. **Refreshed after review:** every number above comes from the converged I-12 test probabilities, read from a pickle outside the repo (the notebook cells were run with the fit cell replaced by a load, so test was not scored again). Two readings are labelled untested: why item vectors overfit, and why the most rented items dip to 0.74. For the slides: Waleed or Aditya rewrite the takeaways in their own words. `bash scripts/check.sh` passes. PR #64 after #63.

- **2026-11-27 · agent (I-12):** On `i12-eval` (stacked on `i11-tuning`), test-first (6 failing tests committed first, then implemented). `src/metrics.py` gains `bootstrap_ci(y_true, proba, n_boot=1000, seed=0, level=0.95)`: percentile interval for average AUC and macro-F1 from one set of test predictions, skipping resamples that miss a class. `notebooks/04_eval.ipynb` (new, outputs cleared, runs on the fixture in CI) builds each model from `models.BEST_PARAMS`, fits on train only (valid not added back, so the tuned settings match their data size), predicts test once into `test_proba`, and prints one table with 1000-resample bootstrap intervals (seed 0). **Real data, test split (19,235 rows), average AUC [95% interval] / macro-F1 [95% interval]:** MajorityClass 0.5000 [0.5000, 0.5000] / 0.2830 [0.2817, 0.2843]; LogisticRegression 0.6203 [0.6129, 0.6272] / 0.3316 [0.3247, 0.3380]; LatentFactorFit (K=0, lam=2, balanced, max_iter=2000) 0.7585 [0.7510, 0.7651] / 0.5295 [0.5209, 0.5373]. The main model beats both baselines by about ten interval widths, and test scores sit close to validation (0.7576 / 0.5231 for the main model, 0.6188 / 0.3341 for logistic regression). **The test split was scored a second time, after the convergence fix requested in review. The first scoring used `max_iter=200` for the main model and gave 0.7578 / 0.5237; the hyperparameters for the second were fixed on validation beforehand (see the I-11 entry), nothing was tuned or chosen from test, and I-12 still reports one set of test numbers, the converged ones.** The interval covers test-row sampling only, not refitting. Reproducibility: two fresh-kernel runs on the fixture gave identical output. On the real data I refitted both models in a fresh process and compared the test probabilities with the saved ones, without computing any metric: LogisticRegression and LatentFactorFit probabilities are bit-for-bit identical (max absolute difference 0.0; the refit of the main model converged in 759 iterations), so the main-model numbers are reproducible on this machine. The reviewer's 0.2874 for logistic regression (validation) did not reproduce here, so I cannot say whether another machine gives the same third decimal. The new test probabilities were pickled outside the repo so I-13 and I-15 reuse them without scoring test again. `bash scripts/check.sh` passes. PR #63 after #62.

- **2026-11-27 · agent (I-11):** On `i11-tuning` (stacked on `i10-main-model`), test-first (2 failing tests committed first). `src/models.py` now has **`BEST_PARAMS`, keyed by class name, which I-12 imports**: `getattr(models, name)(**params)`. Values: `LogisticRegression` `C=0.01, class_weight="balanced"`; `LatentFactorFit` `K=0, lam=2.0, class_weight="balanced", max_iter=2000`. Chosen by the highest validation average AUC in `notebooks/03_models.ipynb` (new section with grid tables and a 2x3 plot of AUC and macro-F1 against each setting). Grids: LogisticRegression C in {0.01, 0.1, 1, 10} x class_weight {none, balanced} (8 fits); LatentFactorFit lam in {1, 2, 5, 10, 20} x class_weight at K=0 (10 fits), then K in {2, 4, 8} at the winner (3 fits), then K in {0, 4} at 200 iterations (2 fits). **Changed after review:** the first version ran every LatentFactorFit fit at 200 L-BFGS iterations and none converged. `max_iter` is now part of the chosen setting (`MAX_ITER = 2000`) and the tables record iterations and `converged` for every fit. Real-data runtime: the printed train seconds sum to about 1,320 s (22 minutes). Cut: no full lam x K x class_weight product (30 fits), so a larger lam with K>0 was not tried; no feature subsets. **Real data, validation (19,235 rows):** LogisticRegression best 0.6188 AUC / 0.3341 macro-F1 (C=0.01, balanced); all 8 settings fall in AUC 0.6171 to 0.6188, so tuning barely matters there. LatentFactorFit best 0.7576 / 0.5231 (K=0, lam=2, balanced, 759 iterations, converged; the same fit stopped at 200 iterations scored 0.7570 / 0.5181). All 10 K=0 fits converged (542 to 1012 iterations), so the lam grid is now a grid of converged fits; lam=20 drops to 0.7406; balanced beats none at every lam. K>0 at the 2000 cap does not converge and scores worse: K=2, 4, 8 give AUC 0.7074, 0.7165, 0.7161 (macro-F1 0.5133, 0.5101, 0.5084) at 187, 248, 372 s. For K>0 the cap acts as early stopping: K=4 scores 0.7439 at 200 iterations and 0.7165 at 2000. The main model for I-12 is therefore the bias-only model, not the factor model. The ISSUES.md criterion "used in I-12" stays unticked until I-12. `bash scripts/check.sh` passes on the fixture. Test split untouched. PR #62. Next: I-12 uses `models.BEST_PARAMS`.

- **2026-11-27 · agent (I-10):** On `i10-main-model` (stacked on `i09-logreg`, PR #60), test-first (7 failing tests committed first, then implemented; squash-merged as `643afc1`). `src/models.py`: `LatentFactorFit(Model)` with logit `w_k.x + b_k + bu[user,k] + bi[item,k] + gamma[user].delta[item,k]`, where `x` is the same feature matrix as `LogisticRegression` (both now call `_feature_columns()`, so there is one preprocessing path). Constructor args: `K`, `lam`, `class_weight`, `max_iter`. Fitted with L-BFGS on exact gradients (checked against finite differences, error 2e-5), full batch, because the loss is smooth and there is no learning rate to tune. Unseen users or items get zero bias and zero factors. `K=0` is features plus user and item biases. `notebooks/03_models.ipynb` has the equations, a 3-approach comparison on complexity, efficiency and difficulty, training times from `time.perf_counter`, and an ablation. **Real data, validation split (19,235 rows), AUC / macro-F1 / train seconds:** MajorityClass 0.5000 / 0.2828 / 0.03; LogisticRegression 0.6171 / 0.2880 / 2.1; LogisticRegression balanced 0.6186 / 0.3347 / 2.6; LatentFactorFit K=0 balanced 0.7566 / 0.5080 / 13.0; LatentFactorFit K=4 balanced 0.7502 / 0.5107 / 24.7 (`lam=5`, `max_iter=200`, untuned). **Convergence (added after review):** `LatentFactorFit.fit` now sets `converged_` and warns when it stops early. Both K=0 and K=4 stopped at the 200 iteration cap without converging, so these two rows are partly trained models; I-11 sets the cap. Ablation (K=0, balanced): item biases only 0.7498 / 0.4764, user biases only 0.6314 / 0.3946. Findings: the item identity carries the gain (99.7% of valid items appear in train; median 11 train rows per item), users add little (58.6% of valid rows have a train user, median 1 row per user), and the K=4 vectors did not beat K=0. Not forced: the simplest model with biases is the best so far. `bash scripts/check.sh` passes on the fixture. Test split untouched. PR #61. Next: I-11 tunes `K`, `lam`, `class_weight`.

- **2026-11-27 · agent (I-09):** On `i09-logreg`, test-first (6 failing tests committed first, then implemented; squash-merged as `63ec2e8`). `src/models.py`: `LogisticRegression(Model)`, a scikit-learn pipeline (standardised `size` and NUMERIC columns, one-hot CATEGORICAL, `_missing` flags passed through, multinomial logistic regression). It takes the output of `data.preprocess()`, so there is no second preprocessing path, and it never reads `fit` at predict time. `C` and `class_weight` are constructor args for I-11 and are untuned. `predict_proba` names columns from `classes_` and reorders to `CLASSES`. `notebooks/03_models.ipynb` now has the objective written out and a two-row results table. **Real data, validation split (19,235 rows):** MajorityClass AUC 0.5000, macro-F1 0.2828; LogisticRegression AUC 0.6171, macro-F1 0.2880 (the reviewer got 0.2874 with the same pinned scikit-learn 1.9.1 and pandas 3.1.1; I reran on the real data in a fresh venv from `requirements.txt` and again get 0.2880, so I did not find the cause of the difference). The model beats the baseline on AUC, but macro-F1 barely moves: with 74% "fit" the argmax is almost always "fit". Likely lever for I-10 and I-11: `class_weight="balanced"` and user/item factors. `bash scripts/check.sh` passes on the fixture. Test split untouched. Merged as PR #60. Next: I-10.

- **2026-11-25 · agent (roles):** Slides (I-19, #41) and video (I-20, #42) reassigned to **Aditya** as owner: he builds the deck and records and edits the video. Each of us still presents our own sections (Waleed: intro, S1, S2, writing that slide text himself; Aditya: S3 to S5). Updated on GitHub (assignees, labels, label descriptions, both issue descriptions) and here in ISSUES.md so a sync keeps them.

- **2026-11-25 · agent (I-06, I-07 notebook):** On `i06-eda` (stacked on `i07-preprocess`): `notebooks/02_eda.ipynb`, graded Section 2. Context (Misra, Wan, McAuley 2018; 105,571 users in the file vs 105,508 on the page), summary and missing-value tables, 4 plots on train only, each with a takeaway ending in a modeling choice: label imbalance 73.8/13.4/12.8; 70.8% of users rent once (41.6% of rows), items median 11 rentals; small/large share moves with catalog size, size~weight correlation 0.85; "everyday" rentals 21.2% large vs weddings 10.7%; weight missing barely changes labels. Preprocessing table (7 steps, rows before/after) with asserts. Ran on real data (4 plots, no errors) and on the fixture (nbmake). **Waleed presents Section 2: rewrite the takeaways in your own words for the slides.**

- **2026-11-25 · agent (I-07 code):** On `i07-preprocess`, test-first (20 tests failing in `ed7f051`, then implemented). `src/data.py`: `parse()` (row by row: weight_lbs, height_in, bust_band + ordered cup, age outside 15 to 90 to NaN, drops POST_RENTAL fields `rating`/`review_*` because they are written after the fit is known) and `preprocess(train, valid, test)` (train medians + `<col>_missing` flags for NUMERIC, "unknown" for missing CATEGORICAL). Real data: no numeric NaN left; train medians weight 135, height 65, band 34, cup 3 (c), age 32. **For I-09: use `preprocess(*split(load()))`; never use rating or the review as features.** The notebook part of I-07 (preprocessing table) comes with I-06.

- **2026-11-25 · agent (I-08):** On `i08-baselines`, test-first (13 tests committed failing, then implemented). **`src/metrics.py` and the `src/models.py` interface are new shared interfaces that I-09, I-10 and I-12 build on.** `src/metrics.py`: `CLASSES = ("small", "fit", "large")`, `average_auc(y_true, proba)` (sklearn one-vs-rest AUC, equal-weight mean over the 3 classes; `proba` is an (n, 3) array or DataFrame with columns in `CLASSES` order, rows summing to 1) and `macro_f1(y_true, y_pred)` on hard labels; `python -m src.metrics` runs a hand-computed self-check. `src/models.py`: base class `Model` with `fit(train) -> self`, `predict_proba(df) -> DataFrame` (columns `CLASSES`, index aligned with `df`) and `predict(df)` (argmax of `predict_proba`); the module docstring documents it. `MajorityClass` returns the train class frequencies for every row, so AUC is 0.5 by construction and it always predicts "fit". `notebooks/03_models.ipynb` fits it on train and scores valid, outputs cleared. Numbers: real data is not on this machine, so the only run was the 200-row fixture (`DATA_DIR=tests/fixtures`, valid 20 rows): AUC 0.5, macro-F1 0.2626. That is a plumbing check, not a result; rerun the notebook on the real data before quoting any number. `bash scripts/check.sh` passes (Python 3.12). Not pushed, no PR. Next: push, open PR "[I-08] Implement trivial baselines", then I-09 subclasses `Model`.

- **2026-11-24 · agent (I-04):** On `i04-split`, test-first (13 tests committed failing in `242b3d0`, then implemented). `src/data.py`: `load()` reads `$DATA_DIR` (default `data/raw`, relative paths from the repo root), adds `txn_id` = raw line number, keeps raw values, and **drops 189 exact duplicate lines** (could otherwise leak a transaction into train and test). `split()`: random 80/10/10, seed 158, order-independent. **Real data: 192,355 transactions; train 153,885 / valid 19,235 / test 19,235**, each about 73.8% fit, 13.4% small, 12.8% large; fingerprints `b4ab00b3355f` / `405c410be45b` / `3c40a84ea105`, identical on Python 3.10 and 3.12. `tests/fixtures/` holds a synthetic 200-row sample (`scripts/make_fixture.py`). For I-07: weight missing 15.6%, bust size 9.6%, body type 7.6%, age 0.5% (with outliers like 116), height 0.4%; some ratings empty; 105,571 distinct users (dataset page says 105,508). Next: I-06/I-07 (Waleed), I-08 (Aditya).

- **2026-11-24 · agent (I-03):** Aditya agreed on #25: option A with defaults. Wrote `docs/decision.md`, ticked I-03 criteria, A4 confirmed. Schedule is 2 days behind: Thanksgiving is now a work day and I-11 (tuning) is cut (see the catch-up plan given on 11-24). Next: merge the I-03 PR, then I-04 (Waleed, needs the data file in `data/raw/`), I-05 and I-14 (Aditya).

- **2026-11-24 · agent (I-14):** On `i14-related` (from `main`): `docs/related_work.md` with 3 sources (Misra et al. 2018, Sheikh et al. 2019, Sembium et al. 2017), each with citation, opened link, summary, method, metric, split and numbers read from the paper tables. Notes the AUC averaging differs between papers and that Sembium reports only percentage gains on proprietary data. Not pushed, no PR yet. Next: push, open PR "[I-14] Related-work research notes with citations", then I-15 once I-12 is done.

- **2026-11-24 · agent (I-05):** On `i05-task`: `notebooks/01_task.ipynb`, four markdown cells (task, evaluation, baselines, validity), about 370 words, no outputs. Written from option A in `docs/options.md` and the agreement in issue #25, because `docs/decision.md` does not exist yet. `bash scripts/check.sh` passes (Python 3.12). Left: re-check the wording against `docs/decision.md` once it lands, and replace the planned leakage guard text with the real `src/data.py` details after I-04. Pushed as PR #52.

- **2026-11-22 · agent (I-18):** `scripts/check_submission.py` on `i18-checker`, test-first (17 unit tests committed failing, then implemented). Mirrors the spec's autograder code exactly, including the Drive virus-scan page. Network faked in tests. Open: the first criterion (pass on a real MP4 Drive link) can only be ticked once the video exists (I-21).

- **2026-11-22 · agent (I-03 prep):** `docs/options.md` on `i03-options`: 3 candidates (A Rent the Runway fit prediction, B BeerAdvocate rating prediction, C Steam next-game recommendation) with sizes, fields, metrics, baselines and paper numbers read from the linked PDFs. Not a decision. Next: Waleed + Aditya pick one, write `docs/decision.md`, close I-03.

- **2026-11-22 · agent (I-02):** On `i02-spec` (stacked on `i23-ci`): `docs/spec.pdf` (identical to the original) and `docs/requirements.md` (72-line paraphrase: deadlines, deliverables, 5 sections, rubric, 7 autograder checks, peer grading). Verified 30/30 spec items present. Next: I-03 decision with Aditya, I-18 checker.

- **2026-11-22 · agent (I-23):** CI on `i23-ci` (stacked on `i01-scaffold`): `ci.yml` with 6 chained stages, `scripts/check.sh`, Dependabot, unit tests for the issue scripts, integration smoke test, e2e workbook HTML test (skips until I-16; verified it passes on a good export and fails on an error cell). All stages pass on Python 3.12. Added I-23 to ISSUES.md and a tests-first step to the prompts of I-04, I-07 to I-10, I-12, I-18; I-04 now defines `DATA_DIR` + `tests/fixtures/`. `sync_issues.py` can now create new issues. Next: Waleed pushes, opens PRs, runs `sync_issues.py` after merge, adds the branch rule.

- **2026-11-22 · agent (I-01):** Scaffold on `i01-scaffold`: folders incl. `tests/{unit,integration,e2e,fixtures}`, `src/` stubs, `.gitignore`, `pyproject.toml` (ruff + pytest config), pinned `requirements.txt` / `requirements-dev.txt` for **Python 3.12** (`.python-version`), README setup. Verified: fresh 3.12 install, `pip-audit` clean, ruff format + lint pass, src imports, `data/` ignored. Also reformatted `scripts/*.py` to pass ruff. Next: I-23 CI.

- **2026-11-22 · agent:** Rebuild done: issues #23 to #44, prompts present, no footers, no app tag. They predate the schedule fix, so added `scripts/sync_issues.py`; dry run shows 7 issues + 3 milestones to update. Aditya still not a collaborator (9 issues unassigned).

- **2026-11-22 · agent:** Checked plan against the spec and UCSD calendar. Deadline confirmed as Tue 12-01; Thanksgiving 11-26/27 made buffer. Slides (I-19) now start Wed 11-25 (Order 3); presentation gets about 3 days. I-07, I-13, I-15 raised to P0 (spec requires them). Added day-by-day plan and talk time budget to ISSUES.md. I-11, I-13, I-15 moved to Part 4. Not yet on GitHub: Waleed must run `scripts/create_github_issues.py`.

- **2026-11-21 · agent:** Added `AGENTS.md` (shared instructions, replaces any other agent file). Every issue in ISSUES.md now has an agent prompt; labels are `P0`/`P1`, `Order N`, `Waleed`/`Aditya`. `scripts/create_github_issues.py` now deletes the old issues and recreates them from Waleed's machine; `scripts/assign_aditya.py` assigns Aditya after he accepts the invite. Next: Waleed runs both scripts.

- **2026-11-21 · agent:** Renamed labels `role:P1` -> `Waleed`, `role:P2` -> `Aditya` on GitHub and in docs/script.

- **2026-11-21 · agent:** Added label descriptions and `Order 1` to `Order 11` labels (dependency sequence) on GitHub and in ISSUES.md. Note: priority labels on GitHub are now `P0`/`P1` (renamed on GitHub); docs still say `priority:p0`/`p1`.

- **2026-11-21 · agent:** Team is 2 people. Replaced `role:A` to `role:D` with `role:P1` (waleedA13) / `role:P2` (teammate) on GitHub. P1 assigned. Next: invite P2 as collaborator and assign `role:P2` issues.

- **2026-11-21 · agent:** Created on GitHub: labels (incl. `role:A` to `role:D`), 6 milestones, issues #1 to #22 in I-NN order. Assigned `waleedA13` to role A + everyone issues. Script switched to REST (`gh api`). Next: invite teammates, then assign by `role:` label.

- **2026-11-21 · agent:** Inspected repo (README only, 1 commit, `main` only, no TODOs). Wrote `HANDOFF.md` + `ISSUES.md`. Nothing committed to git. Open: A1 to A4 need human confirmation; issues not yet on GitHub.
- **2026-11-21 · agent:** Added `scripts/create_github_issues.py` (labels, 6 milestones, 22 ordered issues, role-based assignees). Dry run passes. Needs ROLES usernames filled in, then run with `gh`.

## 6. Handoff Checklist (before ending ANY session)

- [ ] Work committed on your `i<NN>-…` branch and pushed (or merged). No uncommitted notebook outputs in drafts.
- [ ] `ISSUES.md`: your issue's `status:` label and acceptance-criteria checkboxes updated; Owner cleared if you're abandoning it.
- [ ] `HANDOFF.md §4` table reflects reality (move issues between rows).
- [ ] `HANDOFF.md §5`: one dated entry: what you did, what's half-done, exact next step, any new numbers produced (with the notebook cell they come from).
- [ ] New assumptions or decisions added to §0 or `docs/decision.md`.
- [ ] If you changed `src/` interfaces, split, or metrics: say so in §5 in **bold**, since it affects everyone.
- [ ] `_Last updated_` line at the top bumped.
