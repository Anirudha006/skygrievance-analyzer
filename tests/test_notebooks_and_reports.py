"""Tests for Jupyter notebooks and project report/presentation deliverables."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

EXPECTED_NOTEBOOKS = [
    "01_Problem_Definition_and_Data_Collection.ipynb",
    "02_Data_Preparation.ipynb",
    "03_Statistical_Analysis.ipynb",
    "04_Exploratory_Data_Analysis.ipynb",
    "05_Feature_Engineering_and_Selection.ipynb",
    "06_Machine_Learning.ipynb",
    "07_Model_Evaluation.ipynb",
    "08_Interpretation_and_Conclusion.ipynb",
]


def test_notebooks_are_valid_json() -> None:
    """Verify all 8 modular notebooks exist and parse as valid nbformat JSON."""
    nb_dir = ROOT / "02_Jupyter_Notebooks"
    for name in EXPECTED_NOTEBOOKS:
        nb_path = nb_dir / name
        assert nb_path.exists(), f"Missing notebook: {name}"
        data = json.loads(nb_path.read_text(encoding="utf-8"))
        assert "cells" in data and len(data["cells"]) > 0, f"Notebook has no cells: {name}"
        assert "nbformat" in data, f"Missing nbformat in {name}"


def test_report_and_presentation_exist() -> None:
    """Verify report and presentation deliverables exist and are non-empty."""
    deliverables = [
        ROOT / "06_Project_Report" / "Mini_Project_Report.pdf",
        ROOT / "06_Project_Report" / "Mini_Project_Report.docx",
        ROOT / "06_Project_Report" / "Front_Page_B24-02.docx",
        ROOT / "07_Presentation" / "Mini_Project_Presentation.pptx",
    ]
    for path in deliverables:
        assert path.exists(), f"Missing deliverable: {path.name}"
        assert path.stat().st_size > 0, f"Empty deliverable: {path.name}"
