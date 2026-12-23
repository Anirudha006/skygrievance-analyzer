"""Run the full SkyGrievance Analyzer pipeline: preprocessing, visualization, and model training."""

import subprocess
import sys


STEPS = [
    ("Data Preprocessing", ["03_Source_Code/data_preprocessing.py"]),
    ("Visualization Generation", ["03_Source_Code/visualization.py"]),
    ("Model Training & Evaluation", ["03_Source_Code/model_training.py"]),
]


def main() -> None:
    """Execute each pipeline stage sequentially and stop on error."""
    for name, cmd in STEPS:
        print(f"=== Running {name} ===")
        subprocess.run([sys.executable, *cmd], check=True)
    print("=== Pipeline completed successfully ===")


if __name__ == "__main__":
    main()
