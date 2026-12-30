.PHONY: install pipeline test lint

install:
	python -m pip install -r requirements.txt

pipeline:
	python run_pipeline.py

test:
	python -m pytest -v

lint:
	python -m compileall -q 03_Source_Code run_pipeline.py tests
