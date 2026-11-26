# Git Commit Convention

## 1. General principles

This repository is a scientific research project. Git history must reflect both the technical implementation and the evolution of the research.

Follow Conventional Commits with the research-specific extensions defined below.

- Write all commit messages in English.
- Make atomic, logically cohesive commits.
- Separate unrelated changes into independent commits.
- Use concise, imperative descriptions.
- Preserve research reproducibility and traceability.
- Do not fabricate hypotheses, experimental results, metrics, or conclusions.
- Do not commit raw datasets, credentials, caches, or unnecessarily large generated artifacts.

## 2. Commit format

```text
type(scope): description

[optional body]

[optional footer]
```

The scope is optional when a change affects the entire repository.

Use lowercase types and scopes. Do not end the description with a period. Prefer descriptions under 72 characters.

## 3. Standard commit types

| Type | Purpose | Example |
|---|---|---|
| feat | Introduce functionality | `feat(preprocessing): implement missing value imputation` |
| fix | Correct an error | `fix(validation): prevent target leakage` |
| refactor | Restructure code without changing behavior | `refactor(eda): extract visualization utilities` |
| docs | Update documentation | `docs: describe repository architecture` |
| test | Add or modify tests | `test(data): validate partition integrity` |
| perf | Improve computational efficiency | `perf(training): reduce memory consumption` |
| chore | Perform repository maintenance | `chore: initialize project structure` |
| build | Modify dependencies or environment | `build: add scikit-learn dependency` |
| style | Modify formatting without changing behavior | `style(eda): format notebook code` |
| ci | Modify continuous integration | `ci: configure automated validation` |

## 4. Research-specific commit types

These are repository-specific extensions to Conventional Commits.

| Type | Purpose | Example |
|---|---|---|
| data | Register, modify, or version datasets | `data: register Lending Club dataset source` |
| analysis | Conduct exploratory or analytical work | `analysis(eda): investigate missingness patterns` |
| research | Establish hypotheses or methodological decisions | `research(validation): define temporal split strategy` |
| exp | Implement, configure, or conduct an experiment | `exp(baseline): evaluate logistic regression` |
| results | Record experimental outcomes and findings | `results(baseline): record cross-validation metrics` |

### Semantic distinctions

- Use `perf` for computational performance, not predictive performance.
- Use `feat` for reusable functionality and `exp` for hypothesis-driven experimental work.
- Use `analysis` for analytical investigations and `research` for methodological decisions.
- Use `results` when recording actual experimental outcomes.
- Use `data` for dataset provenance, versions, definitions, and generated partitions.
- Use `docs` for documentation changes that do not introduce substantive research decisions.

## 5. Scopes

Prefer meaningful research components over individual filenames.

Common scopes:

```text
data
target
eda
preprocessing
features
validation
baseline
training
evaluation
optimization
explainability
research
deliverables
environment
```

Additional scopes may be introduced when justified by the evolution of the research.

## 6. Scientific traceability

For significant research or experimental commits, include a descriptive body when relevant.

Example:

```text
exp(baseline): evaluate class weighting in logistic regression

Hypothesis:
Class weighting improves minority-class recall.

Method:
Compare weighted and unweighted logistic regression
using identical temporal validation splits.

Experiment-ID: EXP-001
Dataset-Version: v0.1.0
```

Include experiment identifiers, dataset versions, hypotheses, configurations, and methodological context only when they exist and have been verified.

Git history complements the research log and experimental artifacts; it does not replace them.

## 7. Breaking changes

Use `!` and a `BREAKING CHANGE` footer when a modification invalidates downstream assumptions, changes established interfaces, or compromises comparability with previous experiments.

Example:

```text
data(target)!: redefine default classification

BREAKING CHANGE: Previous experimental results are
not comparable under the new target definition.
```

Examples of potentially breaking research changes include:

- Redefining the target variable.
- Changing dataset inclusion criteria.
- Modifying established evaluation partitions.
- Changing the computation of a previously reported metric.
- Invalidating previously generated experimental artifacts.

Do not silently overwrite or discard historical results.

## 8. Commit workflow

Before committing:

1. Inspect the working tree and relevant diffs.
2. Identify logically independent changes.
3. Review the affected files for unintended modifications.
4. Run relevant lightweight validation checks.
5. Select the appropriate commit type and scope.
6. Stage only files belonging to the intended change.
7. Create the commit.
8. Verify the resulting commit and working tree status.

When authorized to commit, perform the complete workflow rather than merely suggesting a commit message.

Never commit unrelated user changes, amend existing commits, rewrite history, force-push, or push to a remote repository without explicit authorization.

## 9. Example research progression

```text
chore: initialize research repository
docs: define research objectives and architecture
build: initialize Python environment
data: register Lending Club dataset source
analysis(eda): audit dataset structure and quality
analysis(eda): investigate target distribution
research(target): formalize binary target definition
feat(preprocessing): implement data cleaning pipeline
research(validation): establish evaluation protocol
data(validation): generate temporal partitions
test(data): validate partition integrity
research(baseline): define model comparison methodology
exp(baseline): evaluate candidate classifiers
results(baseline): record comparative model performance
research(baseline): select candidates for further investigation
docs(deliverables): draft partial course report
```

## 10. Guiding principle

One commit, one meaningful change.

Prioritize scientific integrity, clarity, reproducibility, and research velocity. Avoid unnecessary administrative overhead and premature engineering.