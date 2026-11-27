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

# Notebook Writing and Formatting

When asked to write, revise or reformat notebooks, follow these rules. Use
`01_initial_eda.ipynb` and `03_training_population_eda.ipynb` in
`01_data_preparation/` as style references. Preserve explicit user preferences
over mechanical consistency with older cells.

## 1. Research tone and reasoning

- Write in English, in the voice of novice researchers conducting careful,
  exploratory work. Be clear, modest and precise without sounding informal,
  excessively polished or more certain than the evidence allows.
- Use short, understandable sentences and familiar technical language. Explain
  specialized terms when they are needed. Use "we" when it reads naturally.
- Understand the purpose of an analysis before adding it. Each analytical
  operation must answer a question or provide meaningful evidence.
- Separate observed facts, interpretations, unresolved questions and decisions.
  Approval of an interpretation does not turn a hypothesis into a proven cause.
- Report relevant counts, denominators, units, time coverage and missing-value
  treatment. Distinguish descriptive associations from causal effects and
  demonstrated predictive performance.
- Do not invent findings, methodological choices or completed work. Challenge
  questionable methodology and leave new research decisions to the researcher.
- Follow the methodological sequence from top to bottom. Introductions explain
  the purpose using information already established; they must not present
  findings from later cells as prior knowledge.

## 2. Markdown and cell organization

- Use one notebook title (`# ...`), numbered sections (`## 01. ...`) and numbered
  subsections (`### 3.1. ...`) consistent with the notebook's existing hierarchy.
- Open each analytical subsection with a short statement of its question or
  purpose. Keep the subsection's code cells together.
- Do not insert explanatory Markdown between the code cells of a subsection.
  Put brief implementation explanations in code comments instead.
- After the code, place **Observations** and **Decisions** in separate Markdown
  cells, in that order. Keep each label bold: `**Observations:**` and
  `**Decisions:**`. Do not combine both in one cell.
- In analytical subsections, use atomic bullet points: one finding,
  interpretation or action per bullet. Avoid paragraph-sized bullets that bundle
  several unrelated claims.
- Leave a blank line after each label and before its list so Markdown renders
  correctly. Use backticks for column names, variables and paths.
- Final findings and handoff sections use concise, connected paragraphs, with
  Observations and Decisions still in separate cells. Notebook 03 section 05 is
  the reference for this summary format; do not turn it back into a long list.
- Use tables for genuinely useful comparisons and mappings. Avoid oversized
  tables, excessive emphasis, repeated caveats and duplicated summaries.

## 3. Observations, interpretations and decisions

- Observations state what the displayed or saved evidence supports. Place each
  finding near its first supporting output rather than repeating it throughout
  the notebook.
- Before review, identify tentative interpretations as preliminary and label
  proposed choices `**Recommended decisions (pending researcher review):**`.
  Never imply that an unreviewed proposal is an adopted policy.
- Once approved, integrate interpretations into Observations and label the
  decision cell simply `**Decisions:**`. Do not add `(approved)` to that heading.
- Write approved decisions as direct actions: "Retain", "Exclude", "Verify",
  "Evaluate" or "Defer". Remove recommendation language such as "we could",
  "consider" or "it may be useful" when the action has been agreed.
- Preserve the scope of approval. An approved investigation becomes a concrete
  follow-up action, not an invented result or an arbitrarily selected treatment.
  For example, "Verify the field's availability before inclusion" does not mean
  its availability has been established.
- Distinguish an approved policy from its implementation. Recording an exclusion
  decision does not mean the column has already been removed or a pipeline fitted.
- Keep review/execution status accurate and concise. Remove stale pending-review
  language after approval without suggesting that unresolved data questions are
  resolved. Implement only the work actually requested.

## 4. Code formatting and Pandas style

- Prefer simple, idiomatic Pandas and readable Python over cleverness or a
  generalized analysis framework.
- Keep imports, paths, display settings, seeds and shared helpers in section 02.
  Use repository-relative paths through `pathlib.Path`.
- Use descriptive `snake_case` names and uppercase names for configuration
  constants. Name objects by their analytical role rather than vague abbreviations.
- Prefer single-quoted strings, four-space indentation and ordinary spacing
  around operators and after commas. Wrap long calls with parentheses and
  sensible line breaks; avoid dense one-line expressions.
- Prefer direct column access, boolean indexing and standard operations such as
  `groupby`, `agg`, `value_counts`, `isna` and `describe`. Avoid `.loc[]` in favor
  of readable boolean selection and explicit column lists.
- Prefer vectorized operations over row-wise `apply` or Python row loops when the
  vectorized version remains easy to understand.
- Avoid unnecessary intermediate variables, repeated calculations, full-DataFrame
  copies and conversions. Keep a named intermediate when it clarifies an
  analytical concept, is reused or prevents repeated expensive work.
- Use small functions only for meaningful repeated logic or a clear readability
  benefit. Keep analytical steps visible; do not hide an entire investigation in
  one large function or introduce classes for routine notebook work.
- Keep large-data operations memory-conscious. Read only needed columns, stream
  large exports when appropriate and release one training dataset before loading
  another. Do not sacrifice readability or numerical precision merely to optimize.
- Use assertions for consequential integrity checks, not speculative defensive
  infrastructure. Reformatting is not a reason to add tests that mirror code.

## 5. Comments and analytical outputs

- Comments explain purpose, methodological constraints, non-obvious choices or
  important resource implications. Do not narrate obvious syntax line by line.
- Use short comments immediately above the relevant operation. Keep research
  interpretation and decisions in Markdown, not in long comment blocks.
- Give shared helpers short, useful docstrings. Avoid excessive boilerplate or
  redundant parameter documentation for straightforward notebook helpers.
- Make each analytical cell produce useful evidence through a table, a plot, a
  focused printed result or a saved summary. Avoid displaying huge raw datasets.
- Use unique, nonmissing examples when inspecting field meanings. Make truncation
  and sampling explicit; use local display options when full text is necessary.
- Give plots descriptive titles, labeled axes, units and legible text. Explain
  display-only trimming or sampled calculations; do not imply that plotting limits
  changed the underlying data.
- Learn data-dependent treatments from the relevant training population only.
  Keep configuration-specific evidence and fitted state separate, and respect
  held-out and reserved-analysis boundaries.

## 6. Scope and execution when editing

- Reformatting must preserve calculations, population definitions, labels,
  partition assignments and approved methodological choices unless the user
  explicitly requests a substantive change.
- Preserve code, execution counts and saved outputs when editing only Markdown.
  Do not present stale outputs as results of changed analytical code.
- Do not execute notebook cells or exports unless explicitly requested.
  Permission to execute is not an instruction to execute, and a formatting request
  does not authorize running the notebook or uncommenting save lines.
- Do not apply newly documented decisions to data or downstream notebooks unless
  that implementation is part of the requested task.
- Keep one-off editing, inspection and verification scripts and notes under
  ignored `tmp/`. Maintained project code belongs in the existing project structure.
- Review the diff and use lightweight structural or syntax checks appropriate to
  the edit. Preserve unrelated user changes. Do not commit or push without the
  required authorization under the Git rules above.
