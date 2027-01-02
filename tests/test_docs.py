"""Tests verifying presence and non-emptiness of core project documentation."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

DOC_FILES = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "CITATION.cff",
    "docs/ARCHITECTURE.md",
    "docs/DATA_DICTIONARY.md",
    "docs/MODEL_CARD.md",
    "docs/QUICKSTART.md",
    "docs/TROUBLESHOOTING.md",
    "docs/FAQ.md",
]


def test_documentation_files_exist_and_non_empty() -> None:
    """Ensure all standard repository and technical docs exist and are non-empty."""
    for rel_path in DOC_FILES:
        doc_path = ROOT / rel_path
        assert doc_path.exists(), f"Missing documentation file: {rel_path}"
        assert doc_path.stat().st_size > 0, f"Empty documentation file: {rel_path}"
