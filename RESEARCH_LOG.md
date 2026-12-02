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

## 2026-11-27 - Predictor EDA on provisional training population

**Historical prototype:** This entry describes the retired training population. The reviewed active-configuration EDA is recorded separately below.

- **Type:** Descriptive analysis; no approved feature-treatment decisions.
- **Population:** Verified `train.csv.gz`, 95,902 loans, 80,827 class 0 and 15,075 class 1. The artifact hash is checked before loading; no validation/test feature data are read.
- **Coverage:** 88 numerical and 19 string predictors before treatment. Twenty-nine fields are entirely missing; three have one observed value. Missingness differs by training cohort. Cardinality, tails, plausibility flags, exact duplicates, correlations and target associations are documented.
- **Findings:** No equal nonconstant columns detected. The sampled FICO bounds have correlation 1.00 and loan/funded amounts approximately 0.99. Training interest-rate correlation with target is approximately +0.20 and FICO approximately -0.13; these are descriptive associations, not causal or validated predictive findings.
- **Verification:** Notebook 03 executes in a fresh kernel. Correlations use a fixed training-only sample of 20,000 (seed 42); summary tables are local and ignored. Graph labels were visually reviewed and adjusted for legibility.
- **Pending:** Confirm partitions and predictor availability, then review exclusions, imputation, indicators, encoding, scaling, outliers and derived features.

## 2026-11-27 - Configurable preprocessing implementation verified

**Historical prototype:** This record describes the retired training design, not the current approved active pipelines.

- **Type:** Reusable functionality and provisional configuration; not approved feature methodology.
- **Implementation:** Notebook 04 uses `preprocessing.py` and `preprocessing_config.json`; all statistics and category vocabularies are fitted on the 95,902-loan training artifact only. No validation/test feature data are loaded.
- **Defaults:** Median numeric imputation; missing category; missingness indicators; bounded sparse one-hot encoding; optional standard-deviation scaling without centering. Clipping is disabled. Raw text/identifier/date exclusions and credit-history derivation are explicit provisional choices.
- **Verification:** Eight synthetic integrity tests pass, covering train-only statistics, unknown categories, empty fields, nonmutation, schema order/missing fields, rejection of excluded leakage fields, clipping, date derivation and serialization. Notebook 04 runs in a fresh kernel and verifies finite values and stable feature names.
- **Output:** 95,902 x 271 sparse training representation, approximately 127 MiB versus 198 MiB dense. The matrix is not exported; the local fitted object and report retain source/configuration/implementation hashes. Reloaded transformations agree with the fitted output.
- **Limitations:** Tests establish software behavior, not treatment suitability. Predictor availability, empty fields, geography, underwriting outputs and feature engineering still require review. No classifier or parameter search has been run.
- **Next:** Proposed experiment protocol and course-deliverable outlines; await methodological review before fitting predictive models.

## 2026-11-27 - Provisional artifact provenance registered

**Retrospective prototype record:** This checkpoint describes the retired artifact layout before active exports were approved. It is retained as historical provenance, not a new registration of the current configuration.

- **Type:** Data/provenance checkpoint.
- **Record:** `01_data_preparation/ARTIFACTS.md` identifies the source study population, five partition/manifest exports and the fitted preprocessing object by hash; no raw or derived loan rows are version controlled.
- **Layout:** Partition CSVs are in `processed/provisional/partitions/`; manifest/report are in `metadata/`; EDA and fitted preprocessing retain separate directories.
- **Checks:** All moved CSV hashes match the independently verified exports. Notebook structure and syntax pass after path changes. A fresh rerun is deferred by the 300 MiB RAM guard and is explicitly marked pending.
- **Method status:** Partitioning and preprocessing remain provisional. Existing target/cohort decisions are unchanged.

## 2026-11-27 - Organized artifact regeneration verified

**Retrospective prototype record:** The execution below concerns the retired 95,902-loan design and preceded approval of the active configurations. This later documentation commit records that earlier verification; it does not rerun or replace the active pipelines.

- **Type:** Reproducibility finding.
- **Method:** Rerun Notebooks 02, 03 and 04 sequentially in separate fresh project kernels after directory reorganization. The resource guard initially deferred execution below 300 MiB available RAM; execution proceeded only after memory recovered.
- **Results:** All three notebooks execute without errors. Every regenerated partition/manifest hash equals the registered version. The fitted preprocessing object is also byte-identical, remains 271 output features, and passes all eight integrity tests.
- **Interpretation:** The path-only reorganization preserves computational results and deterministic local exports under this pinned environment. This is implementation/reproducibility evidence, not predictive performance or methodological approval.
- **Resource state:** Execution kernels are closed after each notebook; no user application was closed.

## 2026-11-27 - Experimental protocol proposed

- **Type:** Proposed methodology; researcher approval pending.
- **Artifact:** `02_baseline_modeling/EXPERIMENTAL_METHODOLOGY.md`.
- **Scope:** Logistic regression, decision tree, random forest, Extra Trees and histogram gradient boosting, with a prevalence-based dummy reference. Proposes average precision/ROC-AUC, probability scoring and calibration inspection, threshold-specific reporting, chronological internal tuning and bounded computation.
- **Safeguards:** Fit preprocessing inside training folds, preserve test isolation, adapt representation for dense-only estimators, distinguish probability quality from calibration alone, and document the unknown outcome-availability-date limitation.
- **Verification:** Algorithm references and official metric/calibration documentation were checked. All settings, metric priorities, calibration and tuning budgets remain proposals. No classifier experiment has been run.
- **Next:** Researcher review of partitions, feature availability, treatments and evaluation objectives.

## 2026-11-27 - Existing engineered feature preservation fixed

**Retrospective prototype correction:** The regression and nine-test verification below concern the retired implementation, before the approved active pipelines. This later documentation commit retains that evidence; the fix is already incorporated in the amended shared implementation and its 14-test suite.

- **Type:** Retrospective record of an implementation correction; retired prototype results were unchanged.
- **Issue:** `FeatureBuilder` omitted an existing `credit_history_months` input when automatic derivation was disabled, creating a mismatch with its advertised output schema.
- **Evidence:** A new regression test reproduced the failure before the fix. The transformer now omits the generated column only when it will construct that column itself.
- **Verification:** All nine integrity tests pass. Notebook 04 executes in a fresh kernel and still produces 271 features; the fitted-pipeline artifact remains byte-identical. The implementation hash is updated in the artifact registry to `792e9f3b32fe8bd9863872fb01ca1f2e6bc8f987a91ebb303037a95a227a8f97`.
- **Scope:** No target, cohort, partition or provisional treatment setting changed. Earlier eight-test records remain historical evidence of the earlier implementation checkpoint.

## 2026-11-27 - Partial-submission supporting material prepared

- **Type:** Deliverable preparation and verified literature support.
- **Artifacts:** Four-page IEEE report plan with evidence/page budgets and a draft abstract; nine-slide ten-minute presentation outline; consolidated-notebook assembly map; related-work questions and six verified candidate papers; seven BibTeX records including the SEC source.
- **Verification:** Bibliographic details were checked against publisher/primary pages. Local Markdown links and bibliography structure pass. Numbers are sourced from the executed notebooks; no classifier performance, novelty claims or group-contribution percentages are invented.
- **Status:** These are outlines and supporting material, not a completed rendered report, slide deck or assembled submission notebook. Course rubric, authorship and methodological choices still require researcher input.
- **Handoff:** All four research notebooks are executed, local artifacts are verified, nine preprocessing tests pass and no classifier search has run. Review partition scope and feature availability before approving treatment/metric choices and conducting model experiments.

## 2026-11-27 - Notebook companion files grouped

- **Type:** Repository organization; no analytical or methodological changes.
- **Layout:** The five non-notebook companion files from `01_data_preparation/` now reside in `01_data_preparation/support/`: reusable preprocessing code, two configurations, the CSV schema and the artifact registry.
- **Scope:** This folder contains maintained support files, not only generated outputs. Generated datasets and fitted objects remain in the existing processed-data directories. Earlier log entries retain their historical file locations.
- **Compatibility:** Notebook imports, file references, tests and current documentation links are updated. File hashes are unchanged; recorded notebook outputs predate this path-only move.


## 2026-11-27 - Complementary partition configurations approved and exported

- **Type:** Approved methodological revision and data/provenance verification.
- **Decision:** Preserve Notebook 01's 676,302 labeled loans, 13 cohorts, >99.9% label-coverage rule and target. Replace the provisional common-term window and unused future pool with two full-population active configurations and one reserved historical 60-month configuration.
- **Active random:** 70/15/15; joint target × term stratification; seed 42; 473,411 / 101,445 / 101,446 loans. Objective: unseen loans within the historical population. Year stratification is not adopted.
- **Active chronological:** Train 2007–2013 / validate 2014 / test 2015; 230,706 / 162,570 / 283,026 loans. All 55,280 eligible 60-month loans are retained in training; validation/test are 36-month only and cannot establish temporal generalization for 60-month loans.
- **Reserved chronological 60-month:** Train 2010–2012 / validate January–June 2013 / test July–December 2013; 20,898 / 12,250 / 22,132 loans. Export and verify only; EDA, preprocessing and modeling remain deferred until explicitly requested. No term-segmented models are approved.
- **Implementation:** Notebook 02 now contains only approved settings, metadata summaries, assignment checks, streamed exports and disk read-back verification. Settings reside in `01_data_preparation/support/partition_config.json`; each configuration has three CSVs, a manifest and a hash/report file under `00_data/processed/partitions/`.
- **Verification:** All seven Notebook 02 code cells pass in a fresh kernel. All nine stored partition files retain the 109-column source schema. Every stored loan's ID, class, term and origination month matches its assignment; manifests are exhaustive and disjoint within each configuration. Both classes and chronological boundaries are verified. An independent check reproduces random memberships with seed 42 and confirms stored artifact hashes. Source SHA-256 remains `c847415b6a58f2357603aec5fce06ba3bfb2012ac67469cbfaff79b6522de335`; current output hashes and sizes are registered in `01_data_preparation/support/ARTIFACTS.md` and local reports.
- **Retirement:** Deleted the four previous partition CSVs (including the future pool) and old manifest/report at the researcher's request. Retained an ignored local snapshot of the old report; earlier log entries and Git history retain prior provenance. Historical EDA summaries and the fitted preprocessing object remain retained but superseded, not reusable. Previous results are not comparable as results on the new development populations.
- **Independence and limitations:** Observations overlap between configurations; results are not statistically independent. Do not transfer learned statistics, hyperparameters, trained models or held-out findings across configurations. Prior exploratory exposure is acknowledged. Chronological evaluation remains retrospective because historical outcome-availability dates are unknown; loan-ID disjointness does not establish borrower disjointness.
- **Scope:** Notebook 01, Notebook 03, Notebook 04 and reusable preprocessing code are unchanged. No new predictor EDA, preprocessing fit or classifier experiment was conducted. Documentation distinguishes the approved partitions from pending treatment/model choices.
- **Next:** Researcher review of Notebook 02 before adapting 03 and 04 for separate training-only EDA and independent preprocessing fits on the two active configurations.


## 2026-11-27 - Active training EDA executed and reviewed

- **Type:** Descriptive findings, approved EDA decisions and artifact provenance.
- **Scope:** Notebook 03 analyzes only random training (473,411 loans) and chronological training (230,706). Notebook 01, Notebook 02, target, cohorts and all partition assignments are unchanged. Reserved 60-month data and validation/test predictors are not analyzed.
- **Execution:** All 37 code cells completed sequentially in a fresh project kernel, with no cell error/warning outputs. Four figures were visually reviewed. Source hashes, shapes and target totals match the active partition reports. Ten compact summary CSVs and one provenance report per active configuration were generated locally; no transformed modeling dataset was exported.
- **Findings:** Random training is 14.87% charged off, with 12 entirely missing and 73 partially missing fields. Chronological training is 15.65% charged off, with 29 entirely missing and 56 partially missing fields. Availability varies by origination year. No exactly equal nonconstant pair is found. Numerical extremes remain unresolved; correlations and target associations are descriptive rather than causal or validated predictive effects.
- **Approved decisions:** Preserve population/labels; exclude configuration-specific entirely missing and fully observed constant fields, URLs and raw job/loan titles from initial predictors. Keep rare events without blanket percentage/IQR/correlation rules; leave clipping disabled until justified. Resolve missing-value meanings, sparse-field availability, extreme values, funding availability and FICO redundancy before implementing affected treatments. Evaluate estimator-specific missing handling and transformations within training. These approvals include investigations, not invented resolutions or fully specified treatment settings.
- **Underwriting and leakage:** Retain grade, sub_grade and int_rate under the investor-oriented scenario: they were available at origination and are not target leakage. Their associations do not establish other features' incremental value.
- **Approved modeling ablation:** Compare underwriting outputs only; eligible borrower/loan characteristics excluding underwriting outputs and direct derivatives such as installment; and all eligible predictors. Run independently under both active protocols with fixed row assignments and comparable selection procedures, fitting/tuning each arm independently. No ablation or classifier experiment has been run.
- **Artifact status:** Local evidence is under `00_data/processed/training_eda/<configuration>/`. After review, `feature_treatments_selected` was set to true in the notebook export code and both saved reports without recomputing statistics. It records approved selections, not applied exclusions or a per-column selection map. Current report hashes are in the artifact registry.
- **Implementation boundary:** Notebook 04 and existing fitted objects remain unchanged. No new imputation, feature removal, model fit or hyperparameter search was performed. Start with unified unweighted baselines and a prevalence reference; segmentation remains a future experiment. Exact metrics/thresholds/tuning settings remain separate choices.
- **Limitations:** Configurations reuse observations and are not independent. Do not transfer learned decisions or held-out findings between protocols. Chronological evaluation remains retrospective; its active holdouts cover only 36-month loans. Retain historical prototype records as historical, not active results.
- **Next:** Implement the approved EDA policy and follow-up checks in independent active Notebook 04 workflows as a separate task. Keep the reserved configuration deferred.


## 2026-11-27 - Notebook 04 finalized and verified in memory

- **Type:** Approved feature definitions, preprocessing implementation and in-memory verification; no artifact-generation checkpoint.
- **Approved changes:** Derive credit_history_months from origination and earliest credit-line months; replace both FICO bounds with fico_score, the interval midpoint rather than the exact score; exclude ZIP code while retaining state. Original date and FICO source fields are removed after derivation. Missing derived values follow the existing numerical imputation policy. Finer geography remains a future experiment requiring fairness assessment.
- **Preserved policy:** Independent random and chronological training pipelines; reviewed exclusions/availability deferrals; median numerical imputation; separate unscaled numerical missingness indicators; categorical missing labels and sparse one-hot encoding; uncentered standard-deviation scaling; no log transform, clipping or row filtering. Underwriting outputs remain eligible for the baseline and their approved ablation remains deferred to modeling. Reserved analysis and explicit term segmentation remain deferred.
- **Implementation:** The shared FeatureBuilder and build_preprocessor implement the current definitions; Notebook 04 uses the same tested implementation. The source preprocessing_config.json records approved status, enabled derivations, settings and the two exclusion schemas selected from the respective outer training populations. Approval is distinct from export status.
- **Execution:** All 11 code cells completed sequentially in a fresh project kernel, with all artifact-saving lines disabled. All 14 relevant regression tests pass, including five new focused feature-engineering cases. Serialization tests use in-memory buffers, not fitted-object files.
- **Random result:** 473,411 training rows; 67 retained raw predictors plus two engineered predictors; 69 pre-encoding predictors; 246 transformed features; 53 fit-selected numerical missingness indicators. Full-population CSR array storage is 338.929 MiB; dense float64 equivalent is 888.512 MiB.
- **Chronological result:** 230,706 training rows; 66 retained raw predictors plus two engineered predictors; 68 pre-encoding predictors; 242 transformed features; 53 fit-selected numerical missingness indicators. Full-population CSR array storage is 179.602 MiB; dense float64 equivalent is 425.956 MiB.
- **Verification:** Every training row was transformed in bounded chunks and checked for finite values and correct width. Feature names, row preservation, metadata/source-field exclusions, underwriting/state retention, source nonmutation, synthetic missing/unseen inputs, unchanged fitted medians/scales/vocabularies, independent fitted state and in-memory reload all pass. Matrix-array storage is measured without retaining a second full transformed matrix; it is not a peak-RAM measurement.
- **Methodological limits:** Transformations must be refitted within every internal optimization fold. The fixed schemas were selected using outer training populations, so refitting alone does not provide strictly fold-isolated schema selection. Missingness indicators are selected from fields missing during fit; new missingness is imputed without adding indicators. Joint-verification agreement was checked row by row, not inferred from matching counts.
- **Artifact boundary:** No processed dataset, fitted preprocessing object, feature-name file, manifest or exported report was created, overwritten or deleted. Existing generated artifacts are not evidence for this updated configuration; artifact metadata has not been replaced with unexported results. Export implementation is preserved but commented. Notebook cell outputs record the in-memory run.
- **Unresolved questions:** Funding availability, missing-value semantics, extreme values, underwriting ablation and finer-geography fairness remain for the modeling phase; no new investigation or classifier fit was introduced.
- **Exclusion interpretation:** Baseline omission is not always established invalidity. Funding timing is deferred in both protocols; random training also defers three joint fields and fourteen late-account measures. Their sparsity/time coverage does not demonstrate leakage or zero predictive value. Keep these as explicit eligibility questions, distinct from all-missing/constant exclusions, metadata roles, structured-model scope and approved source-field replacements.
- **Scope:** Notebook 01, Notebook 02 and Notebook 03 are unchanged by this finalization. No Git command or operation was performed. Source edits remain in the working tree. Stop here; artifact generation and its independent verification require separate explicit authorization.

## 2026-11-27 - Approved active preprocessing exports regenerated and verified

- **Type:** Authorized artifact generation and independent verification; no model training.
- **Trigger:** Read-back inspection found earlier active exports with 1,158 / 1,104 features, both derivations disabled and ZIP retained. Reports still marked them pending review. Older kernel objects are a plausible cause, not an established explanation.
- **Preservation:** Backed up all eight superseded active files under ignored `tmp/preprocessing-export-regeneration/superseded/`; their checksums and inspection evidence remain under `tmp/preprocessing-export-review/`. The 45 pre-existing study, partition, EDA and provisional artifacts remain unchanged.
- **Execution:** Under explicit researcher authorization, executed all 11 Notebook 04 code cells sequentially in a fresh project kernel, including the export cell. All 14 regression tests passed. Export reports now accurately identify persisted artifacts; the source configuration identifies approved export settings.
- **Outputs:** Saved one independent fitted pipeline, feature-name CSV, exclusion ledger and JSON report per active configuration. Random: 473,411 training rows and 246 features. Chronological: 230,706 training rows and 242 features. Both have 53 fit-selected numerical missingness indicators, enabled credit-history/FICO midpoint engineering and ZIP exclusion. No transformed loan-level dataset or classifier was exported.
- **Independent verification:** Reloaded both pipelines, compared feature names and approved settings, verified source/configuration/implementation/EDA hashes, transformed 1,000 training rows per protocol and exercised missing/unseen probes. Sparse values are finite; source frames and fitted medians, scales and category vocabularies remain unchanged. Fresh notebook execution additionally checked every training row. Exact artifact sizes and SHA-256 hashes are registered in `01_data_preparation/support/ARTIFACTS.md`.
- **Boundaries:** No population, target, partition, EDA or methodological choices changed. No held-out or reserved population was analyzed. Outer-training-selected schema limitations and internal-fold refitting requirements remain. Notebook export code is enabled; disable persistence before reruns intended to preserve artifacts. No push is authorized.

## 2026-12-02 - Modeling selection design approved for the partial release

- **Type:** Researcher-approved future modeling design; data preparation remains closed.
- **Metrics:** Select by mean internal ROC-AUC; report credit Gini = 2 × ROC-AUC − 1 as an equivalent transformation, not independent evidence. AP/PR are complementary; log loss, Brier and calibration diagrams assess probability quality.
- **Internal validation:** Random protocol uses three folds jointly stratified by target and contractual term, shuffled with seed 42. Chronological protocol uses expanding training windows and validation years 2011, 2012 and 2013, with only earlier origination years in each training window. Verify class and term support before execution and retain the unknown historical label-availability limitation.
- **Search:** Randomized search with recorded seed 42; up to 15 initial configurations per algorithm, ablation arm and protocol, expandable according to stability and resources with justification. Maximize mean internal-validation ROC-AUC; refit transformations in every fold. Schemas selected from outer training are not strictly fold-isolated feature selection.
- **Selection boundary:** Compare candidates on their own outer validation partition; use test only after freezing decisions. Preserve the three approved arms, including exclusion of direct underwriting derivatives such as installment in the borrower/loan-only arm. Threshold, definitive calibration, final refit and uncertainty procedures remain deferred to modeling.
- **Scope:** No predictive experiments, hyperparameter search, new cohort rules, labels, preprocessing policies or historical-result changes are authorized by this entry. Earlier proposal records remain unchanged as historical evidence.

## 2026-12-02 - Partial-delivery notebook and academic release verified

- **Type:** Technical reproducibility and packaging checkpoint; no predictive experiment.
- **Version choice:** Local notebook matched its committed version. Drive held the same computational code except the three input paths, with a completed eight-cell run and historical optional-bottleneck warning. Selected that complete source on content, preserved all candidates and updated execution disclosure, portable paths and approved future methodology.
- **Verification:** The 14 repository regression tests passed (0.206 s). A fresh kernel ran the consolidated preparation and its 14 embedded checks, followed by independent comparison against original population metadata by ID, all three partition manifests and feature-name lists. All acceptance counts match; the run and audit took 60.510 s, with no errors or warnings in notebook outputs. All data files retain hashes, sizes and modification times; exports remained disabled.
- **Incidents and limits:** Sandbox kernel startup was interrupted before any analytical output, then a permitted local launch succeeded. Host transport and historical bottleneck notices, and PDF renderer font-substitution notices, are documented. Peak fit memory is not established because the sampled PID was the launcher. Optional export branches were not rerun.
- **Artifacts:** Spanish IEEE-style paper verified at four A4 pages; current Canva PDF verified at 12 slides and against Work's Drive checksum; self-assessment has Marcelo 100% and the other three members 75%. Assembled P1_Grupo_1.zip with exactly four root files and verified CRC, extracted bytes and SHA-256. Old 11-slide PDF and historical ZIPs were not used.
- **Scope:** No population, labels, cohorts, predictors, preprocessing decisions or historical research results changed. Current support checks for future chronological validation years 2011/2012/2013 pass without fitting models or executing folds. Outer-training schema and retrospective-label limitations remain explicit. No history rewrite, remote push or Paideia upload.
- **Evidence:** `99_deliverables/01_partial/RELEASE_VALIDATION.md`, `RELEASE_SHA256SUMS.txt`; detailed local evidence and downloads under ignored `tmp/release_2026-12-02/`.

## 2026-12-02 - Release notebook byte identity normalized

- **Type:** Packaging correction, no scientific or executable-source change.
- **Finding:** Final byte comparison found Windows CRLF in the notebook/ZIP versus LF in the Git blob. Parsed source, outputs and execution evidence were identical, but SHA-256 differed by serialization.
- **Correction:** Normalize the deliverable notebook to LF and add a path-specific `.gitattributes` rule; rebuild the exact four-file ZIP and its checksums. Preserve the prior build and manifest in ignored temporary evidence. Verify Git/canonical/ZIP notebook byte identity, CRC and extracted-file hashes.
- **Scope:** No rerun, population or artifact mutation, result change, history rewrite, push or Paideia upload. Record the correction in a new commit.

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
