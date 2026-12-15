# SLR 2025 - Data and analysis

This folder contains the data, notebooks and results of the systematic review *From Algorithms to Deployment: A Systematic Review of Machine-Learning Systems for Biosound-Based Healthcare*.

It covers the 92 included studies and the eight research questions (RQ1–RQ8). The protocol and the extraction prompts are in the `protocol/` and `data-extraction/` folders of the repository.

## Contents

| Folder | Contents |
| --- | --- |
| `01_Master_Dataset/` | Master workbook with the screening, quality assessment and data extraction sheets |
| `02_Screening_Validation/` | Random validation sample and agreement between reviewers |
| `03_Workspaces/General_RQ1_RQ3/` | General characteristics and RQ1–RQ3 |
| `03_Workspaces/RQ4_RQ8/` | RQ4–RQ8 |

Each workspace has the same structure:

- `data/raw/`: copy of the workbook.
- `data/processed/`: standardised variables created by the notebooks.
- `notebooks/`: analysis notebooks.
- `tables/`: frequency tables, cross-tabulations, evidence synthesis and checks.
- `figures/`: figures in PDF. EPS versions are created when the notebooks run, but are not stored in the repository because of their size.

The screening validation uses the workbook in `01_Master_Dataset/`. The analysis of RQ1–RQ8 uses the sheet `Data Extraction Check Final` of the workbook in `General_RQ1_RQ3/`. The other extraction sheets are earlier versions, kept for traceability.

## How to reproduce the results

**1. Install the environment.** The analysis was run with Python 3.11. From this folder:

```bash
conda create -n slr_analysis python=3.11
conda activate slr_analysis
pip install -r requirements.txt
```

**2. Run the notebooks in this order**, each one with *Restart* and *Run All*:

| Order | Folder | Notebook | Contents |
| --- | --- | --- | --- |
| 1 | `02_Screening_Validation` | `01_stratified__random_screening_sample.ipynb` | Validation sample |
| 2 | `02_Screening_Validation` | `02_inter_rater_agreement.ipynb` | Agreement between reviewers |
| 3 | `General_RQ1_RQ3` | `01_data_preparation.ipynb` | Data preparation for RQ1–RQ3 |
| 4 | `General_RQ1_RQ3` | `02_general_characteristics.ipynb` | General characteristics |
| 5 | `General_RQ1_RQ3` | `03_RQ1.ipynb` | RQ1: Clinical scope and healthcare applications |
| 6 | `General_RQ1_RQ3` | `04_RQ2.ipynb` | RQ2: Biosound data and computational representations |
| 7 | `General_RQ1_RQ3` | `05_RQ3.ipynb` | RQ3: Machine-learning methods |
| 8 | `RQ4_RQ8` | `01_data_preparation.ipynb` | Data preparation for RQ4–RQ8 |
| 9 | `RQ4_RQ8` | `02_RQ4.ipynb` | RQ4: Computational architecture and processing distribution |
| 10 | `RQ4_RQ8` | `03_RQ5.ipynb` | RQ5: Deployment maturity and clinical translation |
| 11 | `RQ4_RQ8` | `04_RQ6.ipynb` | RQ6: Predictive evidence and validation quality |
| 12 | `RQ4_RQ8` | `05_RQ7.ipynb` | RQ7: Computational performance and real-time evidence |
| 13 | `RQ4_RQ8` | `06_RQ8.ipynb` | RQ8: Privacy-preserving mechanisms |

The `RQ4_RQ8` notebooks read files created in `General_RQ1_RQ3`, so the order matters.

**Before running**

- Keep the folder structure. All paths are relative to the repository, so no path needs to be changed.
- The maps in `02_general_characteristics.ipynb` need an internet connection.
- Running the notebooks overwrites the files in `data/processed/`, `tables/` and `figures/`.

## How to read the results

- **Counting:** each study counts once per category. Many variables accept several values, so percentages can exceed 100%.
- **Not reported:** the study does not give the information. It does not mean that the feature is absent.
- **Cross-tabulations:** they show that a study reports both categories, not that one causes or implements the other.
- **File names:** tables and figures start with their research question, for example `RQ5_` or `Fig_RQ5_`. Tables ending in `_Manuscript` are the versions prepared for the article, and those containing `_Audit` are checks.
- **Citation keys:** they follow the pattern `SurnameYearstudyID` and are listed in `RQ1_study_bibtex_key_mapping.csv`. This file is an input and must not be deleted.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0). See the `LICENSE` file in the repository.
