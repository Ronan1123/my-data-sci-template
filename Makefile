.PHONY: help install dev-install test format lint type-check clean jupyter docker-build docker-run all-checks

help:
	@echo "Data Science Project - Available Commands"
	@echo "=========================================="
	@echo "make install       - Install project and dependencies"
	@echo "make dev-install   - Install with development dependencies"
	@echo "make test          - Run tests with coverage"
	@echo "make format        - Format code with Black"
	@echo "make lint          - Lint code with Ruff"
	@echo "make type-check    - Run type checking with mypy"
	@echo "make clean         - Remove build artifacts and cache"
	@echo "make jupyter       - Start Jupyter notebook server"
	@echo "make all-checks    - Run format, lint, type-check, and test"
	@echo "make docker-build  - Build Docker image"
	@echo "make docker-run    - Run Docker container"

install:
	pip install -e .

dev-install:
	pip install -e ".[dev]"

test:
	pytest tests/ --cov=src --cov-report=html --cov-report=term-missing -v

format:
	black src/ tests/ scripts/

format-check:
	black --check src/ tests/ scripts/

lint:
	ruff check src/ tests/ scripts/

type-check:
	mypy src/

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .mypy_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name htmlcov -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name ".coverage" -delete
	rm -rf build/ dist/ *.egg-info

jupyter:
	jupyter notebook --ip=0.0.0.0 --no-browser --allow-root

jupyter-lab:
	jupyter lab --ip=0.0.0.0 --no-browser --allow-root

docker-build:
	docker build -t my-data-sci-project:latest .

docker-run:
	docker run -it -v $(PWD):/workspace my-data-sci-project:latest

all-checks: format lint type-check test
	@echo "All checks passed!"

.DEFAULT_GOAL := help
