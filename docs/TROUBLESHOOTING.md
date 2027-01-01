# Troubleshooting

Common setup and execution issues when running **SkyGrievance Analyzer** locally.

## `ModuleNotFoundError` when running scripts or tests

- Ensure dependencies are installed in your active Python environment:
  ```powershell
  python -m pip install -r requirements.txt
  ```
- Run tests from the repository root using `python -m pytest -v` so `pyproject.toml` (`pythonpath = ["."]`) is picked up.

## Missing `01_Dataset/cleaned_dataset.csv`

- Run the preprocessing stage first (or run the full pipeline):
  ```powershell
  python 03_Source_Code/data_preprocessing.py
  ```

## PowerShell command chaining errors

- Windows PowerShell 5.1 does not support `&&`; separate sequential commands with `;` or run `python run_pipeline.py`.
