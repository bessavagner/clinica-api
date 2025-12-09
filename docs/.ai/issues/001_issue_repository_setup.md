# Create repository and project conventions

## Description

Set up the Git repository infrastructure for the Clinic Appointment Management API project, establishing collaboration workflows, conventions, and repository structure.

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

- [x] Critical (blocks development/production)
- [ ] High (should be addressed soon)
- [ ] Medium (plan to address)
- [ ] Low (nice to have)

## Current Behavior

No repository exists yet. Project needs to be initialized with proper Git configuration and collaboration workflows.

## Expected Behavior

A fully configured Git repository ready for team collaboration with:
- Proper `.gitignore` for Python projects
- Branch and PR conventions documented
- GitHub repository configured with appropriate settings
- Branch protection rules (if applicable)

## Implementation Steps

1. Create GitHub repository `clinica-api`
2. Initialize local Git repository
3. Add comprehensive `.gitignore` for Python projects including:
   - Virtual environments (`.venv/`, `venv/`, `ENV/`, `env/`)
   - Python cache (`__pycache__/`, `*.py[cod]`, `*$py.class`)
   - Environment variables (`.env`, `.env.local`, `.env.*.local`)
   - IDE files (`.vscode/`, `.idea/`, `*.swp`, `*.swo`)
   - Testing artifacts (`.pytest_cache/`, `.coverage`, `htmlcov/`)
   - Alembic cache (`alembic/versions/*.pyc`)
4. Create initial `README.md` with:
   - Project description
   - Branch naming convention (e.g., `feature/...`, `fix/...`, `docs/...`)
   - PR workflow and conventions
   - Contribution guidelines
5. Configure GitHub repository settings:
   - Set default branch (typically `main`)
   - Configure branch protection rules (if applicable)
   - Set up issue and PR templates (optional)

## Acceptance Criteria

- [ ] GitHub repository `clinica-api` created
- [ ] Local Git repository initialized
- [ ] `.gitignore` file includes all Python-specific patterns
- [ ] `.gitignore` excludes `.env` files and sensitive data
- [ ] `README.md` documents branch/PR conventions
- [ ] Branch protection rules configured (if applicable)
- [ ] Repository is ready for initial commit

## Related Issues

- Blocks #002 (Initialize project with uv)
- Part of EPIC 1: Repository Bootstrap and Basic Infrastructure

## Labels

`task`, `epic-1`, `infrastructure`, `priority: critical`, `good first issue`

## References

- [GitHub Gitignore Templates](https://github.com/github/gitignore)
- [Python Gitignore](https://github.com/github/gitignore/blob/main/Python.gitignore)
- [GitHub Branch Protection Rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

