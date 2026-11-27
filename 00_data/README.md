# Data Provenance and Local Artifacts

## Source

The source is [All Lending Club loan data](https://www.kaggle.com/datasets/wordsforthewise/lending-club),
published on Kaggle by `wordsforthewise`.

| Local file | Contents | Project scope |
| --- | --- | --- |
| `accepted_2007_to_2018Q4.csv.gz` | Historical accepted loan records | Source of the verified initial study population |
| `rejected_2007_to_2018Q4.csv.gz` | Historical rejected application records | Outside the initial modeling scope because repayment outcomes are not observed |

The download date and Kaggle dataset version have not been recorded. The checksums
below identify the local compressed files; they are not publisher-provided checksums.
Preserve these source files unchanged and keep them outside Git.

## Data Dictionary

The original local reference is `data_dictionary.tsv`, a headerless TSV containing
141 field-description pairs. It is incomplete and remains unchanged outside Git.
Notebook 01 audits its structure, coverage and descriptions, corrects the joint
verification field name and reversed secondary-applicant FICO descriptions, and
adds `disbursement_method`. Definition coverage does not establish prediction-time
availability.

## Verified preparation and pending exports

Notebook 01 completed 88 code cells sequentially in a fresh kernel on November 27,
2026, with exports disabled and no execution errors. Its selected study population
contains 676,302 loans and 109 columns, including `id` and `target`. Export commands
were enabled after verification, but the revised dictionary and study CSV have not
yet been generated in this checkpoint. Subsequent entries record their creation
and checksums.

Raw and processed datasets and dictionaries are excluded from Git. Only notebooks,
code and provenance documentation are version controlled.

## SHA-256 Checksums

Both hashes originally recorded in this file were verified against the local files.
They apply to the compressed `.csv.gz` files in `raw/`, not their decompressed contents.

| File | SHA-256 |
| --- | --- |
| `accepted_2007_to_2018Q4.csv.gz` | `55C16F75120F897683F02E7AABCF080D0E4A20C4832FEB1D592CFA941BD62A2D` |
| `rejected_2007_to_2018Q4.csv.gz` | `C1F9F2A4EC5537EF0AF44B24B2FB2F41F58FCAEC45363EF32C6A2FB27347F6C5` |

To verify the files again, run the following PowerShell command from the repository root
and compare its output with the table:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath @(
    '00_data/raw/accepted_2007_to_2018Q4.csv.gz'
    '00_data/raw/rejected_2007_to_2018Q4.csv.gz'
) | Format-List Algorithm, Hash, Path
```
