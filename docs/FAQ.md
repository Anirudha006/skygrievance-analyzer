# Frequently Asked Questions (FAQ)

## Where does the dataset come from?
The raw dataset (`01_Dataset/raw_dataset.csv`) is sourced from **AirSewa - Airport Services Data** published by the Ministry of Civil Aviation, Government of India, via AIKosh under the **Open Government Data License - India (OGD-India)**.

## Why are there three different models?
We benchmarked a **Logistic Regression** baseline and a **Random Forest** classifier on structured metadata features, alongside a **TF-IDF + Logistic Regression** NLP pipeline on `complaint_text`, to compare tabular metadata vs. text-based grievance classification.

## How do I reproduce all charts and model results?
Run the end-to-end pipeline from the repository root:
```powershell
python run_pipeline.py
```

## How do I run the test suite?
```powershell
python -m pytest -v
```
