# Related work: verified candidates and research questions

These are source-backed candidates for a focused literature section, not a completed systematic review. Titles, authors, dates and identifiers were checked against publisher/authoritative pages on November 27, 2026. Statements below are limited to the inspected material; broader claims require further reading.

## 1. Research questions for the review

- How do studies avoid selecting only early resolutions from immature loan cohorts?
- How do they distinguish charge-off/default, delinquency and early repayment?
- What information was available at the actual investment decision time?
- How do temporal validation, term composition and policy changes limit generalization?
- Do ranking quality and probability calibration support the same model choice?
- What assumptions are needed before predictive scores support investment-return decisions?

## 2. Verified source map

| Source | What it supports | What it does not establish for this project |
| --- | --- | --- |
| Cohen et al. (2018), *Data-Driven Investment Strategies for Peer-to-Peer Lending: A Case Study for Teaching Data Science* | Discusses leakage and how selecting resolved loans changes the represented origination dates and durations; see Part II, question 3. | Does not prescribe our 99.9% coverage threshold or validate the chosen partitions. |
| Li et al. (2023), *The profitability of online loans: A competing risks analysis on default and prepayment* | Models default and prepayment as competing events and considers term-specific timing. | Does not make a binary snapshot target equivalent to survival analysis or endorse our filtering rule. |
| Saito and Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets* | Motivates precision-recall analysis when positive examples are less prevalent. | Does not establish one universally best metric or a business operating threshold. |
| Breiman (2001), *Random Forests* | Provides the methodological basis for randomized tree ensembles. | Does not establish performance on this population. |
| Geurts, Ernst and Wehenkel (2006), *Extremely randomized trees* | Introduces additional randomization of tree split choices. | Does not guarantee superiority over random forests or other models. |
| Friedman (2001), *Greedy function approximation: A gradient boosting machine* | Gives the gradient-boosting foundation. | Does not directly validate the current histogram implementation or its preprocessing settings. |

## 3. Primary links and bibliographic details

1. M. C. Cohen, C. D. Guetta, K. Jiao and F. Provost. Big Data, 6(3), 191-213, 2018. [DOI 10.1089/big.2018.0092](https://doi.org/10.1089/big.2018.0092).
2. Z. Li, A. Li, A. Bellotti and X. Yao. European Journal of Operational Research, 306(2), 968-985, 2023. [DOI 10.1016/j.ejor.2022.08.013](https://doi.org/10.1016/j.ejor.2022.08.013). Online availability in 2022 and the 2023 journal issue should not be confused.
3. T. Saito and M. Rehmsmeier. PLOS ONE, 10(3), e0118432, 2015. [Publisher article](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432).
4. L. Breiman. Machine Learning, 45, 5-32, 2001. [DOI 10.1023/A:1010933404324](https://doi.org/10.1023/A:1010933404324).
5. P. Geurts, D. Ernst and L. Wehenkel. Machine Learning, 63, 3-42, 2006. [DOI 10.1007/s10994-006-6226-1](https://doi.org/10.1007/s10994-006-6226-1).
6. J. H. Friedman. The Annals of Statistics, 29(5), 1189-1232, 2001. [DOI 10.1214/aos/1013203451](https://doi.org/10.1214/aos/1013203451).

## 4. Supporting documentation

- [LendingClub September 2010 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1409970/000095012310105612/c07844e10vq.htm): historical context for credit-policy distinctions. It does not define every CSV label.
- [scikit-learn evaluation guide](https://scikit-learn.org/stable/modules/model_evaluation.html), [average precision](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html), and [calibration guide](https://scikit-learn.org/stable/modules/calibration.html): implementation definitions and interpretive caveats, including that proper scoring rules do not isolate calibration alone.
- [scikit-learn leakage-prevention guidance](https://scikit-learn.org/stable/common_pitfalls.html): fit transformations on training data within the evaluation procedure.
- [IEEE Author Center templates](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/): manuscript preparation. Course-specific page and assessment requirements must still be confirmed.

## 5. Suggested writing approach

Use a short synthesis organized around population definition, leakage, competing outcomes and evaluation. Distinguish borrowed methodological rationale from this project's own operational choices. Cite algorithm foundations briefly; the partial report's main contribution is a transparent preparation and proposed comparison protocol, not a claimed new algorithm.

Further reading should investigate point-in-time feature availability, delayed outcome labels and realistic retrospective evaluation. No additional unverified candidate titles or references have been inserted.
