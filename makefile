help: 
	@echo "Commands:"
	@echo " - help: 	show this help"
	@echo " - new:		create a new file for today"
	@echo " - run:		run a solution, e.g. make run 2026 1 [a|b] [test|real]"
	@echo " - example:	guess the example input from the puzzle page, e.g. make example 2026 1"
	@echo " - readme: 	build the new readme with links"

setup: 
	@touch session.cookie
	@mkdir -p inputs
	@make help

new: 
	@python src/utils/new_file.py $(filter-out $@,$(MAKECMDGOALS))

run:
	@set -- $(filter-out $@,$(MAKECMDGOALS)); \
	if [ $$# -lt 2 ]; then echo "Usage: make run <year> <day> [a|b] [test|real]"; exit 1; fi; \
	year=$$1; day=$$2; shift 2; [ $${#day} -eq 1 ] && day=0$$day; \
	uv run python -m src.$$year.$$day "$$@"

# Optional example download (src/utils/examples.py); delete this target to remove it
example:
	@set -- $(filter-out $@,$(MAKECMDGOALS)); \
	if [ $$# -ne 2 ]; then echo "Usage: make example <year> <day>"; exit 1; fi; \
	uv run python -m src.utils.examples $$1 $$2

readme:
	@python src/utils/build_md.py

# Prevent make from interpreting year/day/part/input arguments as targets
%:
	@: