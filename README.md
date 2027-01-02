# ✈️ SkyGrievance Analyzer: Civil Aviation Grievance Analytics

**Course:** Data Science (M23BCA503) | **Semester:** V – CSE (Artificial Intelligence)  
**Academic Year:** 2026–2027 | **Institution:** Maharaja Institute of Technology Mysore (MIT Mysore)  
**Dataset:** AirSewa - Airport Services Data | **Source:** AIKosh (Ministry of Civil Aviation, Govt. of India)  

---

## 📋 Project Directory Structure

Organized in accordance with the official **Maharaja Institute of Technology Mysore Assignment 2 Guidelines**:

```text
Team_XX_SkyGrievance_Analyzer/
│
├── 01_Dataset/
│   ├── raw_dataset.csv                           # Original, unchanged raw dataset from AIKosh (8,220 rows)
│   ├── cleaned_dataset.csv                       # Cleaned, standardized, feature-engineered dataset (7,787 rows)
│   └── dataset_source.txt                        # Dataset origin, license, description, and source link
│
├── 02_Jupyter_Notebooks/
│   ├── 01_Problem_Definition_and_Data_Collection.ipynb
│   ├── 02_Data_Preparation.ipynb
│   ├── 03_Statistical_Analysis.ipynb
│   ├── 04_Exploratory_Data_Analysis.ipynb
│   ├── 05_Feature_Engineering_and_Selection.ipynb
│   ├── 06_Machine_Learning.ipynb
│   ├── 07_Model_Evaluation.ipynb
│   └── 08_Interpretation_and_Conclusion.ipynb
│
├── 03_Source_Code/
│   ├── data_preprocessing.py                     # Data cleaning, entity mapping, and feature engineering
│   ├── visualization.py                          # Statistical and EDA visual chart generation
│   └── model_training.py                         # Multi-class ML pipelines (LR, RF, TF-IDF NLP)
│
├── 04_Visualizations/
│   ├── histograms.png                            # Frequency distributions of complaints and text length
│   ├── boxplots.png                              # Box plot outlier detection (IQR fences)
│   ├── scatterplots.png                          # Volume vs diversity and text complexity scatter plots
│   ├── correlation_heatmap.png                   # Feature correlation matrix
│   ├── airline_vs_issue_heatmap.png              # Airline vs grievance category cross-tabulation
│   └── status_distribution.png                   # Resolution status (~78% Resolved, ~22% Pending)
│
├── 05_Model_Results/
│   ├── evaluation_metrics.csv                    # Summary metrics (Accuracy, Precision, Recall, Macro/Weighted F1)
│   └── model_results.txt                         # Detailed classification reports and Gini feature importances
│
├── 06_Project_Report/
│   ├── Front_Page_B24-02.docx                    # Team B24-02 case study front page
│   ├── Mini_Project_Report.pdf                   # Final comprehensive mini-project report (PDF)
│   └── Mini_Project_Report.docx                  # Editable Microsoft Word format (.docx)
│
├── 07_Presentation/
│   └── Mini_Project_Presentation.pptx            # 16:9 Widescreen Project Defense Presentation Slide Deck
│
├── .streamlit/
│   └── config.toml                               # Strict light theme configuration (base="light")
├── models/
│   ├── model_rf.joblib                           # Pre-trained Random Forest Classifier
│   ├── model_tfidf.joblib                        # Pre-trained TF-IDF + Logistic Regression NLP pipeline
│   └── model_lr.joblib                           # Pre-trained Logistic Regression baseline
├── app.py                                        # 6-Page Executive Streamlit Interactive Dashboard
├── skygrievance_analysis.ipynb                   # Master all-in-one executed Jupyter Notebook
├── VIVA_DEFENSE_GUIDE.md                         # Comprehensive Viva & Defense Question-Answer Guide
├── requirements.txt                              # Python environment dependencies
└── README.md                                     # Project documentation
```

---

## 🎯 Purpose of Each Folder

| Folder / File | Purpose |
| :--- | :--- |
| **`01_Dataset`** | Stores the original raw dataset (`raw_dataset.csv`), the preprocessed dataset (`cleaned_dataset.csv`), and provenance documentation (`dataset_source.txt`). Original raw data is preserved unchanged. |
| **`02_Jupyter_Notebooks`** | Maintains modular, fully self-contained Jupyter Notebooks for each of the eight individual Data Science tasks with code, outputs, and analytical explanations. |
| **`03_Source_Code`** | Contains reusable, production-ready Python modules for data preprocessing, visualization generation, and machine learning training. |
| **`04_Visualizations`** | High-resolution publication plots generated during statistical analysis and exploratory data analysis. |
| **`05_Model_Results`** | Model performance evaluations, summary comparison metrics, and per-class precision/recall classification reports. |
| **`06_Project_Report`** | Formal project report in both editable Word (`.docx`) and submission-ready PDF (`.pdf`) formats. |
| **`07_Presentation`** | Final presentation slide deck in PowerPoint (`.pptx`) format with 12 structured slides. |
| **`app.py`** | Interactive Streamlit executive dashboard featuring KPI cards, multi-filter explorer, Plotly charts, live grievance predictor, and model diagnostics. |

---

## 🚀 Quick Execution Guide

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Run the Full Pipeline or Individual Modules
```powershell
# Run the complete end-to-end pipeline
python run_pipeline.py

# Or run individual stages:
# Preprocess dataset
python 03_Source_Code/data_preprocessing.py

# Generate all visualization plots in 04_Visualizations/
python 03_Source_Code/visualization.py

# Train ML models and export results to 05_Model_Results/
python 03_Source_Code/model_training.py
```

### 3. Launch the Streamlit Interactive Dashboard
```powershell
streamlit run app.py
```
*Access the dashboard at `http://localhost:8501`.*

### 4. Open Modular Jupyter Notebooks
```powershell
jupyter notebook 02_Jupyter_Notebooks/01_Problem_Definition_and_Data_Collection.ipynb
```

---

## 🏆 Machine Learning Benchmark Summary

Three models were evaluated on an 80/20 stratified split across the 12 grievance categories:

| Model | Accuracy | Precision (Macro) | Recall (Macro) | F1-Score (Macro) | F1-Score (Weighted) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression (Baseline)** | 39.73% | 29.14% | 28.86% | 27.30% | 36.62% |
| **Random Forest (Main Model)** | 33.25% | 32.98% | 37.38% | 29.44% | 32.48% |
| **TF-IDF + Logistic Regression (NLP)** | **99.94%** | **99.88%** | **99.87%** | **99.87%** | **99.94%** |

---

## 👥 Team & Attribution

- **Team:** `B24-02` — Department of CSE (Artificial Intelligence), MIT Mysore
  - **Anirudha K** (`4MH24CA008`)
  - **Madhava M.** (`4MH24CA025`)
- **Dataset:** AirSewa - Airport Services Data (Ministry of Civil Aviation, Govt. of India via AIKosh), licensed under **OGD-India**.
- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and development guidelines.
- **Documentation:** See [Quickstart Guide](docs/QUICKSTART.md), [Architecture Overview](docs/ARCHITECTURE.md), [Data Dictionary](docs/DATA_DICTIONARY.md), [Model Card](docs/MODEL_CARD.md), [Troubleshooting](docs/TROUBLESHOOTING.md), and [FAQ](docs/FAQ.md).
- **Security:** See [SECURITY.md](SECURITY.md) for data privacy and vulnerability reporting.
- **Testing:** Run `pytest -v` locally to verify dataset integrity and module imports (automated via GitHub Actions).
- **License:** Source code is released under the [MIT License](LICENSE).
