"""Data-quality invariant tests for raw and cleaned datasets."""

from pathlib import Path
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent


def test_raw_dataset_exists_and_non_empty() -> None:
    """Verify the original raw dataset is preserved and non-empty."""
    raw_path = ROOT / "01_Dataset" / "raw_dataset.csv"
    assert raw_path.exists(), "raw_dataset.csv is missing"
    assert raw_path.stat().st_size > 0, "raw_dataset.csv is empty"


def test_cleaned_dataset_value_invariants() -> None:
    """Verify numeric and categorical invariants in cleaned_dataset.csv."""
    df = pd.read_csv(ROOT / "01_Dataset" / "cleaned_dataset.csv")
    assert set(df["resolution_status_flag"].dropna().unique()).issubset({0, 1})
    assert (df["text_length"] > 0).all(), "text_length must be positive"
    assert df["month"].between(1, 12).all(), "month must be between 1 and 12"
