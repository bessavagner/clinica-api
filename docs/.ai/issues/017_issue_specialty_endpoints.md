# Specialty endpoints

## Description

Implement CRUD API endpoints for medical specialties (`Especialidade`), following FastAPI best practices with proper error handling, status codes, and response models.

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

No API endpoints exist for managing specialties. The `Especialidade` model exists but cannot be accessed via API.

## Expected Behavior

Complete CRUD endpoints for specialties:
- `GET /api/v1/especialidades/` - List all specialties
- `POST /api/v1/especialidades/` - Create a new specialty
- `GET /api/v1/especialidades/{id}` - Get a specific specialty
- `PATCH /api/v1/especialidades/{id}` - Update a specialty
- `DELETE /api/v1/especialidades/{id}` - Delete a specialty

## Implementation Steps

Create `app/api/v1/especialidades.py`:

```python
"""
Especialidade (Specialty) API endpoints.
Handles CRUD operations for medical specialties.
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from app.db.session import get_db
from app.core.constants import TAG_ESPECIALIDADES
from app.models.especialidade import Especialidade
from app.schemas.especialidade import EspecialidadeCreate, EspecialidadeRead, EspecialidadeUpdate

# Create router with tag for OpenAPI documentation
router = APIRouter(
    tags=[TAG_ESPECIALIDADES],
    prefix="/especialidades",  # Will be combined with API_V1_PREFIX in main.py
)


@router.get("/", response_model=List[EspecialidadeRead])
def listar_especialidades(session: Session = Depends(get_db)):
    """
    List all medical specialties.
    
    Returns:
        List of all specialties in the database
    """
    stmt = select(Especialidade)
    return session.exec(stmt).all()


@router.post(
    "/",
    response_model=EspecialidadeRead,
    status_code=status.HTTP_201_CREATED,
)
def criar_especialidade(
    payload: EspecialidadeCreate,
    session: Session = Depends(get_db),
):
    """
    Create a new medical specialty.
    
    Args:
        payload: Specialty data (name)
        session: Database session (injected by FastAPI)
        
    Returns:
        Created specialty with database-generated ID
        
    Raises:
        HTTPException: If specialty with same name already exists
    """
    # Validate payload and create model instance
    espec = Especialidade.model_validate(payload)
    
    # Add to database
    session.add(espec)
    session.commit()
    session.refresh(espec)
    
    return espec


@router.get("/{id}", response_model=EspecialidadeRead)
def obter_especialidade(id: int, session: Session = Depends(get_db)):
    """
    Get a specific specialty by ID.
    
    Args:
        id: Specialty ID
        session: Database session
        
    Returns:
        Specialty data
        
    Raises:
        HTTPException: 404 if specialty not found
    """
    especialidade = session.get(Especialidade, id)
    if not especialidade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Especialidade não encontrada"
        )
    return especialidade


@router.patch("/{id}", response_model=EspecialidadeRead)
def atualizar_especialidade(
    id: int,
    payload: EspecialidadeUpdate,
    session: Session = Depends(get_db),
):
    """
    Update an existing specialty.
    
    Args:
        id: Specialty ID
        payload: Updated specialty data
        session: Database session
        
    Returns:
        Updated specialty
        
    Raises:
        HTTPException: 404 if specialty not found
    """
    especialidade = session.get(Especialidade, id)
    if not especialidade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Especialidade não encontrada"
        )
    
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(especialidade, field, value)
    
    session.add(especialidade)
    session.commit()
    session.refresh(especialidade)
    
    return especialidade


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_especialidade(id: int, session: Session = Depends(get_db)):
    """
    Delete a specialty.
    
    Args:
        id: Specialty ID
        session: Database session
        
    Raises:
        HTTPException: 404 if specialty not found
    """
    especialidade = session.get(Especialidade, id)
    if not especialidade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Especialidade não encontrada"
        )
    
    session.delete(especialidade)
    session.commit()
    return None
```

## Acceptance Criteria

- [ ] `app/api/v1/especialidades.py` created
- [ ] Router created with proper tag and prefix
- [ ] `GET /api/v1/especialidades/` endpoint:
  - [ ] Returns list of all specialties
  - [ ] Uses `EspecialidadeRead` response model
- [ ] `POST /api/v1/especialidades/` endpoint:
  - [ ] Accepts `EspecialidadeCreate` payload
  - [ ] Returns `201 Created` status
  - [ ] Creates specialty in database
- [ ] `GET /api/v1/especialidades/{id}` endpoint:
  - [ ] Returns single specialty
  - [ ] Returns `404` if not found
- [ ] `PATCH /api/v1/especialidades/{id}` endpoint:
  - [ ] Accepts `EspecialidadeUpdate` payload
  - [ ] Updates only provided fields
  - [ ] Returns `404` if not found
- [ ] `DELETE /api/v1/especialidades/{id}` endpoint:
  - [ ] Deletes specialty
  - [ ] Returns `204 No Content`
  - [ ] Returns `404` if not found
- [ ] Router included in `app/main.py`
- [ ] Endpoints accessible via `/docs` (Swagger UI)

## Related Issues

- Depends on #013 (Create schemas)
- Depends on #015 (Create initial migration)
- Blocks #018 (Patient and Doctor endpoints)
- Blocks #020 (Patient creation and reading tests)
- Part of EPIC 6: API Endpoints (v1)

## Labels

`task`, `epic-6`, `api`, `endpoints`, `crud`, `priority: high`

## References

- [FastAPI CRUD Operations](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI Path Operations](https://fastapi.tiangolo.com/tutorial/path-params/)
- [FastAPI Response Models](https://fastapi.tiangolo.com/tutorial/response-model/)

