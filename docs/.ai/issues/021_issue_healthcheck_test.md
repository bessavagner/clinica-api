# Health check test

## Description

Create the first test to verify the health check endpoint works correctly, establishing the testing pattern for the project.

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

- [x] Medium (plan to address)
- [ ] Critical (blocks development/production)
- [ ] High (should be addressed soon)
- [ ] Low (nice to have)

## Current Behavior

No tests exist. The health check endpoint exists but is not tested.

## Expected Behavior

A test that verifies:
- Health check endpoint returns `200 OK`
- Response contains expected `{"status": "ok"}` structure
- Endpoint is accessible

## Implementation Steps

Create `tests/test_healthcheck.py`:

```python
"""
Health check endpoint tests.
Verifies that the API is running and responding correctly.
"""
from app.core.constants import HEALTH_CHECK_PATH


def test_healthcheck(client):
    """
    Test the health check endpoint.
    
    Verifies:
    - Endpoint returns 200 status code
    - Response contains expected status message
    """
    response = client.get(HEALTH_CHECK_PATH)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

## Acceptance Criteria

- [ ] `tests/test_healthcheck.py` created
- [ ] `test_healthcheck` function defined
- [ ] Test uses `client` fixture
- [ ] Test verifies status code is `200`
- [ ] Test verifies response JSON matches `{"status": "ok"}`
- [ ] Test passes when run with `uv run pytest`
- [ ] Test follows project testing patterns

## Related Issues

- Depends on #020 (Basic Pytest configuration)
- Blocks #022 (Patient creation and reading tests)
- Part of EPIC 7: Automated Testing with Pytest

## Labels

`task`, `epic-7`, `testing`, `pytest`, `priority: medium`

## References

- [Pytest Documentation](https://docs.pytest.org/)
- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)

