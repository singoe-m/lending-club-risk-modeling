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
01_data_preparation/      Research notebooks in execution order
  support/                Companion code, configuration and artifact provenance
02_baseline_modeling/     Subsequent model comparison and experimentation
99_deliverables/          Academic submission milestones
  01_partial/             Partial report, presentation and notebook preparation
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

## Evaluation configurations and next steps

[Notebook 02](01_data_preparation/02_population_partitioning.ipynb) implements and
verifies the approved configurations below without changing Notebook 01's population:

| Configuration | Status | Training | Validation | Test | Population |
| --- | --- | ---: | ---: | ---: | ---: |
| `stratified_random` | active | 473,411 | 101,445 | 101,446 | 676,302 |
| `chronological` | active | 230,706 | 162,570 | 283,026 | 676,302 |
| `chronological_60_month` | reserved | 20,898 | 12,250 | 22,132 | 55,280 |

The random split uses joint target × term stratification and seed 42. The active
chronological split trains through 2013, validates on 2014 and tests on 2015;
validation and test contain only 36-month loans. The reserved 60-month split uses
2010–2012 / January–June 2013 / July–December 2013 and remains restricted to partition
construction and verification. All exports are local under
`00_data/processed/partitions/<configuration>/` with a manifest and hash report.

[Notebook 03](01_data_preparation/03_training_population_eda.ipynb) completed
training-only EDA separately for both active configurations: all 37 code cells
passed, and observations and decisions have been reviewed and approved.

| Active training population | Loans | Fully Paid | Charged Off | Charge-off share | Entirely missing fields |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stratified random | 473,411 | 403,029 | 70,382 | 14.87% | 12 |
| Chronological | 230,706 | 194,607 | 36,099 | 15.65% | 29 |

Configuration-specific evidence is local under
`00_data/processed/training_eda/<configuration>/`. The two EDA reports record
`feature_treatments_selected: true`, meaning approved selections, not applied
transformations or a complete per-column policy. Notebook 03 records the detailed
exclusions and follow-up checks. No training rows or feature values were changed.
[Notebook 04](01_data_preparation/04_feature_preprocessing.ipynb) now implements
reviewed independent active preprocessing and has passed fresh-kernel in-memory
verification: 246 random-protocol features and 242 chronological-protocol features.
Credit-history duration and FICO interval midpoints are enabled; ZIP codes are
excluded while state is retained. All 14 regression tests pass. Both fitted
pipelines and their audit metadata are now exported and independently verified.
No transformed dataset is exported and no classifier is trained.

Retain `grade`, `sub_grade` and `int_rate`: they were available at origination and
are not target leakage under the investor-oriented scenario. Modeling will compare
underwriting-only, borrower/loan characteristics excluding underwriting outputs
and direct derivatives such as `installment`, and all eligible predictors under
both active protocols. No ablation results are available.

Reuse preprocessing implementation logic, but never fitted statistics, selected
hyperparameters, models or held-out findings across configurations. Results reuse
the same observations and are not statistically independent. Explicit term
segmentation remains a future modeling experiment. Chronological evaluation is
retrospective because historical label-availability dates are unknown; it cannot
establish temporal generalization for later 60-month loans absent from its holdouts.

The [experimental methodology](02_baseline_modeling/EXPERIMENTAL_METHODOLOGY.md)
records the approved underwriting ablation and the modeling design approved on
December 2, 2026.
Reference preprocessing is approved, exported and verified; unresolved data
questions and model-specific alternatives remain for modeling. ROC-AUC is the
primary selection metric; Gini is its equivalent transformation. Internal validation
uses three joint-stratified folds for random evaluation and three expanding
chronological windows validating in 2011, 2012 and 2013, subject to class/term
support checks. Randomized search uses seed 42 and up to 15 initial configurations
per algorithm, arm and protocol, maximizing mean internal ROC-AUC. AP/PR and
probability-quality measures are complementary. Transformations are refitted inside
each fold; outer-training-selected schemas are not strictly fold-isolated selection.
Outer validation compares candidates; test is reserved until decisions are frozen.
Thresholds, definitive calibration, final refit and uncertainty remain deferred. The [partial submission plan](99_deliverables/01_partial/PARTIAL_SUBMISSION_PLAN.md),
[consolidated-notebook outline](99_deliverables/01_partial/CONSOLIDATED_NOTEBOOK_OUTLINE.md),
[related-work notes](99_deliverables/01_partial/RELATED_WORK.md) and
[references](99_deliverables/01_partial/references.bib) support preparation, not a
finished report, deck or assembled submission. No predictive performance claims
are made.

## Limitations

Accepted-loan selection, a single outcome snapshot, incomplete field documentation, unverified snapshot date, historical policy changes, different retained year ranges by term, and two unresolved audit cases limit interpretation. The 109-column study export is not itself the model predictor matrix. Observations are descriptive and do not establish causal effects or generalization to future borrowers.

## Current continuation checkpoint

The revised dictionary and 676,302-loan study population remain unchanged. The
three approved partition configurations have been generated and verified. Old
partition files and the future pool have been removed. Historical EDA and fitted
preprocessing remain retained but superseded. Notebook 03 now records reviewed
EDA for both active training populations. Notebook 04 completed a fresh-kernel
rerun with authorized exports. Independent read-back checks confirm both saved
pipelines and their feature schemas; hashes are registered separately. See the [research log](RESEARCH_LOG.md) for the methodological
revision and its effect on comparability.

## Preprocessing review and checks

`01_data_preparation/support/preprocessing.py` is the reusable project implementation used
by Notebook 04, not a temporary execution helper. Its settings are explicit in
`preprocessing_config.json`. Defaults include median numeric imputation, an explicit
missing category, training-selected unscaled indicators, sparse one-hot encoding
and uncentered numerical scaling; clipping and frequency grouping are disabled.
Credit-history duration and FICO interval midpoint are enabled. ZIP codes are
excluded and state is retained. Notebook 03 now records approved exclusions and required investigations;
the approved reference settings and engineering are now verified in memory for
both active configurations. The approved fitted pipelines, feature names,
exclusion ledgers and reports are local under `00_data/processed/preprocessing/`.
Independent read-back verification confirms their provenance and configuration.
Alternative estimator-specific representations remain modeling questions.

```powershell
.venv\Scripts\python.exe -m unittest discover -s tests -v
```


Fourteen tests cover training-only statistics, unseen categories, empty fields,
stable schemas, source nonmutation, leakage-field rejection, optional clipping,
combined date/FICO derivations and in-memory serialization. Notebook 04 additionally
verifies every transformed training row. These checks establish implementation
behavior, not predictive performance. Historical fitted outputs under
`00_data/processed/provisional/preprocessing/` are retained but must not be reused.
No classifier or large transformed matrix is exported. Temporary editing and
verification helpers remain under ignored `tmp/`.

The [artifact registry](01_data_preparation/support/ARTIFACTS.md) records source and
configuration-specific partition and preprocessing hashes. `01_data_preparation/support/` groups
maintained companion code, configuration and provenance; generated data stay local.

## AI assistance

OpenAI Codex assisted with research brainstorming, code syntax checks,
commit organization, and refinement of syntax, clarity and research tone
in notebook Markdown cells. AI also prepared the consolidated partial-delivery
notebook from the full investigation, as disclosed within that notebook.
Marcelo Poggi reviews and approves methodological decisions and remains
responsible for the interpretation and validation of the work.

## License

This project is licensed under the [MIT License](LICENSE). Third-party datasets
retain their original licensing terms.

## Partial-delivery technical release — December 2, 2026

The portable [consolidated notebook](99_deliverables/01_partial/Notebook_Grupo_1.ipynb)
passed a fresh-kernel run and independent checks against the original population,
three partition manifests and transformed-feature names, with all 14 regression
tests passing. Exports were disabled; original data and approved artifacts are
unchanged. No predictive experiments have begun. The local `P1_Grupo_1.zip` contains
exactly the Spanish four-page A4 paper, verified notebook, current 12-slide Canva
PDF and contribution self-assessment (Marcelo 100%, other members 75% each).
The ZIP and downloaded PDFs remain local; they are not staged as source changes.
See [release validation](99_deliverables/01_partial/RELEASE_VALIDATION.md) for checks,
incidents, environment and [SHA-256 hashes](99_deliverables/01_partial/RELEASE_SHA256SUMS.txt).
Nothing has been uploaded to Paideia.
