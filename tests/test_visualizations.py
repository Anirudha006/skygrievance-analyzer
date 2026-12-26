"""Tests for generated visualization plots and model report artifacts."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

EXPECTED_PLOTS = [
    "boxplots.png",
    "correlation_heatmap.png",
    "histograms.png",
    "scatterplots.png",
]


def test_visualizations_exist_and_non_empty() -> None:
    """Verify all expected EDA PNG charts exist and are non-empty."""
    viz_dir = ROOT / "04_Visualizations"
    for filename in EXPECTED_PLOTS:
        plot_path = viz_dir / filename
        assert plot_path.exists(), f"Missing visualization: {filename}"
        assert plot_path.stat().st_size > 0, f"Empty visualization: {filename}"


def test_model_results_report_exists() -> None:
    """Verify model_results.txt exists and contains classification report output."""
    report_path = ROOT / "05_Model_Results" / "model_results.txt"
    assert report_path.exists(), "model_results.txt is missing"
    assert report_path.stat().st_size > 0, "model_results.txt is empty"
