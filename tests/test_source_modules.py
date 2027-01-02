"""AST-level checks for source modules in 03_Source_Code/."""

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

EXPECTED_ENTRYPOINTS = {
    "data_preprocessing.py": "preprocess_data",
    "visualization.py": "generate_all_visualizations",
    "model_training.py": "train_and_export_results",
}


def test_source_modules_parse_and_define_entrypoints() -> None:
    """Verify each source module parses cleanly and defines its main function."""
    src_dir = ROOT / "03_Source_Code"
    for filename, func_name in EXPECTED_ENTRYPOINTS.items():
        path = src_dir / filename
        assert path.exists(), f"Missing source module: {filename}"
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        defined_funcs = {
            node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)
        }
        assert func_name in defined_funcs, f"{func_name} not defined in {filename}"
