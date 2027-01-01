.PHONY: help sync lint format typecheck test check exp1 eval calibrate

help:
	@echo "Available commands:"
	@echo "  make sync       - Install/sync Python 3.12 virtualenv & dependencies"
	@echo "  make lint       - Run ruff linter & format check"
	@echo "  make format     - Auto-format code with ruff"
	@echo "  make typecheck  - Run strict static type checking with mypy"
	@echo "  make test       - Run offline unit & architecture tests"
	@echo "  make check      - Run all quality gates (lint + typecheck + test)"

sync:
	uv sync

lint:
	uv run ruff check src tests
	uv run ruff format --check src tests

format:
	uv run ruff check --fix src tests
	uv run ruff format src tests

typecheck:
	uv run mypy src tests

test:
	uv run pytest

check: lint typecheck test

# Experiment & evaluation entrypoints (implemented in Milestones 3-5)
exp1:
	uv run python experiments/exp1_cache_and_batching.py

eval:
	uv run python -m harness.eval.runner --reps 3

calibrate:
	uv run python -m harness.eval.calibrate_judge
