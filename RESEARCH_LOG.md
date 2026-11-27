# Research Log

Record dated entries as research proceeds. Distinguish proposed hypotheses,
methodological decisions, observed findings, and supported conclusions. Preserve
earlier entries and document revisions, including changes that affect comparability.

**History convention:** Commits retain the original author dates of their work
checkpoints. Approved revisions and later execution outputs may be incorporated
by amendment; committer dates record the latest amendment. An author date is not
the execution time of every result included in that snapshot.

**Historical records:** Prototype entries describe work on retired configurations.
Retrospective notes identify earlier work recorded in a later commit; they do not
report a new execution of the active configuration. Entry order groups the
research stages and should not be read as Git commit order.

## 2026-11-27 - Initial population and target verified

- **Type:** Methodological decision and descriptive finding.
- **Question:** Define a reproducible accepted-loan population and charge-off proxy using a static LendingClub snapshot.
- **Decisions:** Normalize credit-policy-prefixed terminal outcomes; Fully Paid = 0, Charged Off = 1; leave other statuses unlabeled during cohort inspection. Require label coverage strictly above 99.9% by origination year and term, then remove remaining missing targets. Preserve high-risk fields separately by `id`; exclude them from predictors.
- **Verification:** Notebook 01 completed sequentially in a fresh Python 3.13.3 kernel, Pandas 3.1.1 and Matplotlib 3.11.2. All 88 code cells passed, including target and cohort assertions. Exports were disabled during the run, then enabled for separately authorized export steps. The rejected archive was streamed; accepted parsing retained full numerical precision.
- **Findings:** 33 anomalous records removed. Final labeled population: 676,302 x 109; 575,756 class 0 and 100,546 class 1. Retention is 29.92% of the 2,260,668-record baseline. Eligible terms cover different years. Principal discrepancies in 1,916 fully paid loans are small; two charged-off loans remain unexplained and retain their labels.
- **Limitations:** Selected historical accepted loans, static outcomes without a verified snapshot date, incomplete predictor-availability review, policy changes and term/year selection effects. The coverage threshold is a study-specific decision, not proof of unbiased outcome observation.
- **Sources:** SEC September 2010 Form 10-Q; Cohen et al. (2018), DOI 10.1089/big.2018.0092; Li et al. (2023), DOI 10.1016/j.ejor.2022.08.013. Details and references are in Notebook 01.
- **Artifact state:** Revised dictionary and study population exports are pending at this checkpoint. Raw files unchanged. No modeling or parameter searches performed.
- **Next steps:** Export and verify each artifact separately; then investigate provisional temporal partitions, training-only EDA and configurable preprocessing.

## 2026-11-27 - Revised dictionary exported and verified

- **Type:** Data provenance and verification.
- **Artifact:** `00_data/credit_compass.tsv`; UTF-8 TSV with header; 109 unique definitions, 2 columns, 8,554 bytes.
- **Method:** Execute only the enabled dictionary-save cell in the verified Notebook 01 kernel. Analytical cell outputs remain unchanged from the sequential run.
- **Checks:** Field-name uniqueness, trimmed strings, nonempty definitions, corrected joint-verification naming, disbursement entry and excluded high-risk fields passed.
- **SHA-256:** `af2c453cd67747651b58ac0c1a24f15288686deefadab51c1548240a831fec5d`.
- **Scope:** Dictionary references source fields, including `loan_status`; the derived `target` definition is in the notebook. Artifact remains local and ignored by Git.
- **Next:** Execute only the study-population save cell and document its independent verification.

## 2026-11-27 - Study population exported and verified

- **Type:** Data provenance and verification.
- **Artifact:** `00_data/processed/credit_compass_study.csv.gz`; 676,302 x 109; 79,911,048 bytes; ignored by Git.
- **Method:** Execute only the dataset-save cell after the dictionary documentation commit. Preserve the notebook's reviewed sequential-run output snapshot; record export execution here separately.
- **Checks:** Chunked verification confirms 676,302 unique IDs; class counts 575,756 / 100,546; no missing target labels; term counts 621,022 / 55,280; correct eligible cohort bounds; no status or high-risk fields.
- **SHA-256:** `c847415b6a58f2357603aec5fce06ba3bfb2012ac67469cbfaff79b6522de335` (compressed bytes).
- **Import note:** CSV loses dtype metadata; specify string IDs/text columns to avoid chunk-dependent inference. A deprecated float-precision option used in verification is unnecessary for future loaders.
- **Limitations:** The study population is selected and historical. Different term-specific origination bounds and unresolved audit cases remain documented. Hashes may differ after equivalent gzip exports because of timestamps.
- **Next:** Release the large Notebook 01 kernel; investigate temporal partitions and implement an explicitly provisional configuration, then train-only EDA and preprocessing.

## 2026-11-27 - Provisional temporal partitioning

**Historical prototype:** This entry records the earlier common-term design, superseded by the approved complementary configurations below.

- **Type:** Provisional methodology and data verification; researcher approval pending.
- **Alternatives:** Compare full-history annual splits with annual and half-year shared-term designs. Full-history validation/test contain only 36-month loans because 60-month eligible cohorts stop in 2013.
- **Provisional choice:** Train through 2012; validate January-June 2013; test July-December 2013. Keep later loans in a reserved future pool. This preserves both terms and classes in each development split while providing 95,902 training loans.
- **Artifacts:** Verified counts 95,902 / 53,374 / 81,430 / 445,596; ID manifest and report under `00_data/processed/provisional/`. Files are local and ignored. Source hash and deterministic gzip export settings are recorded.
- **Checks:** Notebook 02 executed from a fresh kernel. Independent chunked checks confirm all 676,302 IDs are assigned exactly once and all stored artifact hashes match.
- **Limitations:** Common-term evaluation uses only 2013; later 36-month loans remain unused. Outcome-availability dates are unknown, so origination chronology is not a verified deployment-time simulation.
- **Next:** Training-only predictor EDA; final partition choice awaits researcher review.

## 2026-11-27 - Complementary partition configurations approved and exported

- **Type:** Approved methodological revision and data/provenance verification.
- **Decision:** Preserve Notebook 01's 676,302 labeled loans, 13 cohorts, >99.9% label-coverage rule and target. Replace the provisional common-term window and unused future pool with two full-population active configurations and one reserved historical 60-month configuration.
- **Active random:** 70/15/15; joint target × term stratification; seed 42; 473,411 / 101,445 / 101,446 loans. Objective: unseen loans within the historical population. Year stratification is not adopted.
- **Active chronological:** Train 2007–2013 / validate 2014 / test 2015; 230,706 / 162,570 / 283,026 loans. All 55,280 eligible 60-month loans are retained in training; validation/test are 36-month only and cannot establish temporal generalization for 60-month loans.
- **Reserved chronological 60-month:** Train 2010–2012 / validate January–June 2013 / test July–December 2013; 20,898 / 12,250 / 22,132 loans. Export and verify only; EDA, preprocessing and modeling remain deferred until explicitly requested. No term-segmented models are approved.
- **Implementation:** Notebook 02 now contains only approved settings, metadata summaries, assignment checks, streamed exports and disk read-back verification. Settings reside in `01_data_preparation/partition_config.json`; each configuration has three CSVs, a manifest and a hash/report file under `00_data/processed/partitions/`.
- **Verification:** All seven Notebook 02 code cells pass in a fresh kernel. All nine stored partition files retain the 109-column source schema. Every stored loan's ID, class, term and origination month matches its assignment; manifests are exhaustive and disjoint within each configuration. Both classes and chronological boundaries are verified. An independent check reproduces random memberships with seed 42 and confirms stored artifact hashes. Source SHA-256 remains `c847415b6a58f2357603aec5fce06ba3bfb2012ac67469cbfaff79b6522de335`; current output hashes and sizes are recorded in local partition reports. A consolidated artifact registry is a later documentation task.
- **Retirement:** Deleted the four previous partition CSVs (including the future pool) and old manifest/report at the researcher's request. Retained an ignored local snapshot of the old report; earlier log entries and Git history retain prior provenance. Historical EDA summaries and the fitted preprocessing object remain retained but superseded, not reusable. Previous results are not comparable as results on the new development populations.
- **Independence and limitations:** Observations overlap between configurations; results are not statistically independent. Do not transfer learned statistics, hyperparameters, trained models or held-out findings across configurations. Prior exploratory exposure is acknowledged. Chronological evaluation remains retrospective because historical outcome-availability dates are unknown; loan-ID disjointness does not establish borrower disjointness.
- **Scope:** Notebook 01 and any downstream notebooks/code already introduced at this history checkpoint remain unchanged by this partition revision. No new predictor EDA, preprocessing fit or classifier experiment was conducted. Documentation distinguishes the approved partitions from pending treatment/model choices.
- **Next:** Researcher review of Notebook 02 before adapting 03 and 04 for separate training-only EDA and independent preprocessing fits on the two active configurations.

## Entry template

Copy this template for each future entry and complete only applicable fields.
Use identifiers and dataset versions only when they have been established.

### YYYY-MM-DD - Entry title

- **Type:** Hypothesis / Methodological decision / Experiment / Finding / Conclusion
- **Question or hypothesis:**
- **Decision and rationale:**
- **Method and configuration:**
- **Evidence and references:** Dataset version, code revision, experiment identifier,
  and artifact paths, where applicable.
- **Findings:** Observations, including negative or inconclusive results.
- **Conclusions and limitations:** Interpretation supported by the evidence.
- **Next steps or revisions:**
