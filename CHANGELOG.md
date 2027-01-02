# Changelog

All notable changes to **SkyGrievance Analyzer** are documented in this file.

## [1.0.7] - 2027-01-02
### Added
- Frequently Asked Questions guide (`docs/FAQ.md`) and link in `README.md`.
- AST-level entrypoint validation tests for `03_Source_Code/` (`tests/test_source_modules.py`).
- Updated `tests/test_docs.py` to verify `docs/FAQ.md`.

## [1.0.6] - 2027-01-01
### Added
- Troubleshooting guide (`docs/TROUBLESHOOTING.md`) and link in `README.md`.
- Pipeline runner stage validation test (`tests/test_runner.py`).
- Updated `tests/test_docs.py` to cover `QUICKSTART.md` and `TROUBLESHOOTING.md`.

## [1.0.5] - 2026-12-31
### Added
- Quickstart guide (`docs/QUICKSTART.md`) and link in `README.md`.
- Configuration and dependency manifest tests (`tests/test_config.py`).
- Repository and Issues URLs in `pyproject.toml`.

## [1.0.4] - 2026-12-30
### Added
- Model card summarizing evaluated classifiers and limitations (`docs/MODEL_CARD.md`).
- Documentation presence tests (`tests/test_docs.py`).
- `Makefile` with `install`, `pipeline`, `test`, and `lint` targets.
- Model Card link in `README.md`.

## [1.0.3] - 2026-12-29
### Added
- Pipeline architecture overview (`docs/ARCHITECTURE.md`).
- Data-quality invariant tests (`tests/test_data_quality.py`).
- Repository `CODEOWNERS` file (`.github/CODEOWNERS`).
- Documentation links in `README.md`.

## [1.0.2] - 2026-12-27
### Added
- GitHub issue chooser configuration (`.github/ISSUE_TEMPLATE/config.yml`).
- Dependabot configuration (`.github/dependabot.yml`) for weekly `pip` and `github-actions` updates.
- Notebook and deliverable validation tests (`tests/test_notebooks_and_reports.py`).
- Dataset schema reference (`docs/DATA_DICTIONARY.md`).

## [1.0.1] - 2026-12-26
### Added
- GitHub feature request issue template (`.github/ISSUE_TEMPLATE/feature_request.md`).
- EditorConfig settings (`.editorconfig`) for consistent formatting.
- Visualization and model report artifact tests (`tests/test_visualizations.py`).
- GitHub citation metadata (`CITATION.cff`).

## [1.0.0] - 2026-12-25
### Added
- Project metadata and pytest configuration (`pyproject.toml`).
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) for syntax checks and `pytest`.
- Smoke, schema, and evaluation-metrics tests in `tests/`.
- Repository governance files (`LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`).
- End-to-end pipeline runner (`run_pipeline.py`) and `03_Source_Code` package initialization.
- Team `B24-02` case study report front page (`06_Project_Report/Front_Page_B24-02.docx`).
