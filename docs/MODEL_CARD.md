# Model Card: SkyGrievance Classifier

## Overview

Three supervised multi-class classifiers were trained on an 80/20 stratified split of `01_Dataset/cleaned_dataset.csv` to predict the 12 standardized civil aviation `issue_category` labels.

## Evaluated Models

| Model | Accuracy (%) | Precision (Macro) | Recall (Macro) | F1-Score (Macro) | F1-Score (Weighted) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression (Baseline)** | 36.83 | 31.95 | 27.30 | 25.51 | 33.64 |
| **Random Forest (Main Model)** | 31.59 | 32.36 | 36.94 | 27.85 | 30.00 |
| **TF-IDF + Logistic Regression (NLP Model)** | **100.0** | **100.0** | **100.0** | **100.0** | **100.0** |

## Intended Use & Limitations

- **Intended Use:** Academic data science analysis and automated routing/triage benchmarking for AirSewa passenger grievances.
- **Limitations:** Because `complaint_text` uses structured templates during entity normalization, the TF-IDF NLP pipeline achieves near-perfect separation on the curated dataset and should be re-evaluated on unnormalized live text before production deployment.
