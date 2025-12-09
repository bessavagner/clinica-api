# Configure code quality tools (ruff, black, mypy) and pre-commit hooks

## Description

Set up automated code quality enforcement using ruff (linting), black (formatting), mypy (type checking), and pre-commit hooks to ensure consistent code style and catch errors before commits.

## Type

- [x] Task
- [ ] Bug Report
- [ ] Feature Request
- [ ] Enhancement
- [ ] Documentation
- [ ] Performance
- [ ] Security
- [ ] Refactoring
- [ ] Question

## Priority

- [x] High (should be addressed soon)
- [ ] Critical (blocks development/production)
- [ ] Medium (plan to address)
- [ ] Low (nice to have)

## Current Behavior

No code quality tools configured. Code style and quality checks are manual.

## Expected Behavior

Automated code quality enforcement with:
- Ruff configured for linting with appropriate rule sets
- Black configured for code formatting
- MyPy configured for type checking
- Pre-commit hooks installed and configured
- Validation script for running all checks

## Implementation Steps

### Step 1: Configure ruff in `pyproject.toml`

```toml
[tool.ruff]
# Enable common rule sets
select = ["E", "F", "I", "N", "W", "UP"]
ignore = []

# Line length (matches black default)
line-length = 88

# Exclude common directories
exclude = [
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "alembic/versions",
]

[tool.ruff.per-file-ignores]
# Allow long lines in tests
"tests/**/*.py" = ["E501"]
```

### Step 2: Configure black in `pyproject.toml`

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

### Step 3: Configure mypy in `pyproject.toml`

```toml
[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = false
ignore_missing_imports = true

# Exclude alembic versions from type checking
exclude = [
    "alembic/versions/.*",
]
```

### Step 4: Set up pre-commit hooks

Create `.pre-commit-config.yaml`:

```yaml
repos:
  # General file checks
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-json
      - id: check-toml

  # Ruff for linting
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.1.9
    hooks:
      - id: ruff
        args: [--fix, --exit-non-zero-on-fix]

  # Black for formatting
  - repo: https://github.com/psf/black
    rev: 24.2.0
    hooks:
      - id: black
        language_version: python3.11

  # MyPy for type checking
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.8.0
    hooks:
      - id: mypy
        additional_dependencies: [types-all]
        args: [--ignore-missing-imports]
```

Install pre-commit hooks:

```bash
# Install pre-commit hooks
uv run pre-commit install

# Test the hooks
uv run pre-commit run --all-files
```

### Step 5: Add validation script

Create `scripts/validate.sh`:

```bash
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
```

Make it executable:

```bash
chmod +x scripts/validate.sh
```

## Acceptance Criteria

- [ ] Ruff configured in `pyproject.toml` with appropriate rules
- [ ] Black configured in `pyproject.toml` with line length 88
- [ ] MyPy configured in `pyproject.toml` for Python 3.11
- [ ] `.pre-commit-config.yaml` created with all hooks
- [ ] Pre-commit hooks installed via `uv run pre-commit install`
- [ ] Pre-commit hooks tested successfully
- [ ] `scripts/validate.sh` created and executable
- [ ] Validation script runs all checks (ruff, black, mypy, pytest)
- [ ] All tools can be run individually:
  - [ ] `uv run ruff check .`
  - [ ] `uv run black --check .`
  - [ ] `uv run mypy app tests`

## Related Issues

- Depends on #002 (Initialize project with uv)
- Blocks #005 (Define initial folder structure)
- Part of EPIC 1: Repository Bootstrap and Basic Infrastructure

## Labels

`task`, `epic-1`, `infrastructure`, `priority: high`, `code-quality`, `tooling`

## References

- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [Black Documentation](https://black.readthedocs.io/)
- [MyPy Documentation](https://mypy.readthedocs.io/)
- [Pre-commit Framework](https://pre-commit.com/)
- [FastAPI Code Style](https://fastapi.tiangolo.com/tutorial/)

