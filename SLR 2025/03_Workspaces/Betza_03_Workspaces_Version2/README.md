# Betza --- SLR 2025 results workspace

This folder contains the reproducible work assigned to Betza: **general
results and RQ1--RQ3**.

## Canonical input

`data/raw/Study Selection Form.xlsx`

The analysis uses the final extraction dataset in the sheet **Data
Extraction Final Audit**. The RAW workbook is not modified by the
notebooks.

## Reproduction order

Run the notebooks in this order:

1.  `notebooks/01_data_preparation.ipynb`
2.  `notebooks/02_general_characteristics.ipynb`
3.  `notebooks/03_RQ1.ipynb`
4.  `notebooks/04_RQ2.ipynb`
5.  `notebooks/05_RQ3.ipynb`

Notebook 01 creates the processed analytical variables. The remaining
notebooks consume those outputs and generate the general results,
evidence-synthesis tables, cross-tabulations, and figures.

## Main folders

-   `data/raw/`: unmodified copy of the extraction workbook used as
    input.
-   `data/processed/`: derived analytical datasets and standardized
    long-format variables.
-   `notebooks/`: the five reproducible analysis notebooks.
-   `tables/`: manuscript-oriented synthesis tables and reproducibility
    cross-tabulations.
-   `figures/pdf/`: vector PDF figures.
-   `figures/eps/`: vector EPS figures.
-   `documentation/`: preparation log and final methodological/audit
    notes.
-   `src/`: shared helper code.

## Methodological safeguards

-   RAW extraction values are preserved.
-   Normalization, categorization, and derived taxonomies are
    implemented separately.
-   Multi-label variables are counted once per Study ID per analytical
    category/combination.
-   Evidence-synthesis tables report frequencies (`n`) and supporting
    references.
-   Figures are generated with Matplotlib and exported in PDF and EPS.
-   Ambiguous analytical transformations are documented in the
    preparation log/audit notes.

## Final reproducibility test

A clean test was performed starting from the RAW workbook plus the five
source notebooks. All notebooks executed successfully in sequence:

-   `01_data_preparation.ipynb` --- PASS
-   `02_general_characteristics.ipynb` --- PASS
-   `03_RQ1.ipynb` --- PASS
-   `04_RQ2.ipynb` --- PASS
-   `05_RQ3.ipynb` --- PASS

The clean execution regenerated the processed datasets, tables, and
figures contained in this package.

## Scope

This workspace intentionally stops at **RQ3**. RQ4--RQ8 are outside
Betza's assigned analysis scope.

## Final audits

-   General Results: `documentation/GENERAL_RESULTS_FINAL_AUDIT.md` ---
    PASS
