# Research Log

Record dated entries as research proceeds. Distinguish proposed hypotheses,
methodological decisions, observed findings, and supported conclusions. Preserve
earlier entries and document revisions, including changes that affect comparability.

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
