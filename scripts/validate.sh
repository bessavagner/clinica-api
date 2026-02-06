#!/bin/bash
# Validation script to run before commits

set -e

echo "Running ruff..."
uv run ruff check .

echo "Running black check..."
uv run black --check .

echo "Running mypy..."
uv run mypy app tests

echo "Running tests..."
uv run pytest

echo "All checks passed!"
