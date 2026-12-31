# Quickstart Guide

Get **SkyGrievance Analyzer** running locally in a few steps.

## 1. Clone & Install

```powershell
git clone https://github.com/Anirudha006/skygrievance-analyzer.git
cd skygrievance-analyzer
python -m pip install -r requirements.txt
```

## 2. Run the End-to-End Pipeline

```powershell
python run_pipeline.py
```

This executes data preprocessing, chart generation (`04_Visualizations/`), and model training (`05_Model_Results/`).

## 3. Run the Test Suite

```powershell
python -m pytest -v
```
