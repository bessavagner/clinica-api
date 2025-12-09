# Implement pagination for list endpoints

## Description

Add pagination support to all list endpoints (`GET /pacientes/`, `GET /medicos/`, etc.) to handle large datasets efficiently and improve API performance.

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

List endpoints return all records without pagination. This could cause performance issues with large datasets.

## Expected Behavior

Pagination implemented with:
- Query parameters: `page` (default: 1), `page_size` (default: 10, max: 100)
- Paginated response with metadata: `items`, `total`, `page`, `page_size`, `total_pages`
- Reusable pagination utility function
- Applied to all list endpoints

## Implementation Steps

### Step 1: Create pagination schema

Create `app/schemas/pagination.py`:

```python
"""
Pagination schemas for API responses.
"""
from typing import Generic, TypeVar, List
from sqlmodel import SQLModel

T = TypeVar("T")


class PaginatedResponse(SQLModel, Generic[T]):
    """Generic paginated response schema."""
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int
```

### Step 2: Create pagination utility

Create `app/core/pagination.py` with:
- Function to calculate pagination parameters
- Function to create paginated response

### Step 3: Update list endpoints

Update all list endpoints to:
- Accept `page` and `page_size` query parameters
- Apply pagination to queries
- Return `PaginatedResponse`

## Acceptance Criteria

- [ ] `PaginatedResponse` schema created
- [ ] Pagination utility functions created
- [ ] All list endpoints support pagination:
  - [ ] `GET /api/v1/pacientes/`
  - [ ] `GET /api/v1/medicos/`
  - [ ] `GET /api/v1/especialidades/`
  - [ ] `GET /api/v1/agendamentos/`
- [ ] Default `page=1`, `page_size=10`
- [ ] Maximum `page_size=100` enforced
- [ ] Response includes:
  - [ ] `items` - List of results
  - [ ] `total` - Total count
  - [ ] `page` - Current page
  - [ ] `page_size` - Page size
  - [ ] `total_pages` - Total pages
- [ ] Pagination works correctly
- [ ] Backward compatible (can work without pagination params)

## Related Issues

- Depends on #017 (Specialty endpoints)
- Depends on #018 (Patient and Doctor endpoints)
- Depends on #019 (Appointment endpoints)
- Part of EPIC 10: Pagination and Ordering

## Labels

`task`, `epic-10`, `feature`, `api`, `pagination`, `performance`, `priority: medium`

## References

- [FastAPI Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
- [FastAPI Pagination](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/)
- [REST API Pagination Best Practices](https://www.moesif.com/blog/technical/api-design/REST-API-Design-Filtering-Sorting-and-Pagination/)

