# Configure environment variables with python-dotenv

## Description

Set up environment variable management using `python-dotenv` to avoid hard-coded configuration values. All application settings should be configurable via environment variables.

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

No environment variable configuration exists. Configuration values would need to be hard-coded.

## Expected Behavior

Environment variable management system in place with:
- `.env.example` file documenting all required environment variables
- `.env` file (gitignored) for local development
- Updated `.gitignore` to exclude `.env` files
- All configuration values loaded from environment variables

## Implementation Steps

### Step 1: Create `.env.example` file

Create `.env.example` with the following structure:

```bash
# Database configuration
DATABASE_URL=postgresql+psycopg://clinica:clinica@localhost:5432/clinica_db

# API configuration
API_TITLE=Clinic API
API_VERSION=0.1.0
API_PREFIX=/api
API_V1_PREFIX=/api/v1

# Server configuration
HOST=0.0.0.0
PORT=8000
DEBUG=false

# Health check endpoint
HEALTH_CHECK_PATH=/health
```

### Step 2: Create `.env` file (gitignored)

```bash
# Copy from .env.example and fill with actual values
cp .env.example .env
```

### Step 3: Update `.gitignore`

Ensure `.gitignore` includes:

```text
# Environment variables
.env
.env.local
.env.*.local
```

## Acceptance Criteria

- [ ] `.env.example` file created with all required variables documented
- [ ] `.env.example` includes:
  - [ ] Database configuration (`DATABASE_URL`)
  - [ ] API configuration (`API_TITLE`, `API_VERSION`, `API_PREFIX`, `API_V1_PREFIX`)
  - [ ] Server configuration (`HOST`, `PORT`, `DEBUG`)
  - [ ] Health check path (`HEALTH_CHECK_PATH`)
- [ ] `.env` file created (local copy, gitignored)
- [ ] `.gitignore` updated to exclude `.env`, `.env.local`, `.env.*.local`
- [ ] `.env.example` is committed to repository
- [ ] `.env` is NOT committed (verified in git status)

## Related Issues

- Depends on #002 (Initialize project with uv)
- Blocks #004 (Configure code quality tools)
- Blocks #005 (Define initial folder structure)
- Part of EPIC 1: Repository Bootstrap and Basic Infrastructure

## Labels

`task`, `epic-1`, `infrastructure`, `priority: critical`, `configuration`

## References

- [python-dotenv Documentation](https://github.com/theskumar/python-dotenv)
- [12-Factor App: Config](https://12factor.net/config)
- [FastAPI Settings](https://fastapi.tiangolo.com/advanced/settings/)

