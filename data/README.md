# Data

## Data availability and restrictions

The analytical datasets used in this study are not included in this
repository.

The underlying datasets contain FIFA-derived information. Before
distributing any source dataset or row-level derived data, confirm that
the applicable licensing and redistribution conditions permit release.
Do not upload or redistribute raw FIFA-derived data, row-level
predictions, or row-level SHAP exports unless the necessary permissions
have been established.

The primary analysis notebook expects the required input workbooks to be placed in the data/verified/ directory, using the exact filenames listed below.

## Required input files

### 1. Primary per-90 dataset

**Exact filename expected by
`notebooks/01_Reproducible_Analysis.ipynb`:**

`FIFA_WC2026_Analysis_Ready_Per90_M14_FIFA_Ranking_Verified_2026-11-06.xlsx`

Expected characteristics:

-   208 team-match observations
-   104 unique matches
-   51 columns
-   80 wins and 128 non-wins
-   Two team-level observations per match
-   Excel worksheet: `Sheet1`

The primary notebook verifies the workbook against this SHA-256 hash
before loading it:

`2302cc896ab31892d059e52d3b1ef3c1370e591d2dc823bfccd49045f79cf138`

If the hash does not match, do not proceed with modelling. Restore the
audited source workbook and verify its hash.

### 2. Raw-total sensitivity dataset

**Exact filename declared by
`notebooks/01_Reproducible_Analysis.ipynb`:**

`FIFA_WC2026_Analysis_Ready_Raw_Total_M14_FIFA_Ranking_Verified_2026-11-09.xlsx`

The primary notebook declares the following expected SHA-256 hash for
this file:

`ab4c4018e4c050c39b75135f90ee7f2497bf9bc92dd84c0884e02a0b6c4464c6`

The raw-total sensitivity analysis is a separate workflow. Confirm its
dedicated notebook or script instructions before running it; the primary
notebook does not execute this sensitivity analysis.

Expected characteristics documented for the raw-total source dataset:

-   208 team-match observations
-   104 unique matches
-   38 columns
-   80 wins and 128 non-wins

## Primary analytical variables

The primary analysis uses 14 predictors:

1.  `Ranking_Difference`
2.  `Attempts_on_Target_per90`
3.  `Corner_Kicks_per90`
4.  `Crosses_per90`
5.  `Ball_Possession_%`
6.  `Completed_Passes_per90`
7.  `Completed_Line_Breaks_per90`
8.  `Defensive_Pressures_per90`
9.  `Forced_Turnovers_per90`
10. `Second_Balls_per90`
11. `Saves_per90`
12. `Save_percentage`
13. `Distance_per_90_recalculated`
14. `Zone4_per90`

The primary notebook also requires these columns:

-   `Win_Binary`
-   `Match_ID`
-   `Tournament_Phase`
-   `FIFA_Ranking`
-   `Opponent_FIFA_Ranking`

The notebook checks the predictor and required-column names, the 208-row
sample, the 104-match structure, two observations per match, and the
outcome distribution before proceeding.

## Per-90-minute normalization

Eleven accumulated performance indicators are represented per 90
minutes.

The exposure factor is:

`Exposure_Factor = 90 / Match_Duration`

The following predictors remain in their original scale and are not
normalized per 90 minutes:

-   `Ranking_Difference`
-   `Ball_Possession_%`
-   `Save_percentage`

## Outcome definition

The binary outcome is:

-   `Win_Binary = 1`: win
-   `Win_Binary = 0`: non-win (draw or loss)

The outcome represents winning during the defined match-play period, not
tournament progression.

Penalty-shootout results are not used to redefine the match-play
outcome. If a match is level before the shootout, both team observations
are coded as non-wins.

## FIFA ranking difference

Ranking difference is calculated as:

`Opponent_FIFA_Ranking - FIFA_Ranking`

Therefore:

-   Positive values indicate that the focal team is better ranked (has
    the lower numerical ranking position).
-   Negative values indicate that the focal team is worse ranked.

## Missing data and preprocessing

The primary notebook checks the analytical variables and uses
preprocessing within the model pipelines. Imputation is fitted on
training data within the cross-validation workflow; do not globally
impute missing predictor values before cross-validation.

The notebook's structural and provenance checks do not independently
re-audit every source statistic. A matching file hash establishes file
identity relative to the specified audited workbook; it should not be
described as a new independent verification of all underlying match
data.

## Separate sensitivity analyses

The following analyses are separate workflows and are not silently
reproduced by the primary notebook:

-   Raw-total versus per-90-minute sensitivity analysis
-   Exclusion of matches involving extra time
-   Exclusion of matches decided by penalty shootouts

Use each dedicated workflow's own documented input files, inclusion
rules, and output provenance. Do not describe these analyses as
reproduced by the primary notebook unless their dedicated workflows have
been run and their outputs reconciled with the corresponding
supplementary tables.

## Source-data integrity

Retain frozen source datasets unchanged. Apply documented corrections
only within the designated analysis workflow or analysis-ready copy,
with the correction and its provenance recorded. Do not overwrite the
frozen source workbook.

## Public data release

Finalize any public-data availability statement only after the
redistribution conditions of the underlying source data have been
confirmed. The presence of analysis code or derived materials in the
repository does not grant permission to redistribute source data or
row-level derived files.
