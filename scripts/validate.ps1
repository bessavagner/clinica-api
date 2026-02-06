Write-Host "Running ruff..."
uv run ruff check .

Write-Host "Running black check..."
uv run black --check .

Write-Host "Running mypy..."
uv run mypy app tests

Write-Host "Running tests..."
uv run pytest

Write-Host "All checks passed!"
