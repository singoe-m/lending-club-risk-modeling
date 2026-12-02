# Consolidated submission notebook ? assembly outline

Status: assembly plan and evidence map. Notebook 02 now records approved partitions; Notebook 03 contains reviewed active training EDA; Notebook 04 verifies the approved preprocessing through fresh-kernel execution and verified fitted exports. The standalone consolidated notebook is `Notebook_Grupo_1.ipynb`; the December 2 technical-release checks and remaining packaging dependencies are recorded in `RELEASE_VALIDATION.md`.

## Intended reading order

1. Research question, unit of analysis, information boundary and limitations.
2. Data identity and environment versions; connect inputs to checksums.
3. Record/dictionary integrity and accepted-loan scope.
4. Target definition, policy-status normalization and outcome availability.
5. Cohort criterion and population-selection impact.
6. Target consistency, small principal differences and unresolved cases.
7. Final population and approved active/random, active/chronological and reserved/60-month partitions.
8. Training-only feature EDA.
9. Configurable training-fitted preprocessing and integrity checks.
10. Proposed experimental methodology, findings, open decisions and references.

## Source map

| Submission component | Authoritative notebook / file | Preserve |
| --- | --- | --- |
| Data audit and target | `01_initial_eda.ipynb`, sections 3-6 | Evidence, target mapping, separate observations/decisions |
| Cohort criterion and target audit | Notebook 01, sections 7-8 | Denominators, references, unresolved explanations |
| Final population | Notebook 01, sections 9-10 | Attrition and final scope; IDs/outcomes outside predictors |
| Evaluation configurations | `02_population_partitioning.ipynb` | Approved settings, configuration-specific coverage, reserved status and manifest verification |
| Predictor EDA | `03_training_population_eda.ipynb` | Configuration-specific training evidence, approved decisions and planned underwriting ablation |
| Preprocessing | `04_feature_preprocessing.ipynb`, `01_data_preparation/support/preprocessing.py` | Independent training-only fits, approved engineering, fourteen tests, opt-in exports disabled during release verification |
| Protocol | `02_baseline_modeling/EXPERIMENTAL_METHODOLOGY.md` | Proposal status, five algorithms, no invented results |

## Assembly rules

- Freeze the reviewed configuration first. Do not combine old outputs with newly changed transformations as though they were one fresh run.
- Keep one meaningful purpose per cell and code cells together within each subsection, followed by Observations and Decisions.
- Avoid duplicating huge tables or every histogram. Preserve the population accounting, cohort evidence, important EDA summaries and preprocessing checks.
- Keep data artifacts local and paths relative to the repository. Explain required inputs for an instructor who does not have the archives.
- Plan explicit cleanup between large phases to avoid retaining multiple full datasets in memory. Keep training-only scope intact when moving EDA cells.
- Record export side effects clearly. The researcher has authorized the current local exports, but submission execution should not silently overwrite unrelated artifacts.
- A final sequential execution and visual review must precede submission. Notebook 02 has passed execution with the new configurations; Notebook 03 has executed for both active training populations; Notebook 04 has exported independent active fits and passed read-back verification.
- Include a concise statement that no predictive model experiments have been conducted. Do not create a model-results section with fabricated values.

## Acceptance checklist

- [ ] Researcher approval reflected consistently in every provisional statement.
- [ ] Paths match `processed/partitions/<configuration>/`; future EDA and preprocessing artifacts remain separated by active configuration.
- [ ] Loan-level source data excluded from Git and submission artifacts unless the course explicitly requests them.
- [ ] IDs and target roles documented; post-origination fields stay outside predictors.
- [ ] No holdout feature-target exploration or fitting on holdouts.
- [ ] Correct source hashes, package versions and clear evidence provenance.
- [ ] All figures readable and all numerical findings traceable to outputs.
- [ ] Author and contribution fields completed only from verified team information.
