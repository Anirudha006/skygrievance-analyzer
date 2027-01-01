"""Tests verifying the pipeline runner script and its referenced stages."""

from pathlib import Path
import importlib


ROOT = Path(__file__).resolve().parent.parent


def test_run_pipeline_steps_exist() -> None:
    """Verify every stage script referenced by run_pipeline.py exists."""
    runner = importlib.import_module("run_pipeline")
    assert hasattr(runner, "STEPS") and len(runner.STEPS) == 3
    for _name, cmd in runner.STEPS:
        script_path = ROOT / cmd[0]
        assert script_path.exists(), f"Missing pipeline stage script: {cmd[0]}"
