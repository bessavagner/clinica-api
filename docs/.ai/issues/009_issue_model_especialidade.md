# Model Especialidade (Specialty)

## Description

Create the `Especialidade` (Specialty) SQLModel to represent medical specialties that doctors can have. This model establishes a one-to-many relationship with doctors.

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

No `Especialidade` model exists. Medical specialties cannot be stored or referenced.

## Expected Behavior

A complete `Especialidade` model with:
- Base schema (`EspecialidadeBase`) for validation
- Table model (`Especialidade`) with database table
- Relationship to `Medico` model (one specialty has many doctors)
- Proper field definitions with indexes and constraints

## Implementation Steps

Create `app/models/especialidade.py`:

```python
"""
Especialidade (Specialty) model.
Represents medical specialties that doctors can have.
"""
from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

# Use TYPE_CHECKING to avoid circular imports
# The actual import happens at runtime, not during type checking
if TYPE_CHECKING:
    from app.models.medico import Medico


class EspecialidadeBase(SQLModel):
    """
    Base schema for Especialidade (Specialty).
    
    Contains fields that are common to both creation and reading.
    This is a Pydantic model (not a database table) used for validation.
    """
    nome: str = Field(
        index=True,  # Create database index for faster searches
        nullable=False,
        max_length=100,
        description="Name of the medical specialty",
    )


class Especialidade(EspecialidadeBase, table=True):
    """
    Especialidade (Specialty) database model.
    
    This is both a SQLModel table model and a Pydantic model.
    When table=True, SQLModel creates a database table for this model.
    
    Relationships:
    - medicos: List of Medico objects that have this specialty
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )

    # Relationship: one specialty can have many doctors
    # back_populates creates bidirectional relationship
    medicos: List["Medico"] = Relationship(
        back_populates="especialidade",
        sa_relationship_kwargs={"lazy": "selectin"},  # Load related objects efficiently
    )
```

## Acceptance Criteria

- [ ] `app/models/especialidade.py` created
- [ ] `EspecialidadeBase` schema class defined
- [ ] `nome` field with:
  - [ ] `index=True` for faster searches
  - [ ] `nullable=False`
  - [ ] `max_length=100`
- [ ] `Especialidade` table model defined with `table=True`
- [ ] `id` field as primary key
- [ ] Relationship to `Medico` defined with `back_populates`
- [ ] Relationship uses `lazy="selectin"` for efficient loading
- [ ] TYPE_CHECKING used to avoid circular imports
- [ ] Model can be imported and used

## Related Issues

- Depends on #008 (Define base model)
- Blocks #010 (Model Medico)
- Blocks #013 (Create schemas)
- Part of EPIC 3: Domain Modeling with SQLModel

## Labels

`task`, `epic-3`, `database`, `sqlmodel`, `priority: high`, `models`

## References

- [SQLModel Relationships](https://sqlmodel.tiangolo.com/tutorial/relationship-attributes/)
- [SQLModel Fields](https://sqlmodel.tiangolo.com/tutorial/fields/)
- [SQLModel Indexes](https://sqlmodel.tiangolo.com/tutorial/indexes/)

