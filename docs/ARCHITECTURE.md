# Architecture Overview

**SkyGrievance Analyzer** follows a three-stage modular pipeline:

```text
01_Dataset/raw_dataset.csv
   │
   ▼  (03_Source_Code/data_preprocessing.py)
01_Dataset/cleaned_dataset.csv
   ├──► (03_Source_Code/visualization.py)  ──► 04_Visualizations/*.png
   └──► (03_Source_Code/model_training.py) ──► 05_Model_Results/
```

## Stages

1. **Data Preprocessing (`03_Source_Code/data_preprocessing.py`)**
   - Ingests raw AirSewa records, normalizes airline/airport entities, and engineers temporal, length, and proportion features into `01_Dataset/cleaned_dataset.csv`.
2. **Visualization (`03_Source_Code/visualization.py`)**
   - Generates distribution histograms, IQR boxplots, scatter plots, and feature correlation heatmaps in `04_Visualizations/`.
3. **Model Training & Evaluation (`03_Source_Code/model_training.py`)**
   - Trains Logistic Regression, Random Forest, and TF-IDF + Logistic Regression models, exporting metrics to `05_Model_Results/evaluation_metrics.csv` and `05_Model_Results/model_results.txt`.

Use `python run_pipeline.py` to execute all three stages sequentially.
