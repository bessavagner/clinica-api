# Model Medico (Doctor)

## Description

Create the `Medico` (Doctor) SQLModel to represent doctors in the clinic system. Each doctor belongs to one specialty and can have many appointments.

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

No `Medico` model exists. Doctors cannot be stored or referenced in the system.

## Expected Behavior

A complete `Medico` model with:
- Base schema (`MedicoBase`) for validation
- Table model (`Medico`) with database table
- Foreign key relationship to `Especialidade`
- Relationship to `Agendamento` (one doctor has many appointments)
- Unique constraint on CRM (medical license number)

## Implementation Steps

Create `app/models/medico.py`:

```python
"""
Medico (Doctor) model.
Represents doctors in the clinic system.
Each doctor belongs to one specialty and can have many appointments.
"""
from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship
from app.models.especialidade import Especialidade

if TYPE_CHECKING:
    from app.models.agendamento import Agendamento


class MedicoBase(SQLModel):
    """
    Base schema for Medico (Doctor).
    
    Contains fields for creating and updating a doctor.
    CRM (Conselho Regional de Medicina) is unique per doctor.
    """
    nome: str = Field(
        nullable=False,
        max_length=150,
        description="Doctor's full name",
    )
    crm: str = Field(
        nullable=False,
        unique=True,  # Ensure no duplicate CRM numbers
        max_length=20,
        description="Medical license number (CRM)",
    )


class Medico(MedicoBase, table=True):
    """
    Medico (Doctor) database model.
    
    Relationships:
    - especialidade: The specialty this doctor belongs to
    - agendamentos: List of appointments for this doctor
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )
    especialidade_id: int = Field(
        foreign_key="especialidade.id",  # Foreign key to especialidade table
        nullable=False,
        description="Reference to the doctor's specialty",
    )

    # Relationship: many doctors belong to one specialty
    especialidade: Optional[Especialidade] = Relationship(
        back_populates="medicos",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    
    # Relationship: one doctor can have many appointments
    agendamentos: List["Agendamento"] = Relationship(
        back_populates="medico",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
```

## Acceptance Criteria

- [ ] `app/models/medico.py` created
- [ ] `MedicoBase` schema class defined
- [ ] `nome` field with `max_length=150`, `nullable=False`
- [ ] `crm` field with:
  - [ ] `unique=True` constraint
  - [ ] `max_length=20`
  - [ ] `nullable=False`
- [ ] `Medico` table model defined with `table=True`
- [ ] `id` field as primary key
- [ ] `especialidade_id` foreign key field
- [ ] Relationship to `Especialidade` with `back_populates`
- [ ] Relationship to `Agendamento` with `back_populates`
- [ ] TYPE_CHECKING used to avoid circular imports
- [ ] Model can be imported and used

## Related Issues

- Depends on #009 (Model Especialidade)
- Blocks #012 (Model Agendamento)
- Blocks #013 (Create schemas)
- Blocks #016 (Appointment endpoints)
- Part of EPIC 3: Domain Modeling with SQLModel

## Labels

`task`, `epic-3`, `database`, `sqlmodel`, `priority: high`, `models`

## References

- [SQLModel Relationships](https://sqlmodel.tiangolo.com/tutorial/relationship-attributes/)
- [SQLModel Foreign Keys](https://sqlmodel.tiangolo.com/tutorial/relationships/)
- [SQLModel Unique Constraints](https://sqlmodel.tiangolo.com/tutorial/fields/)

