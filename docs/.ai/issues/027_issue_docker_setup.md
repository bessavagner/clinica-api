# Docker and docker-compose setup

## Description

Containerize the application for easy deployment and development, including Dockerfile for the API and docker-compose.yml with PostgreSQL and API services.

## Type

- [x] Task
- [ ] Bug Report
- [x] Feature Request
- [ ] Enhancement
- [ ] Documentation
- [ ] Performance
- [ ] Security
- [ ] Refactoring
- [ ] Question

## Priority

- [ ] Critical (blocks development/production)
- [ ] High (should be addressed soon)
- [x] Medium (plan to address)
- [ ] Low (nice to have)

## Current Behavior

Application must be run manually with local PostgreSQL setup. No containerization for easy deployment.

## Expected Behavior

Complete Docker setup with:
- `Dockerfile` for the API application
- `docker-compose.yml` with PostgreSQL and API services
- Environment variable configuration for Docker
- `.dockerignore` file
- Documentation for deployment process

## Implementation Steps

### Step 1: Create `Dockerfile`

```dockerfile
FROM python:3.11-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Step 2: Create `docker-compose.yml`

```yaml
version: '3.8'

services:
  db:
    image: postgres:14
    environment:
      POSTGRES_USER: clinica
      POSTGRES_PASSWORD: clinica
      POSTGRES_DB: clinica_db
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  api:
    build: .
    environment:
      DATABASE_URL: postgresql+psycopg://clinica:clinica@db:5432/clinica_db
    ports:
      - "8000:8000"
    depends_on:
      - db
    command: >
      sh -c "uv run alembic upgrade head &&
             uv run uvicorn app.main:app --host 0.0.0.0 --port 8000"

volumes:
  postgres_data:
```

### Step 3: Create `.dockerignore`

Exclude unnecessary files from Docker build context.

## Acceptance Criteria

- [ ] `Dockerfile` created:
  - [ ] Uses Python 3.11-slim base image
  - [ ] Installs uv
  - [ ] Copies dependency files
  - [ ] Installs dependencies with `uv sync --frozen`
  - [ ] Copies application code
  - [ ] Exposes port 8000
  - [ ] Runs uvicorn command
- [ ] `docker-compose.yml` created:
  - [ ] PostgreSQL service configured
  - [ ] API service configured
  - [ ] Environment variables set
  - [ ] Volumes for data persistence
  - [ ] Depends_on relationship
  - [ ] Runs migrations on startup
- [ ] `.dockerignore` created
- [ ] Application can be built with `docker-compose build`
- [ ] Application can be run with `docker-compose up`
- [ ] Database migrations run automatically
- [ ] API accessible at http://localhost:8000

## Related Issues

- Depends on #015 (Create initial migration)
- Part of EPIC 12: Deployment

## Labels

`task`, `epic-12`, `deployment`, `docker`, `priority: medium`

## References

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [uv Docker Integration](https://docs.astral.sh/uv/)

