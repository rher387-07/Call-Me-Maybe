PYTHON = uv run python

.PHONY: run debug clean lint

run:
	$(PYTHON) -m src

debug:
	$(PYTHON) -m pdb -m src

clean:
	find . -type d \( -name "__pycache__" -o -name ".mypy_cache" -o -name ".pytest_cache" \) -prune -exec rm -rf {} +

lint:
	uv run flake8 src
	uv run mypy src