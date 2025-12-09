# Patient creation and reading tests

## Description

Create comprehensive tests for patient API endpoints, including creation, listing, and reading operations to ensure the API works correctly.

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

Patient endpoints exist but are not tested. No verification that they work correctly.

## Expected Behavior

Complete test coverage for patient endpoints:
- Test creating a patient
- Test listing patients
- Test reading a specific patient
- Test updating a patient
- Test deleting a patient
- Test error cases (404, validation errors)

## Implementation Steps

Create `tests/api/test_pacientes.py`:

```python
"""
Patient API endpoint tests.
Tests CRUD operations for the patient resource.
"""
from app.core.constants import API_V1_PREFIX


def test_criar_e_listar_paciente(client):
    """
    Test creating and listing a patient.
    
    Steps:
    1. Create a new patient via POST
    2. Verify patient was created with correct data
    3. List all patients via GET
    4. Verify the created patient appears in the list
    """
    # Create patient payload
    payload = {
        "nome": "Maria da Silva",
        "telefone": "85999999999",
    }
    
    # Create patient
    resp = client.post(f"{API_V1_PREFIX}/pacientes/", json=payload)
    assert resp.status_code == 201  # Created
    
    # Verify response data
    data = resp.json()
    assert data["id"] > 0  # ID should be generated
    assert data["nome"] == payload["nome"]
    assert data["telefone"] == payload["telefone"]
    
    # List all patients
    resp_list = client.get(f"{API_V1_PREFIX}/pacientes/")
    assert resp_list.status_code == 200  # OK
    
    # Verify patient appears in list
    pacientes = resp_list.json()
    assert any(p["nome"] == payload["nome"] for p in pacientes)
```

Add additional tests for:
- Getting a specific patient by ID
- Updating a patient
- Deleting a patient
- Error cases (404, invalid data)

## Acceptance Criteria

- [ ] `tests/api/test_pacientes.py` created
- [ ] Test for creating patient:
  - [ ] Verifies `201 Created` status
  - [ ] Verifies response contains created patient data
  - [ ] Verifies ID is generated
- [ ] Test for listing patients:
  - [ ] Verifies `200 OK` status
  - [ ] Verifies created patient appears in list
- [ ] Test for getting specific patient:
  - [ ] Verifies `200 OK` for existing patient
  - [ ] Verifies `404` for non-existent patient
- [ ] Test for updating patient:
  - [ ] Verifies update works
  - [ ] Verifies only provided fields are updated
- [ ] Test for deleting patient:
  - [ ] Verifies deletion works
  - [ ] Verifies `404` for non-existent patient
- [ ] All tests pass with `uv run pytest`

## Related Issues

- Depends on #018 (Patient and Doctor endpoints)
- Depends on #020 (Basic Pytest configuration)
- Part of EPIC 7: Automated Testing with Pytest

## Labels

`task`, `epic-7`, `testing`, `pytest`, `priority: high`

## References

- [Pytest Documentation](https://docs.pytest.org/)
- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)

