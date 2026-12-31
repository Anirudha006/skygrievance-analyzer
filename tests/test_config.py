"""Tests verifying project configuration and dependency manifests."""

from pathlib import Path
import tomllib


ROOT = Path(__file__).resolve().parent.parent


def test_pyproject_toml_valid() -> None:
    """Verify pyproject.toml parses and defines project metadata."""
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert data["project"]["name"] == "skygrievance-analyzer"
    assert "pytest" in data["tool"]


def test_requirements_txt_contains_core_packages() -> None:
    """Ensure core data science libraries are listed in requirements.txt."""
    reqs = (ROOT / "requirements.txt").read_text(encoding="utf-8").lower()
    for pkg in ("pandas", "numpy", "scikit-learn", "matplotlib", "seaborn", "streamlit"):
        assert pkg in reqs, f"Missing {pkg} in requirements.txt"
