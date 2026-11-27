# LendingClub Credit Risk Research

An applied machine learning research project on eventual loan charge-off using historical LendingClub accepted loans. The initial notebook establishes the population and target; predictive modeling has not been conducted.

## Research question and scope

Can information available at origination distinguish loans that will eventually be charged off from loans that will be fully paid, within LendingClub's accepted-loan population?

Individual loans are the unit of analysis. Charge-off is an operational default proxy, not a reconstructed 90-day delinquency event or a fixed-horizon probability. Rejected applications have no observed repayment outcomes and remain outside the modeling scope.

## Verified initial investigation

[Notebook 01](01_data_preparation/01_initial_eda.ipynb) was executed sequentially in a fresh kernel on November 27, 2026, with exports disabled. All 88 code cells completed without errors. The export cells were enabled afterward and their execution is tracked separately below.

- Remove 33 aggregate/non-loan records and the entirely missing `member_id` column.
- Correct dictionary names and descriptions, inspect undocumented fields, and separate high-risk fields into an ID-keyed audit DataFrame.
- Normalize historical credit-policy-prefixed terminal statuses; assign Fully Paid = 0 and Charged Off = 1. Historical underwriting differences remain a limitation.
- Retain origination-year and contractual-term cohorts with label coverage strictly above 99.9%; remove remaining unlabeled rows only afterward.
- Final study population: **676,302 loans and 109 columns**, comprising 575,756 fully paid loans (85.13%) and 100,546 charged-off loans (14.87%).
- Retained cohorts: 36-month loans from 2007-2015 and 60-month loans from 2010-2013. Overall origination coverage is June 2007-December 2015.
- The final population retains 29.92% of the pre-cohort-selection loans and is 91.83% 36-month loans. Selection changes both historical coverage and term composition.
- Two charge-off labels remain inconsistent with full recorded principal repayment. They are retained and documented as unresolved; unpaid interest/fees or reporting differences remain hypotheses.

The 99.9% rule is a researcher-selected operational criterion, not a literature-prescribed threshold. Near-complete observed labels do not eliminate selection bias or establish exact contractual follow-up.

## Local artifacts

| Artifact | Status |
| --- | --- |
| Raw accepted and rejected archives | Available locally, excluded from Git |
| Original external dictionary (`00_data/data_dictionary.tsv`) | Available locally; incomplete reference |
| Revised dictionary (`00_data/credit_compass.tsv`) | Exported and verified: 109 field definitions; local only |
| Study population (`00_data/processed/credit_compass_study.csv.gz`) | Exported and verified: 676,302 x 109; local only |
| Audit evidence (`high_risk_df`) | Reproducible by rerunning Notebook 01; not exported as model inputs |

See [data provenance and artifact documentation](00_data/README.md) and the [research log](RESEARCH_LOG.md). Raw and generated datasets must not be committed.

## Repository layout

```text
00_data/                  Local raw inputs, dictionaries and processed datasets
01_data_preparation/      Record audit, target construction and population preparation
02_baseline_modeling/     Subsequent model comparison and experimentation
99_deliverables/          Academic deliverables and supporting material
AGENTS.md                 Commit conventions and scientific traceability
RESEARCH_LOG.md           Dated decisions, verified findings and open questions
requirements.txt          Pinned and grouped project dependencies
```

## Environment and reproduction

The verified environment uses Python 3.13.3, Pandas 3.1.1 and Matplotlib 3.11.2.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Open Notebook 01 with the project environment and run it from top to bottom, from the repository root or notebook directory. It progressively filters `accepted_df`; restart the kernel before a clean rerun. Raw archives remain unchanged. The rejected archive is audited in chunks, and accepted-file parser settings limit temporary memory without reducing numerical precision.

Export cells are now enabled. For analytical reruns without rewriting local artifacts, comment them first. The initial verified run retained all relevant outputs and did not export data. The revised dictionary and study population were subsequently exported by executing only their respective save cells, in separate steps. Their checksums and verification results are recorded in the data documentation. High-risk audit fields are deliberately absent from the modeling-data export. `id` is a join key and `target` the outcome; neither is a predictor.

## Planned research work

1. Investigate temporal partitions and document a provisional train/validation/test configuration.
2. Perform predictor EDA exclusively on the provisional training population.
3. Prepare train-fitted preprocessing with configurable, explicitly provisional defaults.
4. Establish baseline and model-comparison methodology, including at least five classifiers, calibration and temporal evaluation.
5. Prepare the partial course submission due December 2, 2026. Expensive model searches await preprocessing review.

Final partitions, feature exclusions, imputation, encoding, outlier handling and evaluation choices require researcher review. No predictive performance claims or scientific contributions are asserted at this stage.

## Limitations

Accepted-loan selection, a single outcome snapshot, incomplete field documentation, unverified snapshot date, historical policy changes, different retained year ranges by term, and two unresolved audit cases limit interpretation. The final schema is not an approved predictor set. Observations are descriptive and do not establish causal effects or generalization to future borrowers.
