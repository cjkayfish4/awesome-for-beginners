PYTHONPATH := .github/scripts
export PYTHONPATH

.PHONY: validate test check stats render install

install:
	pip install -r .github/scripts/requirements.txt

validate:
	python3 .github/scripts/validate_data.py

test:
	pytest .github/scripts

check:
	python3 .github/scripts/afb_check.py

stats:
	python3 .github/scripts/report_data.py

render:
	python3 .github/scripts/render-readme.py
