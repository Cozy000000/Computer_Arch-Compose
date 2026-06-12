PYTHON ?= python3
DAY ?= 1
LAB ?= cache

.PHONY: help doctor lesson check test test-rv32i test-pipeline benchmark grade clean

help:
	@printf '%s\n' \
	  'make doctor' \
	  'make lesson DAY=1' \
	  'make check DAY=1' \
	  'make test' \
	  'make benchmark LAB=cache|ooo|numa|false-sharing|roofline' \
	  'make grade'

doctor:
	@$(PYTHON) tools/doctor/doctor.py

lesson:
	@$(PYTHON) tools/autograder/course.py lesson --day $(DAY)

check:
	@$(PYTHON) tools/autograder/course.py check --day $(DAY)

test: test-rv32i test-pipeline
	@$(PYTHON) -m unittest discover -s tools -p 'test_*.py'

test-rv32i:
	@cd projects/rv32i-emulator && $(PYTHON) -m unittest discover -s tests -v

test-pipeline:
	@$(PYTHON) projects/rv32i-pipeline-cpu/tests/test_pipeline_model.py

benchmark:
	@$(PYTHON) tools/experiment-runner/run.py --lab $(LAB)

grade:
	@$(PYTHON) tools/autograder/course.py grade

clean:
	@find . -type d -name __pycache__ -prune -exec rm -rf {} +
	@find labs/machine-labs -type f \( -name '*.bin' -o -name '*.csv' -o -name '*.json' \) -delete

