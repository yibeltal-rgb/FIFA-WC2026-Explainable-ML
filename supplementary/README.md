# Supplementary Materials

This directory contains the supplementary tables, figures, figure source data, and checksum manifest accompanying the manuscript.

## Directory structure

```text
supplementary/
├── README.md
├── figures/
│   ├── Figure_S1_Word.docx
│   ├── Figure_S2_Word.docx
│   ├── Figure_S3_Word.docx
│   ├── Figure_S4_Word.docx
│   ├── 02_Figures_PNG_PDF/
│   │   ├── Figure_S1_Correlation_and_VIF.pdf
│   │   ├── Figure_S1_Correlation_and_VIF.png
│   │   ├── Figure_S2_Predictor_Distributions.pdf
│   │   ├── Figure_S2_Predictor_Distributions.png
│   │   ├── Figure_S3_Raw_Total_Sensitivity.pdf
│   │   └── Figure_S3_Raw_Total_Sensitivity.png
│   │   └── Figure_S4_Zero_Denominator_Sensitivity.png
│   └── 03_Figure_Data/
│       ├── Figure_S1_Correlation_and_VIF_Data.xlsx
│       ├── Figure_S2_Predictor_Distributions_Data.xlsx
│       └── Figure_S3_Raw_Total_Sensitivity_Data.xlsx
│       └── Figure_S4_Zero_Denominator_Sensitivity_Data.xlsx
└── tables/
    ├── SHA256SUMS_verified.txt
    └── 01_Word_Tables/
        ├── Extra_Time_Exclusion_Sensitivity.docx
        ├── Supplementary_Table_S1.docx
        ├── Supplementary_Table_S2.docx
        ├── Supplementary_Table_S3.docx
        ├── Supplementary_Table_S4.docx
        ├── Supplementary_Table_S5.docx
        ├── Supplementary_Table_S6.docx
        ├── Supplementary_Table_S7.docx
        ├── Supplementary_Table_S8.docx
        ├── Supplementary_Table_S9.docx
        ├── Supplementary_Table_S10.docx
        └── Supplementary_Table_S11.docx
        └── Supplementary Table S12.docx
```

## Supplementary tables

- **Supplementary Tables S1–S12:** Supporting statistical, model-performance, sensitivity, and explainability results.
- **Extra_Time_Exclusion_Sensitivity.docx:** Sensitivity analysis excluding extra-time matches.

## Supplementary figures

- **Figure S1:** Correlation and variance inflation factor (VIF) diagnostics.
- **Figure S2:** Predictor distributions.
- **Figure S3:** Raw-total sensitivity analysis.
- - **Figure S4:** Zero-denominator sensitivity analysis.

Each supplementary figure is provided as a Word document, with available PDF and PNG exports. Supporting Excel workbooks are provided in figures/03_Figure_Data/.

## File integrity

The `tables/SHA256SUMS_verified.txt` manifest records SHA-256 checksums for the 30 files in this supplementary package. The manifest was regenerated from the files in the project directory and independently checked against those files: all 30 entries matched, with no mismatches or missing files at the time of verification.

To verify the files again from the `supplementary/tables/` directory in PowerShell, use:

```powershell
$manifest = Join-Path (Get-Location) "SHA256SUMS_verified.txt"
$base = Split-Path $manifest

foreach ($line in Get-Content $manifest) {
    if ($line -match '^([A-Fa-f0-9]{64})\s+(.+)$') {
        $expected = $matches[1].ToLower()
        $file = Join-Path $base $matches[2]
        if (!(Test-Path -LiteralPath $file -PathType Leaf)) {
            Write-Output "MISSING  $($matches[2])"
            continue
        }
        $actual = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLower()
        if ($actual -eq $expected) {
            Write-Output "MATCH    $($matches[2])"
        } else {
            Write-Output "MISMATCH $($matches[2])"
        }
    }
}
```

## Important notes

- The checksum manifest verifies file identity and integrity; it does not establish the accuracy of the analyses or grant permission to redistribute source data.
- Retain the original checksum manifest as a backup outside the active submission package.
- Supplementary Table S5 is the TRIPOD+AI checklist. Its reporting statuses and open items should be interpreted as documented in the checklist; checksum verification does not mean that every checklist item is fully reported.
- Before submission, confirm that the final manuscript's supplementary-material citations, table/figure numbering, captions, and journal file requirements agree with this package.

