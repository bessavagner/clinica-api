# Git Workflow and Commit Conventions

## Commit Message Format

**Use Conventional Commits format (short, no emojis):**

- Format: `<type>(<scope>): <description>`
- Keep descriptions concise and clear (aim for ≤72 characters)
- No emojis in commit messages
- Use present tense ("add" not "added")
- Optional scope in parentheses for component/area

### Commit Types

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, no logic changes)
- `refactor:` - Code refactoring (no behavior change)
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks (dependencies, config, etc.)
- `perf:` - Performance improvements
- `ci:` - CI/CD changes

### Examples

```
feat(patient): add patient search by name filter
fix(appointment): prevent double-booking conflicts
docs(api): update endpoint documentation with query parameters
refactor(service): simplify appointment conflict detection logic
test(patient): add unit tests for patient service
chore(deps): update fastapi and sqlmodel to latest versions
perf(db): add composite indexes for appointment queries
```

### ❌ Wrong Examples

```
❌ feat: Added patient search 🎉
❌ fix: fixed bugs
❌ git commit -m "updates"
❌ feat: add search and fix bugs and update docs
❌ feat(patient): add patient search functionality that allows users to filter patients by name, email, and phone number with pagination support
```

### ✅ Correct Examples

```
✅ feat(patient): add patient search by name filter
✅ fix(appointment): prevent double-booking conflicts
✅ docs(api): update endpoint documentation with query parameters
✅ refactor(service): simplify appointment conflict detection logic
```

## When to Commit

**Commit only after validation passes:**

1. Run `uv run ruff check .` (linting)
2. Run `uv run black --check .` (formatting)
3. Run `uv run mypy app tests` (type checking)
4. Run `uv run pytest` (tests)
5. Or run `./scripts/validate.sh` (all checks)
6. Then commit

**Never commit:**

- ❌ With failing tests
- ❌ With linting errors (ruff)
- ❌ With type errors (mypy)
- ❌ With formatting issues (black)
- ❌ Without running validation

## What to Include/Exclude

### ✅ Always Do

- **Group related files**: Add files that belong to the same feature/fix together
- **Be specific**: Use `git add <file1> <file2> <file3>` for related changes
- **Ask before adding .md files**: Always ask user before staging markdown files (especially in `docs/.ai/`)
- **Review changes**: Use `git status` and `git diff` before committing

### ❌ Never Do

- ❌ `git add -A` or `git add .` (too broad, includes unintended files)
- ❌ Commit unrelated changes together
- ❌ Commit without reviewing what's being added
- ❌ Commit .md files without asking user first (especially `docs/.ai/` files)
- ❌ Commit generated files (`.venv/`, `__pycache__/`, `*.pyc`, etc.)
- ❌ Commit sensitive files (`.env`, secrets, credentials, etc.)
- ❌ Commit Alembic migration files without reviewing them

### File Grouping Examples

**✅ Good - Related files grouped:**

```bash
# Feature: Add patient search endpoint
git add app/api/v1/pacientes.py
git add app/schemas/paciente.py
git add tests/api/test_pacientes.py
git commit -m "feat(patient): add patient search by name filter"
```

**❌ Bad - Unrelated files together:**

```bash
# Don't do this
git add app/api/v1/pacientes.py
git add app/api/v1/auth.py
git add alembic/versions/abc123_add_users.py
git commit -m "feat: various updates"
```

**✅ Good - Single feature, multiple related files:**

```bash
# Feature: Appointment conflict detection
git add app/services/agendamento_service.py
git add app/models/agendamento.py
git add tests/services/test_agendamento_service.py
git commit -m "feat(appointment): add conflict detection service"
```

**✅ Good - Database migration:**

```bash
# Migration: Add appointment status enum
git add alembic/versions/abc123_add_status_enum.py
git commit -m "feat(db): add appointment status enum field"
```

## Branch Naming Conventions

**Format:** `<type>/<descriptive-name>`

### Branch Types

- `feat/` - Feature branches
- `fix/` - Bug fix branches
- `docs/` - Documentation branches
- `refactor/` - Refactoring branches
- `test/` - Test-related branches
- `chore/` - Maintenance branches

### Examples

```
feat/patient-search-functionality
feat/appointment-conflict-detection
fix/appointment-double-booking-bug
fix/authentication-token-validation
docs/api-documentation-update
refactor/service-layer-cleanup
test/add-patient-service-tests
chore/update-dependencies
chore/alembic-migration-setup
```

### Branch Naming Rules

- Use kebab-case (lowercase with hyphens)
- Be descriptive but concise
- Match the commit message when possible
- No emojis or special characters

## Pre-Commit Checklist

Before committing, verify:

1. ✅ `uv run ruff check .` passes (linting)
2. ✅ `uv run black --check .` passes (formatting)
3. ✅ `uv run mypy app tests` passes (type checking)
4. ✅ `uv run pytest` passes (tests)
5. ✅ Or `./scripts/validate.sh` passes (all checks)
6. ✅ Only related files are staged
7. ✅ No sensitive files (`.env`, secrets) are staged
8. ✅ No generated files (`.venv/`, `__pycache__/`, `*.pyc`) are staged
9. ✅ Commit message follows convention
10. ✅ Changes are reviewed (`git diff --staged`)

## Workflow Example

```bash
# 1. Make changes
# ... edit files ...

# 2. Check status
git status

# 3. Review changes
git diff

# 4. Stage related files only
git add app/api/v1/pacientes.py
git add app/schemas/paciente.py
git add tests/api/test_pacientes.py

# 5. Run validation
./scripts/validate.sh
# Or individually:
# uv run ruff check .
# uv run black --check .
# uv run mypy app tests
# uv run pytest

# 6. If validation passes, commit
git commit -m "feat(patient): add patient search by name filter"

# 7. Push to branch
git push origin feat/patient-search-functionality
```

## Markdown Files (.md)

**Special handling for markdown files:**

- **Always ask user** before staging `.md` files
- Markdown files in `docs/.ai/` follow specific numbering conventions:
  - Plans: `docs/.ai/plans/[NNN]_plan_*.md`
  - Issues: `docs/.ai/issues/[NNN]_issue_*.md`
  - Reports: `docs/.ai/reports/[NNN]_report_*.md`
  - Summaries: `docs/.ai/summaries/[NNN]_summary_*.md`
- Documentation changes should be intentional, not accidental
- Review markdown changes carefully before committing

**Example:**

```
# Before staging docs/.ai/issues/028_issue_new_feature.md
# Ask: "Should I include docs/.ai/issues/028_issue_new_feature.md in this commit?"
```

## Python-Specific Considerations

### Alembic Migrations

- Always review generated migration files before committing
- Test migrations both up and down (`alembic upgrade head` and `alembic downgrade -1`)
- Include migration file and related model changes in the same commit when possible

### Environment Files

- Never commit `.env` files
- Always commit `.env.example` (template file)
- Verify `.gitignore` excludes `.env` files

### Virtual Environment

- Never commit `.venv/` or `venv/` directories
- `uv` manages virtual environments automatically
- Dependencies are tracked in `pyproject.toml` and `uv.lock`

### Type Checking

- Run `mypy` before committing
- Fix type errors or add `# type: ignore` comments with justification
- Alembic migration files are excluded from type checking (configured in `pyproject.toml`)

## Verification Steps

1. Check commit message follows convention (`<type>(<scope>): <description>`)
2. Verify only related files are staged
3. Verify validation passes before committing (`./scripts/validate.sh`)
4. Verify branch name follows convention (`<type>/<descriptive-name>`)
5. Verify no sensitive files are staged (`.env`, secrets)
6. Verify no generated files are staged (`.venv/`, `__pycache__/`, `*.pyc`)
7. Verify markdown files were approved by user (especially `docs/.ai/` files)
8. Verify Alembic migrations were reviewed if included

---

_These conventions ensure consistent, readable git history and prevent accidental commits._

