# Write README with setup instructions

## Description

Create comprehensive README documentation with setup instructions, development workflow, and usage guidelines for the Clinic Appointment Management API.

## Type

- [x] Task
- [ ] Bug Report
- [ ] Feature Request
- [ ] Enhancement
- [x] Documentation
- [ ] Performance
- [ ] Security
- [ ] Refactoring
- [ ] Question

## Priority

- [x] Medium (plan to address)
- [ ] Critical (blocks development/production)
- [ ] High (should be addressed soon)
- [ ] Low (nice to have)

## Current Behavior

README exists but may be incomplete. Need comprehensive setup and usage documentation.

## Expected Behavior

Complete README with:
- Project description
- Requirements (Python 3.11+, PostgreSQL, uv)
- Setup instructions using `uv`
- Environment variables setup
- Migration workflow (Alembic)
- How to run tests
- How to run development server
- API documentation links

## Implementation Steps

Update `README.md` with:

```markdown
# Clinic Appointment Management API

API for managing clinic appointments, patients, doctors, and specialties.

## Requirements

- Python 3.11+
- PostgreSQL 14+
- uv (Python package manager)

## Setup

1. Install uv: https://docs.astral.sh/uv/getting-started/installation/

2. Clone the repository:
   ```bash
   git clone <repository-url>
   cd clinica-api
   ```

3. Initialize project and install dependencies:
   ```bash
   uv sync
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. Run migrations:
   ```bash
   uv run alembic upgrade head
   ```

6. Start the development server:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

## Development

- Run tests: `uv run pytest`
- Run linting: `uv run ruff check .`
- Format code: `uv run black .`
- Type checking: `uv run mypy app tests`
- Run all checks: `./scripts/validate.sh`

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
```

## Acceptance Criteria

- [ ] README.md updated with:
  - [ ] Project description
  - [ ] Requirements section
  - [ ] Setup instructions
  - [ ] Environment variables setup
  - [ ] Migration workflow
  - [ ] Development commands
  - [ ] Testing instructions
  - [ ] API documentation links
- [ ] All commands use `uv run` prefix
- [ ] Instructions are clear and complete
- [ ] README follows markdown best practices

## Related Issues

- Depends on #002 (Initialize project with uv)
- Depends on #015 (Create initial migration)
- Part of EPIC 8: Documentation and Developer Experience (DX)

## Labels

`task`, `epic-8`, `documentation`, `readme`, `priority: medium`

## References

- [Markdown Guide](https://www.markdownguide.org/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

