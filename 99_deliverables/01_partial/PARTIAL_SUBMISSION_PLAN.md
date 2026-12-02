# Partial submission preparation ? December 2, 2026

Status: supporting material and outlines for researcher review. The four-page IEEE report, ten-minute presentation and final consolidated notebook have not been claimed as finished submissions. No classifier results or individual contribution percentages are available.

## 1. What can be reported now

| Evidence | Verified result | Source |
| --- | --- | --- |
| Initial integrity | 33 anomalous records removed; `member_id` entirely absent | Notebook 01, section 4 |
| Target | Fully Paid = 0; Charged Off = 1; other statuses initially unlabeled | Notebook 01, section 6 |
| Selected population | 676,302 loans x 109 columns; 14.87% charged off | Notebook 01, section 9 |
| Population retention | 29.92% of the pre-cohort-selection loans; term/year composition changes | Notebook 01, section 9 |
| Target consistency | Small principal discrepancies; two unresolved charge-off cases retained | Notebook 01, section 8 |
| Approved partitions | Active random: 473,411 / 101,445 / 101,446; active chronological: 230,706 / 162,570 / 283,026; reserved 60-month: 20,898 / 12,250 / 22,132 | Notebook 02 |
| Reviewed active training EDA | Random: 12 all-missing fields; chronological: 29; decisions approved, not applied | Notebook 03 |
| Approved preprocessing, exported and verified | Random: 246 features; chronological: 242; 14 tests pass; fitted exports verified; no classifiers | Notebook 04 |

These are data-preparation and implementation findings. They are not measures of predictive quality, proof of unbiased outcomes or a scientific novelty claim. Notebook 02 now verifies the approved configurations. Notebook 03 now contains reviewed EDA for the active training populations. Notebook 04 verifies the approved active preprocessing in memory. Active fitted exports passed independent read-back checks; provisional objects remain superseded. The underwriting ablation is approved for modeling but has not been run.

## 2. Proposed four-page IEEE report

Use the course-provided template and confirm the actual rubric. The official [IEEE Author Center](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/) provides conference templates. Page allocations below are planning estimates, not verified final layout.

**Working title:** Preparing LendingClub Data for Charge-Off Prediction.

| Page | Content | Evidence and space control |
| --- | --- | --- |
| 1 | Abstract, research problem, scope and focused related work | About 100-130 abstract words; explain accepted-loan selection and the origin-time information boundary. |
| 2 | Data source, integrity, target and cohort criterion | Compact population-accounting table and one maturity/label-coverage figure. Cite the rationale without attributing 99.9% to the literature. |
| 3 | Selection effects, training-only EDA and approved preprocessing | Explain term/year shifts and structural missingness. Use a concise treatment table rather than many histograms. |
| 4 | Proposed experimental methodology, limitations, next steps and references | Five candidate classifiers, discrimination/probability measures and temporal protocol; no invented model-results table. |

### Suggested narrative

1. **Problem:** Repayment risk matters, but a static accepted-loan archive creates labeling, timing and population-selection problems before modeling begins.
2. **Data and outcomes:** Establish valid loan records and a charge-off proxy, distinguish unresolved statuses, and separate post-origination evidence from predictors.
3. **Population:** Apply the chosen near-complete-label criterion and quantify what changes; do not describe the resulting distribution as proven unbiased.
4. **Development:** Present both active evaluation configurations and the reserved 60-month scope. Present reviewed training EDA and independently verified preprocessing, distinguishing fitted pipelines from transformed datasets and classifiers.
5. **Experiment proposal:** Compare at least five classifiers under consistent row assignments and training-fitted transformations; use the approved ROC-AUC selection metric, complementary metrics, three internal folds per active protocol and bounded randomized search; no models have been trained.
6. **Limitations:** Historical accepted loans, unknown outcome-availability dates, policy changes, different term coverage, incomplete field documentation and unresolved audit cases.

### Draft abstract for adaptation

This project prepares historical LendingClub accepted-loan data for research on eventual charge-off prediction using information available at origination. A record and dictionary audit supports a binary target based on full repayment and charge-off. We select origination-year and contractual-term cohorts with label coverage above 99.9%, yielding 676,302 labeled loans, of which 14.87% are charged off. We document how selection changes temporal and term composition, investigate repayment inconsistencies, and construct approved random and chronological partitions, with a reserved historical 60-month configuration. Predictor exploration and preprocessing fitting use training data only. Partition exports are verified; training-only feature analyses and decisions are reviewed, and active preprocessing is exported and verified with independent read-back checks of local fitted exports. The partial submission proposes model comparisons; it reports no predictive performance results.

### Claim checks before submission

- Give each population percentage its denominator.
- Explain that 99.9% is a project choice and coverage is not exact follow-up.
- Keep primary-borrower FICO checks distinct from secondary-applicant description corrections.
- Describe unpaid fees/interest as a hypothesis for the two unresolved cases.
- Distinguish each configuration and its training population; do not combine their findings as independent evidence.
- Label reference preprocessing approved and exported and verified, the 60-month configuration reserved, and conservative field deferrals unresolved.
- Use only verified references; add no group-contribution percentages without team evidence.

## 3. Ten-minute presentation outline

| Slide | Time | Main point | Suggested visual |
| --- | ---: | --- | --- |
| 1. Question and scope | 1:00 | Predict eventual charge-off within accepted loans | Research question and information boundary |
| 2. Source and integrity | 1:00 | Establish valid loan-level records | Compact source-to-valid-record counts |
| 3. Target construction | 1:00 | Resolved outcomes differ from current status | Target-mapping table |
| 4. Cohort availability | 1:30 | Early resolutions can distort immature cohorts | Notebook 01 label-coverage and charge-off-share plots |
| 5. Selection impact | 1:00 | The final population changes term and year composition | Retention and term-share comparison |
| 6. Training-only EDA | 1:30 | Missingness and correlations motivate review | Missingness figure and three objective findings |
| 7. Approved preprocessing | 1:00 | Independent train-fitted representations; fitted exports independently verified | Pipeline steps and fourteen-test summary |
| 8. Proposed experiments | 1:00 | Five classifiers, shared protocol, no results yet | Algorithm/metric overview |
| 9. Limitations and next decision | 1:00 | Approve scope and treatments before model fitting | Pending-decision checklist |

Total: 10:00. Use the recorded notebook figures as source material; export final presentation graphics only after choosing the content and template. Keep source citations in slide notes or small footers and avoid dense raw tables.

## 4. Related work and reproducibility material

Use [RELATED_WORK.md](RELATED_WORK.md) for verified candidate references and precise claims. Bibliographic entries are in [references.bib](references.bib). The proposed protocol is [EXPERIMENTAL_METHODOLOGY.md](../../02_baseline_modeling/EXPERIMENTAL_METHODOLOGY.md), and the [artifact registry](../../01_data_preparation/support/ARTIFACTS.md) links the local data by hash.

## 5. Researcher inputs still required

- Confirm course rubric, title, author names, affiliations and required submission format.
- Keep updated preprocessing artifact generation deferred until explicit authorization.
- Complete the approved availability/data-quality investigations and resolve exact preprocessing settings.
- Primary metric and internal-search design are approved as of December 2, 2026; defer threshold objective, definitive calibration, final refit and uncertainty to modeling. Record resource-dependent search expansions.
- Supply any required individual-contribution information from actual team work.
- Assemble and visually inspect the final four-page report and presentation; these outlines are not substitutes for that final layout check.
