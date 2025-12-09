# Patient and Doctor endpoints

## Description

Implement CRUD API endpoints for patients (`Paciente`) and doctors (`Medico`), including optional filtering by name and following the same pattern as specialty endpoints.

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

No API endpoints exist for managing patients and doctors. The models exist but cannot be accessed via API.

## Expected Behavior

Complete CRUD endpoints for both resources:

**Patient endpoints:**
- `GET /api/v1/pacientes/` - List all patients (with optional `nome` filter)
- `POST /api/v1/pacientes/` - Create a new patient
- `GET /api/v1/pacientes/{id}` - Get a specific patient
- `PATCH /api/v1/pacientes/{id}` - Update a patient
- `DELETE /api/v1/pacientes/{id}` - Delete a patient

**Doctor endpoints:**
- `GET /api/v1/medicos/` - List all doctors (with optional `nome` filter)
- `POST /api/v1/medicos/` - Create a new doctor
- `GET /api/v1/medicos/{id}` - Get a specific doctor
- `PATCH /api/v1/medicos/{id}` - Update a doctor
- `DELETE /api/v1/medicos/{id}` - Delete a doctor

**Note**: Pagination support will be added in EPIC 10.

## Implementation Steps

### Step 1: Create `app/api/v1/pacientes.py`

Follow the same pattern as `especialidades.py` but add:
- Optional `nome` query parameter for filtering in list endpoint
- Proper error handling for foreign key constraints

### Step 2: Create `app/api/v1/medicos.py`

Follow the same pattern but add:
- Optional `nome` query parameter for filtering in list endpoint
- Validation for `especialidade_id` foreign key
- Unique constraint validation for `crm` field

## Acceptance Criteria

### Patient Endpoints

- [ ] `app/api/v1/pacientes.py` created
- [ ] `GET /api/v1/pacientes/` with optional `nome` filter
- [ ] `POST /api/v1/pacientes/` creates patient
- [ ] `GET /api/v1/pacientes/{id}` retrieves patient
- [ ] `PATCH /api/v1/pacientes/{id}` updates patient
- [ ] `DELETE /api/v1/pacientes/{id}` deletes patient
- [ ] All endpoints return appropriate status codes
- [ ] 404 errors for non-existent patients

### Doctor Endpoints

- [ ] `app/api/v1/medicos.py` created
- [ ] `GET /api/v1/medicos/` with optional `nome` filter
- [ ] `POST /api/v1/medicos/` creates doctor
- [ ] `GET /api/v1/medicos/{id}` retrieves doctor
- [ ] `PATCH /api/v1/medicos/{id}` updates doctor
- [ ] `DELETE /api/v1/medicos/{id}` deletes doctor
- [ ] Validates `especialidade_id` exists
- [ ] Validates `crm` uniqueness
- [ ] All endpoints return appropriate status codes
- [ ] 404 errors for non-existent doctors

### General

- [ ] Routers included in `app/main.py`
- [ ] Endpoints accessible via `/docs`
- [ ] Follows same pattern as specialty endpoints

## Related Issues

- Depends on #017 (Specialty endpoints) - pattern reference
- Depends on #013 (Create schemas)
- Blocks #019 (Appointment endpoints)
- Blocks #021 (Patient creation and reading tests)
- Part of EPIC 6: API Endpoints (v1)

## Labels

`task`, `epic-6`, `api`, `endpoints`, `crud`, `priority: high`

## References

- [FastAPI Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
- [FastAPI CRUD Operations](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI Error Handling](https://fastapi.tiangolo.com/tutorial/handling-errors/)

