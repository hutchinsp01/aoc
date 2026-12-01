help: 
	@echo "Commands:"
	@echo " - help: 	show this help"
	@echo " - new:		create a new file for today"
	@echo " - run:		run a solution, e.g. make run 2026 1"
	@echo " - readme: 	build the new readme with links"

setup: 
	@touch session.cookie
	@mkdir -p inputs
	@make help

new: 
	@python src/utils/new_file.py $(filter-out $@,$(MAKECMDGOALS))

run:
	@set -- $(filter-out $@,$(MAKECMDGOALS)); \
	if [ $$# -ne 2 ]; then echo "Usage: make run <year> <day>"; exit 1; fi; \
	day=$$2; [ $${#day} -eq 1 ] && day=0$$day; \
	uv run python -m src.$$1.$$day

readme:
	@python src/utils/build_md.py

# Prevent make from interpreting year/day arguments as targets
%:
	@: