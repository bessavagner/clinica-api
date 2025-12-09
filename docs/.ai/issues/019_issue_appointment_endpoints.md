# Appointment endpoints

## Description

Implement API endpoints for managing appointments (`Agendamento`), including conflict validation using `AgendamentoService`, filtering capabilities, and status management.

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

No API endpoints exist for managing appointments. The `Agendamento` model and service exist but cannot be accessed via API.

## Expected Behavior

Complete API endpoints for appointments:
- `POST /api/v1/agendamentos/` - Create appointment (with conflict validation)
- `GET /api/v1/agendamentos/` - List appointments with filters
- `GET /api/v1/agendamentos/{id}` - Get specific appointment
- `PATCH /api/v1/agendamentos/{id}/status` - Change appointment status
- `DELETE /api/v1/agendamentos/{id}` - Cancel appointment (soft delete)

## Implementation Steps

Create `app/api/v1/agendamentos.py` with:

1. **POST endpoint**: Use `AgendamentoService.criar_agendamento()` for conflict validation
2. **GET list endpoint**: Support filters:
   - `medico_id` - Filter by doctor
   - `paciente_id` - Filter by patient
   - `data_inicio` - Filter by start date
   - `data_fim` - Filter by end date
   - `status` - Filter by status
3. **GET by ID**: Retrieve single appointment
4. **PATCH status**: Update appointment status only
5. **DELETE**: Soft delete by setting status to `CANCELADO`

## Acceptance Criteria

- [ ] `app/api/v1/agendamentos.py` created
- [ ] `POST /api/v1/agendamentos/` endpoint:
  - [ ] Uses `AgendamentoService` for conflict validation
  - [ ] Returns `400` or `422` on conflict
  - [ ] Creates appointment on success
  - [ ] Returns `201 Created`
- [ ] `GET /api/v1/agendamentos/` endpoint:
  - [ ] Supports `medico_id` filter
  - [ ] Supports `paciente_id` filter
  - [ ] Supports `data_inicio` filter
  - [ ] Supports `data_fim` filter
  - [ ] Supports `status` filter
  - [ ] Returns filtered list
- [ ] `GET /api/v1/agendamentos/{id}` endpoint:
  - [ ] Returns single appointment
  - [ ] Returns `404` if not found
- [ ] `PATCH /api/v1/agendamentos/{id}/status` endpoint:
  - [ ] Updates status only
  - [ ] Validates status enum value
  - [ ] Returns `404` if not found
- [ ] `DELETE /api/v1/agendamentos/{id}` endpoint:
  - [ ] Sets status to `CANCELADO` (soft delete)
  - [ ] Returns `204 No Content`
  - [ ] Returns `404` if not found
- [ ] Router included in `app/main.py`
- [ ] Endpoints accessible via `/docs`

## Related Issues

- Depends on #016 (Appointment service)
- Depends on #018 (Patient and Doctor endpoints)
- Blocks #022 (Appointment conflict rule test)
- Part of EPIC 6: API Endpoints (v1)

## Labels

`task`, `epic-6`, `api`, `endpoints`, `business-logic`, `priority: high`

## References

- [FastAPI Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
- [FastAPI Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [FastAPI Error Handling](https://fastapi.tiangolo.com/tutorial/handling-errors/)

