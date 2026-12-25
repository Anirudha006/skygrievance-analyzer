"""Tests for model evaluation outputs and cleaned dataset schema."""

from pathlib import Path
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent


def test_cleaned_dataset_required_columns() -> None:
    """Verify key engineered and target columns exist in cleaned_dataset.csv."""
    df = pd.read_csv(ROOT / "01_Dataset" / "cleaned_dataset.csv")
    required = {
        "issue_category",
        "airport",
        "airline",
        "status",
        "resolution_status_flag",
        "complaint_text",
        "text_length",
    }
    missing = required - set(df.columns)
    assert not missing, f"Missing expected columns: {missing}"


def test_evaluation_metrics_csv_valid() -> None:
    """Verify evaluation_metrics.csv contains all 3 models with valid percentage scores."""
    metrics_path = ROOT / "05_Model_Results" / "evaluation_metrics.csv"
    assert metrics_path.exists(), "evaluation_metrics.csv is missing"
    df = pd.read_csv(metrics_path)
    assert len(df) == 3, f"Expected 3 model rows, found {len(df)}"
    for col in ["Accuracy", "Precision_Macro", "Recall_Macro", "F1_Macro", "F1_Weighted"]:
        assert (df[col] >= 0).all() and (df[col] <= 100).all(), f"{col} out of [0, 100] range"
