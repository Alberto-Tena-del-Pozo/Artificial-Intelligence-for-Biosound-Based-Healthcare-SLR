# Final delivery verification

## Scope verified

General results + RQ1 + RQ2 + RQ3.

## Clean execution

The project was copied to an empty test workspace containing only: - the
RAW Excel input; - the five source notebooks; - the shared helper
module.

The notebooks were then executed sequentially from 01 through 05. All
five completed without execution errors.

## Outputs regenerated

The clean execution regenerated: - 15 processed data files; - 34
table/cross-tab files; - 28 vector figure files (PDF + EPS).

## Important correction made during final verification

The final reproducibility test detected that the previous RQ2 notebook
documented only the first stage of RQ2 even though later RQ2 products
had already been produced during the analysis. The notebook was
therefore completed so that it now reproduces: - RQ2 Table 1; - RQ2
Table 2; - the RQ2 cross-tabulations; - the three retained RQ2 figures.

Notebook 02 was also made path-portable, consistent with the other
notebooks.

## Delivery status

PASS --- the collaborator-facing package is self-contained for the
assigned scope and can be rerun in the documented order without
modifying the RAW extraction workbook.
