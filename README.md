# Grammatical Error Correction in Low-Resource Languages: supplementary material

Data and code for the systematic review "Grammatical Error Correction in Low-Resource Languages: A Systematic Review of Methodological Evolution and a Resource-Constraint Taxonomy (2016-2025)".

## Files

| File | Content |
|---|---|
| `included_studies.csv` | One row for each of the 44 included studies. |
| `trend_analysis.py` | Reproduces the year-by-method table, the period shares, the statistical tests and the trend figure. |
| `requirements.txt` | Python packages needed to run the script. |

## included_studies.csv

| Column | Meaning |
|---|---|
| `study_code` | Study number plus a method letter: N statistical/n-gram, D deep learning, T transformer, M hybrid and other. |
| `bibtex_key` | Key of the study in the paper's reference list. |
| `year` | Publication year. |
| `language` | Language studied. |
| `method_category` | Method category used in the review. Each study is counted once, under the family its title presents. |
| `title`, `venue`, `doi` | Bibliographic details. |
| `test_data_reported` | Test data the study reports, as summarised in the paper. Blank where the review reports no numerical result. |
| `metric_result_reported` | Metric and result the study reports, as summarised in the paper. Blank where the review reports no numerical result. |

## trend_analysis.py

Computes:

- the table of studies per year and method (2016-2025);
- the counts for 2016-2019, 2020-2022 and 2023-2025;
- the Pearson chi-square statistic with a permutation p-value (100,000 permutations, seed 2026), and Cramer's V;
- Fisher's exact test on the share of transformer studies before and from 2023, for all studies and without the Bengali studies;
- the stacked bar figure of studies per year (`GEC_trends_counts.pdf` and `.png`, written to the current folder).

Run it with Python 3.10 or later (tested with 3.12):

```
pip install -r requirements.txt
python trend_analysis.py
```

The run takes about half a minute. Expected output:

```
chi2=16.38 df=6 p_perm=0.010 V=0.43 fisher_p=0.0003
without Bengali: transformers 0 of 19 (2016-2022) vs 3 of 11 (2023-2025), fisher_p=0.041
```

The yearly counts are typed into the script. They match `included_studies.csv`.
