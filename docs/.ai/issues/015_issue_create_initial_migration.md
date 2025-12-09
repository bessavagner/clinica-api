# Create initial migration

## Description

Generate and apply the initial Alembic migration to create all database tables (Especialidade, Medico, Paciente, Agendamento) based on the SQLModel models.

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

No database tables exist. Alembic is configured but no migrations have been generated or applied.

## Expected Behavior

Initial migration created and applied with:
- Migration file generated automatically from SQLModel models
- All tables created: `especialidade`, `medico`, `paciente`, `agendamento`
- Foreign key relationships established
- Indexes created where specified
- Migration applied to database successfully

## Prerequisites

- PostgreSQL database running and accessible
- Database URL configured in `.env`
- All SQLModel models defined (Especialidade, Medico, Paciente, Agendamento)

## Implementation Steps

### Step 1: Generate migration automatically

```bash
# Generate migration automatically from model changes
uv run alembic revision --autogenerate -m "create core tables"
```

### Step 2: Review generated migration

Review the generated migration file in `alembic/versions/` to ensure:
- All tables are created correctly
- Foreign keys are properly defined
- Indexes are included
- Column types match expectations

### Step 3: Apply migration to database

```bash
# Apply migration to database
uv run alembic upgrade head
```

## Acceptance Criteria

- [ ] Initial migration file generated via `alembic revision --autogenerate`
- [ ] Migration file includes creation of:
  - [ ] `especialidade` table
  - [ ] `medico` table with foreign key to `especialidade`
  - [ ] `paciente` table
  - [ ] `agendamento` table with foreign keys to `paciente` and `medico`
- [ ] Foreign key constraints properly defined
- [ ] Indexes created (e.g., `nome` on `especialidade`, `data_hora` on `agendamento`)
- [ ] Unique constraint on `crm` in `medico` table
- [ ] Migration applied successfully with `alembic upgrade head`
- [ ] Database tables verified to exist
- [ ] `alembic_version` table created (tracks current migration version)

## Related Issues

- Depends on #014 (Initialize Alembic)
- Depends on #012 (Model Agendamento) - all models must exist
- Blocks #016 (Specialty endpoints) - database must exist
- Part of EPIC 4: Alembic and Database Migrations

## Labels

`task`, `epic-4`, `database`, `alembic`, `migrations`, `priority: high`

## References

- [Alembic Autogenerate](https://alembic.sqlalchemy.org/en/latest/autogenerate.html)
- [Alembic Upgrade](https://alembic.sqlalchemy.org/en/latest/tutorial.html#create-a-migration-script)
- [SQLModel with Alembic](https://sqlmodel.tiangolo.com/tutorial/alembic/)

