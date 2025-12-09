# Model Paciente (Patient)

## Description

Create the `Paciente` (Patient) SQLModel to represent patients in the clinic system. Each patient can have many appointments.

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

No `Paciente` model exists. Patients cannot be stored or referenced in the system.

## Expected Behavior

A complete `Paciente` model with:
- Base schema (`PacienteBase`) for validation
- Table model (`Paciente`) with database table
- Relationship to `Agendamento` (one patient has many appointments)
- Optional fields for flexible registration (data_nascimento, telefone)

## Implementation Steps

Create `app/models/paciente.py`:

```python
"""
Paciente (Patient) model.
Represents patients in the clinic system.
Each patient can have many appointments.
"""
from typing import Optional, List, TYPE_CHECKING
from datetime import date
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from app.models.agendamento import Agendamento


class PacienteBase(SQLModel):
    """
    Base schema for Paciente (Patient).
    
    Contains fields for creating and updating a patient.
    All fields except nome are optional to allow partial registration.
    """
    nome: str = Field(
        nullable=False,
        max_length=150,
        description="Patient's full name",
    )
    data_nascimento: Optional[date] = Field(
        default=None,
        description="Patient's date of birth",
    )
    telefone: Optional[str] = Field(
        default=None,
        max_length=20,
        description="Patient's phone number",
    )


class Paciente(PacienteBase, table=True):
    """
    Paciente (Patient) database model.
    
    Relationships:
    - agendamentos: List of appointments for this patient
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )

    # Relationship: one patient can have many appointments
    agendamentos: List["Agendamento"] = Relationship(
        back_populates="paciente",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
```

## Acceptance Criteria

- [ ] `app/models/paciente.py` created
- [ ] `PacienteBase` schema class defined
- [ ] `nome` field with `max_length=150`, `nullable=False`
- [ ] `data_nascimento` field as `Optional[date]`
- [ ] `telefone` field as `Optional[str]` with `max_length=20`
- [ ] `Paciente` table model defined with `table=True`
- [ ] `id` field as primary key
- [ ] Relationship to `Agendamento` with `back_populates`
- [ ] TYPE_CHECKING used to avoid circular imports
- [ ] Model can be imported and used

## Related Issues

- Depends on #008 (Define base model)
- Blocks #012 (Model Agendamento)
- Blocks #013 (Create schemas)
- Blocks #015 (Patient and Doctor endpoints)
- Part of EPIC 3: Domain Modeling with SQLModel

## Labels

`task`, `epic-3`, `database`, `sqlmodel`, `priority: high`, `models`

## References

- [SQLModel Relationships](https://sqlmodel.tiangolo.com/tutorial/relationship-attributes/)
- [SQLModel Fields](https://sqlmodel.tiangolo.com/tutorial/fields/)
- [SQLModel Date Fields](https://sqlmodel.tiangolo.com/tutorial/fields/)

