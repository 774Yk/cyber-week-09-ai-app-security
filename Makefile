.PHONY: test lint security analyze

test:
	python -m unittest discover -s tests -v

lint:
	python -m compileall -q aiguard tools tests
	python -m py_compile aiguard/*.py tools/*.py tests/*.py

security:
	python tools/security_checks.py

analyze:
	python -m aiguard.cli sample-data/prompts.json
