# Lending Club Credit Risk Modeling

An exploratory machine learning research project on credit default prediction, using historical Lending Club loan data as its initial empirical setting.

> **Project status:** Planning and initialization. Data preparation, model training, experimentation, and evaluation have not yet been completed. The methodology and research directions below describe intended work, not established findings.

## Overview

Credit risk assessment involves estimating the likelihood that a borrower will fail to meet their repayment obligations. Machine learning offers a way to investigate how borrower, loan, and credit history characteristics can be used to estimate that risk.

This project aims to develop and evaluate models for binary credit default prediction, with an emphasis on predictive discrimination, calibration, temporal generalization, stability, and interpretability. Rather than pursuing a single performance metric, the research will examine the trade-offs between these properties and their implications for credit risk decision-making.

The project begins as an applied machine learning course project and is intended to evolve into a broader research investigation. Any scientific contribution or publication objective will be refined in response to the evidence obtained during experimentation.

## Research objectives

- Establish a reproducible data preparation and evaluation methodology for credit default prediction.
- Investigate the distribution, quality, and predictive relevance of historical lending data.
- Compare at least five machine learning algorithms under a consistent experimental protocol.
- Examine the effects of preprocessing, feature engineering, class imbalance, and hyperparameter optimization where relevant.
- Assess model discrimination, calibration, temporal generalization, and stability.
- Investigate model explainability, limitations, and potential implications for credit risk management.
- Explore deep learning approaches if the initial findings motivate a meaningful research question.

## Dataset

The initial data source is the [Lending Club Loan Data dataset](https://www.kaggle.com/datasets/wordsforthewise/lending-club), which includes historical records of accepted and rejected loan applications.

The initial investigation will focus on accepted loans with observable repayment outcomes, using `accepted_2007_to_2018Q4.csv.gz`. The rejected applications dataset is outside the initial scope because repayment outcomes are not observed for rejected applicants.

The precise target definition, eligible loan statuses, observation window, cohort inclusion criteria, and feature availability will be established during data preparation. In particular, the investigation will distinguish information available at the intended prediction time from information recorded after loan origination to mitigate target leakage.

The accepted-loan population is subject to selection effects from historical lending decisions. Results on this population will not automatically generalize to all loan applicants.

The accepted and rejected loan archives are available locally in `00_data/raw/`. Their source, verified SHA-256 checksums, and verification instructions are documented in the [data README](00_data/README.md). The download date and Kaggle dataset version have not been recorded.

The local `00_data/data_dictionary.csv` is an incomplete reference for field definitions. Coverage must be checked against the actual dataset columns during data preparation; missing definitions and prediction-time availability remain to be verified.

Raw data will be preserved unchanged and kept outside Git. Dataset versions and transformations will be documented as they are established.

## Research methodology

The following is an initial research plan. Specific methods and experimental choices will be justified, documented, and revised as evidence becomes available.

### 1. Data preparation

- Review dataset provenance, schema, and available documentation.
- Define the binary target and eligible observation population.
- Conduct exploratory data analysis, including class distributions, missingness, outliers, and temporal patterns.
- Identify potential leakage, inconsistent records, and features unavailable at prediction time.
- Establish training, validation, and test partitions, considering chronological splits and outcome maturity.
- Define reproducible preprocessing procedures, fitting data-dependent transformations exclusively on the appropriate training data.

### 2. Baseline modeling

- Establish a simple reference model and compare at least five machine learning algorithms.
- Select evaluation metrics and model comparison criteria before experimentation.
- Evaluate candidate models under consistent data partitions and validation conditions.
- Investigate appropriate approaches to class imbalance and hyperparameter selection.
- Identify promising candidates for further investigation based on documented evidence.

### 3. Iterative investigation

Subsequent phases will be defined by the findings of earlier experiments. Potential directions include feature engineering, model optimization, probability calibration, temporal robustness, model explainability, error analysis, and deep learning.

These are candidate research directions, not commitments to particular techniques or claims of novelty. Each extension should address a clear research question and provide sufficient value relative to its experimental cost.

### 4. Evaluation and interpretation

Candidate evaluation measures include ROC-AUC (and its corresponding Gini coefficient), precision-recall metrics, probability calibration measures, and threshold-dependent classification metrics. Population Stability Index (PSI) may be considered for monitoring distribution shifts alongside direct measures of predictive performance over time.

Final metric selection, thresholds, validation procedures, and comparison criteria will be established before the corresponding experiments. The held-out test set will be reserved for final assessment rather than model selection or iterative tuning.

Results will be interpreted in the context of the available data, selection bias, potential temporal shifts, and the limitations of historical lending outcomes as a proxy for future credit risk. The project is a research investigation, not a production credit decisioning system.

## Repository architecture

The repository follows a phase-oriented structure. Each research phase may contain its own notebooks, scripts, configurations, results, and documentation as needed.

```text
lending-club-risk-modeling/
├── 00_data/
│   ├── raw/                    # Immutable source datasets (not tracked in Git)
│   └── processed/              # Derived datasets and partitions
├── 01_data_preparation/        # Data audit, EDA, and preprocessing
├── 02_baseline_modeling/        # Initial model comparison and experimentation
├── 99_deliverables/             # Consolidated academic and research outputs
├── AGENTS.md                    # Repository-specific agent instructions
├── README.md                    # Project overview and navigation
├── RESEARCH_LOG.md              # Research decisions and experimental history
├── requirements.txt            # Python dependencies
└── .gitignore                   # Version control exclusions
```

This is the initialized repository layout. Additional phases and supporting infrastructure will be introduced only when justified by the investigation. The numbering expresses the progression of the research, not a requirement that experimentation be strictly linear.

## Reproducibility and research practices

The project will follow these principles:

- **Data integrity:** preserve original data and make derived datasets traceable to their source and transformation procedures.
- **Experimental traceability:** associate meaningful experiments with identifiable hypotheses, configurations, dataset versions, and code revisions.
- **Leakage prevention:** respect the prediction-time information boundary and isolate held-out evaluation data.
- **Comparable evaluation:** use consistent experimental conditions and document changes that invalidate comparisons with previous results.
- **Scientific integrity:** distinguish hypotheses, observations, interpretations, and conclusions; retain relevant negative and inconclusive findings.
- **Incremental architecture:** introduce complexity only when it serves an identified research need.

Python is the intended primary programming language, with Jupyter notebooks used for exploration and documentation. Environment setup and reproduction instructions will be added as the implementation becomes available.

Git history will follow Conventional Commits with research-specific extensions. Repository-wide agent guidance will be maintained in `AGENTS.md`; the research log will complement Git history with methodological context and experimental findings.

## Academic deliverables

The initial academic milestone is a partial course submission covering the business problem, related literature, dataset description, exploratory analysis, preprocessing, and proposed experimental methodology. The submission does not require completed model experiments.

A subsequent course submission will include experimental results, model comparison, evaluation, discussion, and conclusions. Course-specific formatting requirements will be addressed through consolidated artifacts in `99_deliverables/`, without constraining the architecture of the underlying research.

Further research beyond the course requirements may investigate additional questions or methods, depending on the evidence and feasibility of the work.

## Project status

| Phase | Status |
| --- | --- |
| Research planning and repository architecture | In progress |
| Dataset acquisition and preparation | Raw archives available locally; preparation not started |
| Baseline modeling | Not started |
| Iterative research and advanced experiments | Not started |
| Model evaluation and interpretation | Not started |
| Academic deliverables | Not started |

No experimental results, performance claims, or scientific contributions are asserted at this stage.
