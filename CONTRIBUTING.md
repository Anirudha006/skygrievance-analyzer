# Contributing to SkyGrievance Analyzer

Thank you for your interest in contributing to **SkyGrievance Analyzer**.

## Development Setup

1. Clone the repository:
   ```powershell
   git clone https://github.com/Anirudha006/skygrievance-analyzer.git
   cd skygrievance-analyzer
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Workflow & Conventions

- **Dataset Integrity:** Do not modify `01_Dataset/raw_dataset.csv`. All preprocessing changes should be implemented in `03_Source_Code/data_preprocessing.py` and written to `01_Dataset/cleaned_dataset.csv`.
- **Source Modules:** Keep reusable logic inside `03_Source_Code/` (`data_preprocessing.py`, `visualization.py`, `model_training.py`).
- **Notebooks:** Modular notebooks in `02_Jupyter_Notebooks/` should remain self-contained and reproducible.
- **Reports & Artifacts:** Keep generated plots in `04_Visualizations/` and evaluation metrics in `05_Model_Results/`.
