"""Smoke and data-integrity tests for SkyGrievance Analyzer."""

from pathlib import Path
import importlib
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent


def test_cleaned_dataset_exists_and_non_empty() -> None:
    """Ensure the cleaned dataset file exists and contains records."""
    cleaned_path = ROOT / "01_Dataset" / "cleaned_dataset.csv"
    assert cleaned_path.exists(), "cleaned_dataset.csv is missing"
    df = pd.read_csv(cleaned_path)
    assert len(df) > 0, "cleaned_dataset.csv should not be empty"
    assert len(df.columns) >= 10, "cleaned_dataset.csv should have expected feature columns"


def test_source_package_imports() -> None:
    """Verify the 03_Source_Code package can be imported."""
    pkg = importlib.import_module("03_Source_Code")
    assert hasattr(pkg, "__all__")
