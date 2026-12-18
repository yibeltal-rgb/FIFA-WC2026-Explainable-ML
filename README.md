# Decoding Match Success Across Tournament Phases

## An Explainable Machine Learning Analysis of the 2026 FIFA World Cup

This repository contains the analysis notebook, validation scripts, manuscript-facing figures and tables, and supplementary materials for the study:

**Decoding Match Success Across Tournament Phases: An Explainable Machine Learning Analysis of Performance Indicators in the 2026 FIFA World Cup.**

## 1. Study overview

The study examines match success in the 2026 FIFA World Cup using explainable machine-learning methods.

The primary analytical dataset contains:

- 208 team-match observations
- 104 unique matches
- 14 predictors
- A binary outcome: Win (1) or Non-win (0)

Matches decided by penalty shootouts are classified according to the match result before the shootout. When a match is level before the penalty shootout, both teams are coded as non-wins.

## 2. Predictors

The primary analysis uses 14 predictors:

1. FIFA ranking difference
2. Attempts on target
3. Corner kicks
4. Crosses
5. Ball possession
6. Completed passes
7. Completed line breaks
8. Defensive pressures
9. Forced turnovers
10. Second balls
11. Saves
12. Save percentage
13. Distance covered
14. Zone 4 sprinting

The corresponding notebook variable names are:

- `Ranking_Difference`
- `Attempts_on_Target_per90`
- `Corner_Kicks_per90`
- `Crosses_per90`
- `Ball_Possession_%`
- `Completed_Passes_per90`
- `Completed_Line_Breaks_per90`
- `Defensive_Pressures_per90`
- `Forced_Turnovers_per90`
- `Second_Balls_per90`
- `Saves_per90`
- `Save_percentage`
- `Distance_per_90_recalculated`
- `Zone4_per90`

Zone 4 sprinting is defined as activity in the 20–25 km/h speed range.

FIFA ranking difference is calculated as:

**Opponent FIFA ranking position − focal-team FIFA ranking position**

A positive value indicates that the focal team had a better FIFA ranking position than its opponent.

## 3. Primary analysis

The primary analysis normalizes 11 exposure-dependent performance indicators to a 90-minute basis.

The following variables are not exposure-normalized:

- FIFA ranking difference
- Ball possession
- Save percentage

Three machine-learning algorithms are included:

- Elastic Net logistic regression
- Random Forest
- XGBoost

The documented cross-validation design uses `Match_ID` as the grouping variable, keeping the two team observations from the same match together when folds are constructed.

The configured design specifies five outer folds and five inner folds, with a random seed of 42.

**Important implementation clarification:** The archived primary aggregate results use previously verified historical out-of-fold (OOF) predictions. The run manifest records `run_nested_cv = false`. Therefore, the five-by-five cross-validation configuration should not be interpreted as evidence that nested cross-validation was rerun to produce the archived aggregate results.

## 4. Explainability analysis

XGBoost is the focal model for explainability.

The archived analysis uses historical out-of-fold SHAP values for the 208 team-match observations. Global feature importance is summarized using mean absolute SHAP values.

Positive SHAP values shift the model output toward the win class, whereas negative SHAP values shift it toward the non-win class.

In SHAP beeswarm figures, color represents the predictor value, not the match outcome.

The phase difference in mean absolute SHAP importance is defined as:

**Knockout-stage mean absolute SHAP − Group-stage mean absolute SHAP**

The run manifest records 14 SHAP predictors and 5,000 SHAP bootstrap resamples.

The archived aggregate analyses in Sections 12–14 use historical OOF prediction and SHAP archives. The manifest confirms that model retraining was not performed in those sections.

## 5. Uncertainty estimation and tournament phases

Model performance and SHAP importance are examined separately for group-stage and knockout-stage matches.

Uncertainty estimation uses match-level bootstrap procedures, preserving the paired team observations belonging to each match.

The archived run manifest records:

- 5,000 primary bootstrap resamples
- 5,000 SHAP bootstrap resamples
- 54 phase-bootstrap combinations
- 5,000 valid phase-bootstrap resamples

## 6. Data availability

The analytical source datasets are not included in this public repository because redistribution rights for the underlying FIFA-derived data have not been established.

The original analysis notebook retains its existing data directory:

`data/verified/`

The documented source workbooks are:

- `FIFA_WC2026_Analysis_Ready_Per90_M14_FIFA_Ranking_Verified_2026-11-06.xlsx`
- `FIFA_WC2026_Analysis_Ready_Raw_Total_M14_FIFA_Ranking_Verified_2026-11-09.xlsx`

Users must obtain any required data through lawful and authorized means and place the files in the expected directory using the exact filenames. The notebook's original data paths have not been changed.

The primary per-90 dataset used in the archived analysis has the following recorded SHA-256 checksum:

`2302cc896ab31892d059e52d3b1ef3c1370e591d2dc823bfccd49045f79cf138`

See `data/README.md` for the expected dataset structure, validation requirements, and data-availability information.

The run manifest notes that dataset source-audit limitations should be considered when interpreting the results.

## 7. Reproducibility and analytical materials

The public repository provides the analysis notebook, dataset validation and notebook-audit scripts, software dependency specifications, manuscript-facing figures and tables, and supplementary materials.

The following components can be independently examined or executed using the public materials:

- `scripts/01_validate_datasets.py` checks the availability and structure of both analytical workbooks, expected observation and match counts, two team observations per match, outcome counts, required primary-dataset columns, and the FIFA ranking-difference formula. It reports missing-value counts for the primary predictors, tournament-phase counts, and calculated file SHA-256 checksums. These checks assess dataset structure and integrity rather than independently re-auditing the underlying FIFA-derived statistics or verifying checksums against predefined reference values.

- `scripts/02_audit_notebook_inputs.py` performs a read-only inspection of the primary analysis notebook. It identifies dataset-loading commands, data-directory references, and the presence of the two expected source-workbook filenames. It reports these references without executing or modifying the notebook.

- The analysis notebook provides the code for data preparation, model specification, grouped nested cross-validation, model evaluation, and explainability analyses. New model training and generation of out-of-fold predictions can be performed when the authorized source datasets and required software dependencies are available and `RUN_NESTED_CV = True` is explicitly enabled. This execution generates new analytical outputs; it does not reproduce the historical archived results reported in the manuscript.

The archived aggregate results presented in the manuscript were obtained using previously generated out-of-fold predictions and SHAP values. The notebook's default configuration loads these historical analytical outputs rather than retraining the models or generating new SHAP values.

The historical prediction archives, SHAP archives, and intermediate numerical outputs are not included in the public repository. Consequently, analyses that depend on these archived materials, including the archived aggregate performance summaries, SHAP summaries, and related bootstrap estimates, cannot be independently regenerated from the public repository alone.

The source workbooks are also not distributed in this repository. Users must obtain the required datasets through authorized means and place them in `data/verified/` using the filenames specified in the data documentation.

Accordingly, the public repository supports examination and execution of the available analytical code, validation procedures, and model-training workflow, while reproduction of the archived manuscript results requires the corresponding historical analytical outputs and authorized source data. The distinction between newly generated analyses and results derived from historical archives is maintained throughout the repository documentation.

## 8. Repository structure

```text
.
├── data/
│   └── README.md
├── figures/
│   ├── manuscript-facing figures
│   └── figure data workbooks
├── notebooks/
│   ├── 01_Reproducible_Analysis.ipynb
│   └── 01_Reproducible_Analysis_PUBLIC_DRAFT.ipynb
├── scripts/
│   ├── 01_validate_datasets.py
│   └── 02_audit_notebook_inputs.py
├── supplementary/
│   ├── README.md
│   ├── figures/
│   └── tables/
├── tables/
│   ├── Table_1.docx
│   ├── Table_2.docx
│   └── Table_3.docx
├── requirements.txt
├── LICENSE
└── README.md
```

The supplementary package contains supplementary figures, figure data, tables, and a SHA-256 checksum manifest. Verification confirmed that all 30 listed files matched their recorded SHA-256 checksums, with no missing files or checksum discrepancies at the time of verification.

Internal `outputs/` and `results/` directories are not included in the cleaned public repository.

## 9. Software environment

The analysis was conducted using Python 3.14.6.

The public analysis notebook and validation scripts use the following principal software dependencies:

- NumPy 2.4.6
- pandas 3.0.3
- SciPy 1.18.0
- scikit-learn 1.9.0
- XGBoost 3.4.1
- SHAP 0.52.0
- Matplotlib 3.11.0
- openpyxl 3.1.5

The required package versions are specified in `requirements.txt` to support installation of the software dependencies for the public repository code.

To install the dependencies, run:

```bash
pip install -r requirements.txt
```

## 10. Citation

Citation information will be added when publication details become available.

## 11. License

The original analysis code and repository documentation produced for this study are released under the MIT License. See `LICENSE` for the full license text.

The MIT License applies only to the original code and documentation produced for this study. It does not grant rights to FIFA-owned or third-party data, match reports, trademarks, logos, or other proprietary content.
