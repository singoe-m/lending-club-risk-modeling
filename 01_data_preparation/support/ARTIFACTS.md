# Local artifact registry

Generated files remain outside Git. Hashes below identify the verified local exports.

## Source study population

- File: `00_data/processed/credit_compass_study.csv.gz`.
- Shape: 676,302 loans × 109 columns.
- SHA-256: `c847415b6a58f2357603aec5fce06ba3bfb2012ac67469cbfaff79b6522de335`.
- Definition: Notebook 01; approved year × term label coverage >99.9%, followed by removal of remaining missing labels. Unchanged.

## Approved evaluation configurations

Settings: [`partition_config.json`](partition_config.json). The random and full-population
chronological configurations are active; the 60-month configuration is reserved.
Notebook 02 passed fresh-kernel execution and read-back verification of all nine
partition files and three manifests. Both active configurations use the entire
study population, with no future pool. The reserved configuration uses all 55,280
eligible 60-month loans. See [data documentation](../../00_data/README.md) for bounds,
independence restrictions and term-specific limitations.

| Configuration | Status | Training | Validation | Test | Population |
| --- | --- | ---: | ---: | ---: | ---: |
| `stratified_random` | active | 473,411 | 101,445 | 101,446 | 676,302 |
| `chronological` | active | 230,706 | 162,570 | 283,026 | 676,302 |
| `chronological_60_month` | reserved | 20,898 | 12,250 | 22,132 | 55,280 |

| Artifact relative to `00_data/processed/partitions/` | Rows | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `stratified_random/train.csv.gz` | 473,411 | 59,003,310 | `9f4d8e43e3cc75ac3a706ff3ebb058bcac6287c2c5efe76f3e26645fd6df6cef` |
| `stratified_random/validation.csv.gz` | 101,445 | 12,674,293 | `51fc2500a90dc6d9d53dd17587e1547b00483e63c530e8c45b4a6ea95705eabe` |
| `stratified_random/test.csv.gz` | 101,446 | 12,682,315 | `c863b13d59227dfa46641b021c3248c01b76b6cd5302a5d39ff97f9bcd190ef4` |
| `stratified_random/partition_manifest.csv.gz` | 676,302 | 3,176,052 | `012312ca8ae543e57612706a9977b1c52635a76a7b0e7b49bcdefa4f4d981221` |
| `chronological/train.csv.gz` | 230,706 | 27,134,319 | `594bb38c90270aaf7febd79ba38c308b1562ea603d58e281e68433b0c2b12fd5` |
| `chronological/validation.csv.gz` | 162,570 | 20,775,417 | `4752469c5fd598d24d59a275c607e4712475f4a5ef97a95ef8d584349b71ab50` |
| `chronological/test.csv.gz` | 283,026 | 36,370,105 | `8093060264cf476b55e911f019a37e1ba33f872e6a489ab874ece78680b1b230` |
| `chronological/partition_manifest.csv.gz` | 676,302 | 2,856,520 | `e1d265f74d23f1b2a5f7ec42b379fff853245213f02067dca80c61031b41bea1` |
| `chronological_60_month/train.csv.gz` | 20,898 | 1,888,243 | `aa77ebeecb01157e0ee17edcd943894c6068721e1ee5f25ed9a1ce01b4209ec4` |
| `chronological_60_month/validation.csv.gz` | 12,250 | 1,669,006 | `6f11f921d10b1851c2c53deb9b2ed719780cc0cef03c1ef95ecb473ff1f4cda8` |
| `chronological_60_month/test.csv.gz` | 22,132 | 2,974,455 | `3d4c97fe8d616c1713e93dbaf573922219fa8374ebc6753be63bb538fc7578c8` |
| `chronological_60_month/partition_manifest.csv.gz` | 55,280 | 236,418 | `a9b9145b0af411ee85138614e57d15a6290aec4d5f38f435e4a04b635f759a39` |


Each configuration's `partition_report.json` records approved settings, source and
configuration hashes, package versions, partition summaries and the hashes above.
Exports use stable source row order and fixed gzip timestamps. Each report links
to the same unchanged source; results across configurations are not independent.

## Retired provisional partition artifacts

The previous four partition CSVs, manifest and report have been removed at the
researcher's request. Previous hashes and counts remain in Git history and the
research log; a report snapshot is retained under ignored `tmp/`. The old
95,902 / 53,374 / 81,430 / 445,596 design is superseded and must not be used.

## Historical preprocessing: not valid for the active configurations

The following record describes only the retired provisional training population.
The local fitted object and EDA summaries are retained for traceability, not reused.
Notebook 03 records reviewed active training EDA. Notebook 04 has now exported
and independently verified approved pipelines for both active configurations. The historical source hashes below identify the earlier versions
used for this object, not the current files at the linked source paths.


- Retired source (deleted): `00_data/processed/provisional/partitions/train.csv.gz`, SHA-256 `05b43c41195031c423599e7f2d90a5b8a59d80b09602f6158c0079f5ed879600`.
- Historical implementation version (current source has changed): [`preprocessing.py`](preprocessing.py), SHA-256 `792e9f3b32fe8bd9863872fb01ca1f2e6bc8f987a91ebb303037a95a227a8f97`.
- Historical configuration version (current source has changed): [`preprocessing_config.json`](preprocessing_config.json), SHA-256 `c36ec955bbb2c5a7a9342d7f40c422ff86972903ba704ed40ba19661d0d64d04`.
- Historical local fitted object: `00_data/processed/provisional/preprocessing/preprocessor.joblib`, SHA-256 `d22b037094467ab72d26ef31cc809635a3b13059c9bc7f87b8aa6de9257efe88`.
- Fit population: 95,902 training loans; 107 raw candidate predictors; 271 sparse transformed features.
- Nine integrity tests and reload equivalence pass. No classifier has been trained.
- Treatment status: **provisional; researcher approval pending**. The fitted object is not an approved model or a finalized feature policy.


## Reviewed active training EDA artifacts

Notebook 03 completed 37 code cells on the two active training artifacts only.
Findings and decisions are reviewed. Ten summary CSVs and one report per
configuration are local under `00_data/processed/training_eda/`; no transformed
modeling dataset or fitted object is produced. Report hashes below include the
subsequent approved `feature_treatments_selected: true` metadata update.

| EDA report relative to `00_data/processed/training_eda/` | Training loans | Entirely missing fields | SHA-256 |
| --- | ---: | ---: | --- |
| `stratified_random/eda_report.json` | 473,411 | 12 | `ea892b0158888df6c52df30060ac20f1fd87058b0f563396a89f0bf3512bec82` |
| `chronological/eda_report.json` | 230,706 | 29 | `a477647eba1bcd308afa501bdc29c5d94fe13b2f11c5f75ec6c08b86874e6069` |

Each report's `source_sha256` matches its registered active training CSV above.
The EDA flag records selection approval only: its artifacts remain descriptive
summaries, not transformed predictors. Notebook 04 applies the reviewed schemas
in its separately fitted and verified active preprocessing exports. Notebook 03 documents the detailed decisions,
including required follow-up checks. Underwriting outputs remain eligible and
their three-arm ablation is approved for modeling, not executed. No EDA artifacts
exist for the reserved configuration.

## Approved active preprocessing exports

Notebook 04 completed a fresh-kernel run and exported fitted pipelines and audit
metadata for both active configurations. All 14 regression tests passed. Random
training has 473,411 rows and 246 transformed features; chronological training has
230,706 rows and 242 features. Each pipeline has 53 numerical missingness flags.
All training rows passed finite-value checks before export. Independent read-back
checks verify source/configuration/implementation/EDA hashes, feature schemas and
settings, 1,000 transformed training rows per protocol, missing/unseen probes and
unchanged fitted statistics. No transformed dataset or classifier was exported.

| Artifact relative to `00_data/processed/preprocessing/` | Bytes | SHA-256 |
| --- | ---: | --- |
| `stratified_random/exclusion_review.csv` | 2,834 | `73a81e18b253981a45fcff5c536bb9cec95228c2e5684fa64071a296ac858588` |
| `stratified_random/feature_names.csv` | 7,804 | `6fa21ae48f6aee603e0d03d4e7d92a996cbe6acbae6a803cb29110eb2b05de32` |
| `stratified_random/preprocessing_report.json` | 3,079 | `1182956b964489ac845d3f1cb8bb800e69825ece5011cd8e4c92fc7b22f79634` |
| `stratified_random/preprocessor.joblib` | 17,405 | `4b58486ab9db332cb1928cb7961cbb09554d8cb0665cd9625a26da221e77f7fd` |
| `chronological/exclusion_review.csv` | 2,594 | `2bad885d9591d0c96ce08684277ab1f332825afccfaf8af79c79bc78fdad4b6e` |
| `chronological/feature_names.csv` | 7,660 | `dcf44f7d599b075b0ba4c7b623771cbcb522a8e8efb9dc452fff951cd7a029a6` |
| `chronological/preprocessing_report.json` | 3,097 | `4458642282ff95adee1356591990700c2fdfdb9b076f9edae7088f420b4b7aed` |
| `chronological/preprocessor.joblib` | 17,074 | `5471bd5fd62e0a0704e0fc89e01d3056effe1e8adae2161707d2123efcf13335` |

The eight prior active files did not match the approved feature definitions and
were backed up under ignored `tmp/` before replacement. The 45 earlier study,
partition, EDA and provisional artifacts remain unchanged. See the data README
for the mismatch record and verification scope. Export code is enabled; internal
tuning must still fit new pipelines within each fold. No reserved analysis ran.

## Change rules

Changes to source data, population, target or assignments require regenerating
affected artifacts and revising provenance. Each active configuration must have
its own training-only EDA and fitted pipeline; share code, never learned state or
held-out findings. The reserved configuration requires explicit activation before
EDA, preprocessing or modeling. Do not silently overwrite historical research results.
