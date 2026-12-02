# Approved experimental design for the modeling phase

Status: **data preparation closed for the partial delivery. Population, outer partitions, EDA, preprocessing and three-arm underwriting ablation remain approved. On December 2, 2026, the researcher approved the selection metrics, three internal folds per active protocol and initial randomized-search design below. No classifier experiments or hyperparameter searches have been run. Operating threshold, definitive calibration, final refit and uncertainty procedures remain deferred to modeling.**

## 1. Question and prediction boundary

Estimate the relative likelihood of eventual observed charge-off versus full repayment for the selected historical accepted-loan population, using information available when an individual investor evaluates the opportunity. Charge-off is the operational proxy defined in Notebook 01. This is not a reconstructed 90-day delinquency target or a fixed-horizon default probability.

The intended use is a research comparison, not an operational lending decision system. A useful ranking, well-calibrated probabilities and economically optimal investment decisions are different objectives. This phase proposes discrimination and probability-quality evaluation; investment-return optimization is outside the implemented scope.

## 2. Population and approved evaluation configurations

The unchanged study population contains 676,302 labeled loans. Notebook 02 now implements:

| Configuration | Status | Training | Validation | Test | Population |
| --- | --- | ---: | ---: | ---: | ---: |
| `stratified_random` | active | 473,411 | 101,445 | 101,446 | 676,302 |
| `chronological` | active | 230,706 | 162,570 | 283,026 | 676,302 |
| `chronological_60_month` | reserved | 20,898 | 12,250 | 22,132 | 55,280 |

The approved settings are in [`partition_config.json`](../01_data_preparation/support/partition_config.json).
The random configuration uses 70/15/15 proportions, joint `target` × `term`
stratification and seed 42; origination year is not a stratum. It evaluates unseen
loans within the historical mixture. The active chronological configuration trains
on 2007–2013, validates on 2014 and tests on 2015. All 55,280 eligible 60-month loans
are in its training set; validation and test contain exclusively 36-month loans.
It cannot establish temporal generalization for 60-month loans.

The reserved 60-month configuration trains on 2010–2012, validates on January–June
2013 and tests on July–December 2013. Only partition generation and integrity
verification are authorized for it; EDA, preprocessing and modeling are deferred.
Explicit term segmentation remains a future modeling experiment.

The configurations reuse observations and are not statistically independent. Keep
training-only EDA, fitted preprocessing, hyperparameter selection, trained models
and evaluation separate for each active configuration. Do not use held-out
observations or findings from one configuration to inform decisions in another.
Shared implementation logic is permitted. Previous exploratory exposure is
historical prior information, not prospectively untouched evidence.
Chronological evaluation remains retrospective because historical label-availability
dates are unknown; loan-ID disjointness does not imply borrower disjointness.

Notebook 03 now records reviewed training-only EDA for both active configurations.
Notebook 04 now provides approved active preprocessing exports with independent
read-back verification. Historical provisional objects remain superseded.
For each active configuration, all feature treatment, fitting, tuning and evaluation
must be independent. The modeling proposals below need adaptation to that
configuration's training data. The internal validation and search decisions below
are approved; this does not approve new feature treatments or predictive findings. Do not select boundaries
using favorable target proportions or performance.

## 3. Baselines and five candidate classifiers

Use the same row assignments and target for every candidate. Fit every preprocessing component inside each training fold. No evaluation dataset may determine imputation, scaling, clipping, category vocabularies or feature selection.

| Candidate | Purpose | Representation and review points |
| --- | --- | --- |
| `DummyClassifier(strategy="prior")` | Probability reference using training prevalence | Evaluate alongside predictive models; not counted among the five classifiers below. |
| Logistic regression | Simple regularized linear reference | Scaled numeric inputs and training-fitted encoding; inspect convergence and coefficients. |
| Decision tree | Interpretable nonlinear comparator | Restrict complexity; small leaves can produce unstable probabilities. |
| Random forest | Bagged nonlinear interactions | Bound tree count/depth/leaf size and parallelism. |
| Extra Trees | More randomized tree-ensemble comparator | Related to random forests; compare their behavior rather than treating them as independent scientific mechanisms. |
| Histogram gradient boosting | Sequential boosted-tree comparator | Requires a compatible representation; the current sparse pipeline cannot be passed directly without adaptation. |

The five named learning algorithms cover linear, single-tree, bagging/randomization and boosting approaches. They are candidates, not selected winners. Random forests and Extra Trees are related algorithmic variants. General background is provided by [Breiman (2001)](https://doi.org/10.1023/A:1010933404324), [Geurts et al. (2006)](https://doi.org/10.1007/s10994-006-6226-1) and [Friedman (2001)](https://doi.org/10.1214/aos/1013203451).

### Representation compatibility

The historical Notebook 04 prototype produced 271 sparse features on the retired 95,902-loan training population; the approved exported pipelines produce 246 random-protocol and 242
chronological-protocol features. Their training CSR array storage is 338.9 and
179.6 MiB; dense float64 equivalents are 888.5 and 426.0 MiB. These are matrix
storage estimates, not peak fitting memory or estimator working memory. Before using a dense-only estimator, estimate the total memory requirement and check available RAM; do not blindly densify the matrix. An alternative train-fitted categorical representation or numeric/native-missing pipeline may be needed. Document model-specific representations while keeping splits, outcomes and evaluation criteria constant within each configuration.

The approved pipeline excludes IDs, outcome fields, URLs and raw free text;
it derives credit-history duration and the FICO interval midpoint, removes raw
date/FICO inputs and excludes ZIP while retaining state. Median imputation,
categorical missing labels, separate unscaled missingness indicators, sparse
one-hot encoding and uncentered scaling are approved. Rare-category grouping
and clipping are disabled. The two fitted exports passed independent read-back
verification. Unresolved data questions and alternative representations remain
modeling work; no classifier experiments have been run.

### Eligibility deferrals and internal-validation limits

Not all omitted fields are demonstrated leakage or valueless predictors. Both
protocols defer `funded_amnt` because its availability at the intended investor
decision point remains unresolved. Random training additionally defers three
sparse joint fields and fourteen late-account fields. Sparse, period-dependent
support justifies a conservative baseline scope, not permanent rejection or a
claim that their incremental value is zero. Chronological training already lacks
those joint/account fields entirely. Revisit eligibility during the documented
modeling review; do not change the baseline schema silently.

The fixed exclusion schemas were selected from each outer training population.
Refitting imputation, encoding and scaling within every internal tuning fold is
mandatory, but does not make that earlier schema selection strictly fold-isolated.
The current internal evaluation must acknowledge this limitation. Numeric
missingness indicators are selected from missing values observed during fitting;
previously unseen missingness is still imputed without adding output columns.

### Approved underwriting ablation

`grade`, `sub_grade` and `int_rate` encode LendingClub's existing underwriting
assessment. They were available at origination and are legitimate predictors under
the investor-oriented scenario, so they are not target leakage in this setting.
Their inclusion can obscure how much other borrower information contributes.

During modeling, run the following ablation independently under both active protocols:

| Arm | Predictors | Purpose |
| --- | --- | --- |
| Underwriting outputs only | `grade`, `sub_grade`, `int_rate` | Reference for information in the platform's existing assessment |
| Borrower and loan characteristics | Eligible characteristics excluding underwriting outputs and their direct derivatives, including `installment` | Evaluate information beyond those outputs without reconstructing them through direct derivatives |
| All eligible predictors | Underwriting outputs plus all other approved eligible predictors | Measure the incremental value of adding borrower and loan information |

Define all derivative exclusions before fitting. Use identical row partitions and
comparable model-selection procedures within each protocol, fitting and tuning each
arm independently. Report performance differences and their uncertainty against
the underwriting-only reference using the evaluation criteria established for
modeling. These are approved comparisons, not completed experiments or evidence
of improvement. The second arm is defined by feature provenance, not statistical
independence. Do not transfer learned state or held-out findings across protocols.

## 4. Evaluation measures

Positive class is charge-off (`target = 1`). Record denominators and prevalence for every evaluated population and contractual-term stratum.

| Measure | Approved role | Interpretation |
| --- | --- | --- |
| Average precision (AP) and PR curve | Complementary positive-class retrieval assessment | Focuses on retrieval of the positive class; depends on class prevalence. Use scikit-learn AP, not an ambiguously interpolated PR area. |
| ROC-AUC | Primary selection metric; maximize mean internal-validation ROC-AUC | Ranking of positives relative to negatives; does not establish calibration or operational usefulness. |
| Credit Gini = 2 × ROC-AUC − 1 | Equivalent reporting transformation | Same ranking and information as ROC-AUC; not independent evidence or an additional selection criterion. |
| Log loss and Brier score | Probability-quality assessment | Proper scoring rules reflect multiple aspects of probabilistic performance; neither alone isolates calibration. |
| Reliability diagram | Calibration inspection | Compare predicted and observed shares with group counts; binning introduces uncertainty. |
| Precision, recall, F1 and confusion matrix | Threshold-specific description | Threshold must be chosen without the test set and tied to the research objective. |
| Accuracy | Context only | A majority-class rule can look accurate; avoid using accuracy alone for selection. |

[Saito and Rehmsmeier (2015)](https://doi.org/10.1371/journal.pone.0118432) motivate complementing ROC views with precision-recall analysis under imbalance. This does not imply that ROC-AUC is invalid or that any single metric is universally preferred. Definitions follow the official [metric documentation](https://scikit-learn.org/stable/modules/model_evaluation.html) and [AP implementation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html).

Report probability quality together with [calibration curves](https://scikit-learn.org/stable/modules/calibration.html). A lower Brier score does not by itself prove improved calibration because discrimination and outcome uncertainty also contribute.

## 5. Candidate comparison and tuning

1. Preserve the approved population, partitions and reference preprocessing. Keep unresolved field-eligibility deferrals explicit before model comparison.
2. Fit an untuned reference for each approved candidate using identical partition assignments.
3. Random protocol: use three internal folds jointly stratified by `target` and contractual `term`, with shuffling and recorded seed 42. Chronological protocol: use three expanding windows, validating in 2011, 2012 and 2013 respectively; each training window contains only earlier origination years within the outer training population. Verify class and term support in every training and validation window before executing folds. Do not alter the approved outer population to accommodate a fold.
4. Use randomized search with recorded seed 42 and up to 15 initial configurations per algorithm, ablation arm and protocol. Select by maximizing mean internal-validation ROC-AUC. The initial search may be expanded according to stability and available resources; record any expansion and its rationale. Refit every learned transformation within every fold and candidate; never reuse fitted statistics or selected hyperparameters between protocols or arms.
5. Compare internally selected candidates on their own outer validation partition using ROC-AUC, complementary AP/PR, probability quality, term-specific outcomes, complexity and resource use. Record all tried configurations, not only the best result. Outer validation is separate from internal optimization folds.
6. Freeze methodological and model-selection decisions before accessing test for final predictive assessment. Threshold selection, definitive calibration, final refit and uncertainty procedures are deferred to modeling and must be resolved and documented before test access.
7. Do not assume a final training-plus-validation refit at this checkpoint. Decide its population and calibration design during modeling; if adopted, refit preprocessing consistently and preserve the untouched test set. Record the final fit population separately.

The three stratified random folds apply only to the random protocol; they must not replace the three chronological windows. Avoid repeatedly evaluating the test set. Internal folds have the same unknown-label-availability limitation as the outer split.

### Parameters worth investigating after approval

- Logistic regression: regularization strength; unweighted versus justified class weighting.
- Decision tree: depth, leaf support and pruning strength.
- Random forest / Extra Trees: leaf support, feature subsampling, bounded depth and tree count.
- Histogram gradient boosting: learning rate, leaf complexity, regularization and iteration cap, with chronological stopping rather than an unexamined random internal split.

These are investigation dimensions, not completed experiments or selected settings.

## 6. Imbalance, thresholds and calibration

Begin with original training prevalence. Compare class weighting only if the approved objective warrants it, and assess probability quality afterward. Resampling, if investigated, must occur inside the training portion of each fold. Synthetic resampling of encoded categories requires additional justification and is not a default.

A 0.5 threshold may be reported as a reference but is not assumed optimal. The project has no verified cost matrix, acceptance-capacity target or loss-given-default model. Do not invent an economic threshold. A proposed recall/precision operating objective requires researcher input.

If calibration is needed, obtain calibration predictions from chronological held-out portions of training or an explicitly reserved calibration population. Do not fit a calibration model on the same predictions used to claim out-of-sample calibration. Preserve separation between tuning, calibration and final assessment.

## 7. Uncertainty, robustness and interpretation

- Report term-specific performance alongside aggregate metrics because term composition changed during population selection.
- Examine performance by evaluation month descriptively, with sample sizes; the active chronological test covers 2015 only, while random evaluation mixes historical origination periods.
- For later confidence intervals, state whether loan independence is assumed. Borrower IDs are unavailable and loans may be dependent. Time-block uncertainty estimates would have very few evaluation months; do not overstate precision.
- Use training-based coefficient or fitted-model interpretation only after the protocol is approved. Holdout feature-target exploration must not guide feature selection.
- Sensitivity to coverage thresholds, policy-exception inclusion and the two unresolved audit cases is a proposed extension; do not silently redefine the primary population.

## 8. Reproducibility and resource controls

Record source/configuration hashes, partition manifest, package versions, random seeds, fold boundaries, feature names, class/term counts, runtime, peak memory and failures. Keep raw inputs unchanged and preserve negative or inconclusive results. Assign experiment identifiers only when actual experiments are configured and recorded.

Use at most two compute threads initially, one fit at a time, bounded estimator sizes and an explicit wall-time budget. Leave sufficient RAM for the desktop. No expensive classifier fitting or hyperparameter search has been started in this session.

## 9. Approval checklist

- [ ] Intended prediction time and retained feature availability.
- [x] Outer partitions: active stratified random and chronological configurations; reserved 60-month chronological configuration. See Notebook 02.
- [x] Notebook 03 EDA decisions, initial exclusions and required investigations.
- [x] Three-arm underwriting ablation under both active protocols.
- [x] Reference preprocessing and approved date/FICO/geography changes, exported and independently verified for both active protocols.
- [x] ROC-AUC primary; equivalent credit Gini; complementary AP/PR and probability-quality measures (approved December 2, 2026).
- [ ] Operating-threshold objective (deferred to modeling).
- [x] Three joint-stratified random folds; three chronological windows validating in 2011/2012/2013; seed 42; up to 15 initial configurations per algorithm/arm/protocol. Verify chronological support before execution.
- [ ] Final refit procedure (deferred to modeling).
- [ ] Calibration and uncertainty plan.

The implementation checks and artifact exports completed so far do not substitute for these research decisions.
