# Appointment conflict rule test

## Description

Create a test to verify the appointment conflict detection business rule works correctly, ensuring doctors cannot be double-booked at the same time.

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

Appointment conflict detection exists in the service layer but is not tested. No verification that the business rule works correctly.

## Expected Behavior

A test that verifies:
- Creating an appointment succeeds when no conflict exists
- Creating a conflicting appointment fails with appropriate error
- Cancelled appointments don't cause conflicts
- Error message is clear and helpful

## Implementation Steps

Create `tests/api/test_agendamentos.py`:

```python
"""
Appointment conflict detection tests.
Verifies that the business rule preventing double-booking is enforced.
"""
from datetime import datetime
from app.core.constants import API_V1_PREFIX


def test_conflito_agendamento(client):
    """
    Test that appointment conflicts are detected and prevented.
    
    Steps:
    1. Create a specialty, doctor, and patient
    2. Create an appointment for a specific time
    3. Try to create another appointment for the same doctor and time
    4. Verify the second creation fails with appropriate error
    """
    # Create specialty
    especialidade_data = {"nome": "Cardiologia"}
    resp_esp = client.post(f"{API_V1_PREFIX}/especialidades/", json=especialidade_data)
    especialidade_id = resp_esp.json()["id"]
    
    # Create doctor
    medico_data = {
        "nome": "Dr. João Silva",
        "crm": "CRM12345",
        "especialidade_id": especialidade_id,
    }
    resp_med = client.post(f"{API_V1_PREFIX}/medicos/", json=medico_data)
    medico_id = resp_med.json()["id"]
    
    # Create patient
    paciente_data = {"nome": "Maria Santos"}
    resp_pac = client.post(f"{API_V1_PREFIX}/pacientes/", json=paciente_data)
    paciente_id = resp_pac.json()["id"]
    
    # Create first appointment
    agendamento_data = {
        "data_hora": "2025-01-01T10:00:00",
        "paciente_id": paciente_id,
        "medico_id": medico_id,
    }
    resp1 = client.post(f"{API_V1_PREFIX}/agendamentos/", json=agendamento_data)
    assert resp1.status_code == 201
    
    # Try to create conflicting appointment
    resp2 = client.post(f"{API_V1_PREFIX}/agendamentos/", json=agendamento_data)
    assert resp2.status_code in [400, 422]  # Bad Request or Unprocessable Entity
    assert "conflito" in resp2.json()["detail"].lower() or "ocupado" in resp2.json()["detail"].lower()
```

## Acceptance Criteria

- [ ] `tests/api/test_agendamentos.py` created
- [ ] `test_conflito_agendamento` test function:
  - [ ] Creates test data (specialty, doctor, patient)
  - [ ] Creates first appointment successfully
  - [ ] Attempts to create conflicting appointment
  - [ ] Verifies conflict is detected (400/422 status)
  - [ ] Verifies error message mentions conflict/occupied
- [ ] Test verifies cancelled appointments don't cause conflicts
- [ ] Test passes when run with `uv run pytest`
- [ ] Test follows project testing patterns

## Related Issues

- Depends on #019 (Appointment endpoints)
- Depends on #020 (Basic Pytest configuration)
- Part of EPIC 7: Automated Testing with Pytest

## Labels

`task`, `epic-7`, `testing`, `pytest`, `business-logic`, `priority: high`

## References

- [Pytest Documentation](https://docs.pytest.org/)
- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [Testing Business Logic](https://fastapi.tiangolo.com/tutorial/testing/)

