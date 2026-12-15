# General characteristics and RQ1–RQ3

Analysis of the general characteristics of the 92 included studies and of research questions RQ1 (clinical scope), RQ2 (biosound data) and RQ3 (machine-learning methods).

**Input:** sheet `Data Extraction Check Final` of `data/raw/Study Selection Form.xlsx`. The notebooks never modify this workbook.

Run the notebooks in this order:

1. `01_data_preparation.ipynb`
2. `02_general_characteristics.ipynb`
3. `03_RQ1.ipynb`
4. `04_RQ2.ipynb`
5. `05_RQ3.ipynb`

The first one creates the standardised variables in `data/processed/`, which the others use. The `RQ4_RQ8` workspace also depends on these files, so run this folder first.

**Other files**

- `documentation/data_preparation_log.md`: data preparation decisions.
- `tables/RQ1_study_bibtex_key_mapping.csv`: citation keys. It is an input and must not be deleted.

Installation and reading notes are in the README of the `SLR 2025` folder.
