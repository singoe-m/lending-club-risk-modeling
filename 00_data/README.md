# Raw Data Provenance and Checksums

## Source

The source is [All Lending Club loan data](https://www.kaggle.com/datasets/wordsforthewise/lending-club),
published on Kaggle by `wordsforthewise`.

| Local file | Contents | Project scope |
| --- | --- | --- |
| `accepted_2007_to_2018Q4.csv.gz` | Historical accepted loan records | Planned initial research dataset |
| `rejected_2007_to_2018Q4.csv.gz` | Historical rejected application records | Outside the initial modeling scope because repayment outcomes are not observed |

The download date and Kaggle dataset version have not been recorded. The checksums
below identify the local compressed files; they are not publisher-provided checksums.
Preserve these source files unchanged and keep them outside Git.

## Data Dictionary

The local `data_dictionary.csv` provides field names and descriptions, but it is
incomplete. Use it as a supporting reference rather than a complete schema for the
accepted and rejected loan files. Its coverage has not yet been systematically
checked against the actual dataset columns.

During data preparation, identify undocumented columns, verify field definitions
and prediction-time availability, and record unresolved definitions explicitly.
Do not infer missing definitions or assume that inclusion in the dictionary makes
a field suitable for modeling. The dictionary remains outside Git alongside the
local data files.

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
