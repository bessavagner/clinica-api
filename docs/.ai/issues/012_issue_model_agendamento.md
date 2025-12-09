# Model Agendamento (Appointment)

## Description

Create the `Agendamento` (Appointment) SQLModel to represent appointments between patients and doctors. Includes status tracking and scheduling information.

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

No `Agendamento` model exists. Appointments cannot be stored or managed in the system.

## Expected Behavior

A complete `Agendamento` model with:
- Base schema (`AgendamentoBase`) for validation
- Table model (`Agendamento`) with database table
- Foreign key relationships to `Paciente` and `Medico`
- Status enumeration (`StatusAgendamento`) for appointment states
- Indexed `data_hora` field for efficient date/time queries

## Implementation Steps

Create `app/models/agendamento.py`:

```python
"""
Agendamento (Appointment) model.
Represents appointments between patients and doctors.
Includes status tracking and scheduling information.
"""
from typing import Optional
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship
from app.models.paciente import Paciente
from app.models.medico import Medico


class StatusAgendamento(str, Enum):
    """
    Appointment status enumeration.
    
    Using str, Enum allows the values to be stored as strings in the database
    while providing type safety and validation in Python code.
    """
    AGENDADO = "agendado"  # Scheduled but not confirmed
    CONFIRMADO = "confirmado"  # Confirmed by patient
    CANCELADO = "cancelado"  # Cancelled
    REALIZADO = "realizado"  # Completed


class AgendamentoBase(SQLModel):
    """
    Base schema for Agendamento (Appointment).
    
    Contains fields for creating and updating an appointment.
    The data_hora field is indexed for efficient querying by date/time.
    """
    data_hora: datetime = Field(
        nullable=False,
        index=True,  # Create index for faster date/time queries
        description="Date and time of the appointment",
    )
    status: StatusAgendamento = Field(
        default=StatusAgendamento.AGENDADO,
        description="Current status of the appointment",
    )
    observacoes: Optional[str] = Field(
        default=None,
        description="Additional notes or observations about the appointment",
    )


class Agendamento(AgendamentoBase, table=True):
    """
    Agendamento (Appointment) database model.
    
    Represents the relationship between a patient and a doctor at a specific time.
    
    Relationships:
    - paciente: The patient for this appointment
    - medico: The doctor for this appointment
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )
    paciente_id: int = Field(
        foreign_key="paciente.id",  # Foreign key to paciente table
        nullable=False,
        description="Reference to the patient",
    )
    medico_id: int = Field(
        foreign_key="medico.id",  # Foreign key to medico table
        nullable=False,
        description="Reference to the doctor",
    )

    # Relationship: many appointments belong to one patient
    paciente: Optional[Paciente] = Relationship(
        back_populates="agendamentos",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    
    # Relationship: many appointments belong to one doctor
    medico: Optional[Medico] = Relationship(
        back_populates="agendamentos",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
```

## Acceptance Criteria

- [ ] `app/models/agendamento.py` created
- [ ] `StatusAgendamento` enum defined with values:
  - [ ] `AGENDADO = "agendado"`
  - [ ] `CONFIRMADO = "confirmado"`
  - [ ] `CANCELADO = "cancelado"`
  - [ ] `REALIZADO = "realizado"`
- [ ] `AgendamentoBase` schema class defined
- [ ] `data_hora` field with `index=True`, `nullable=False`
- [ ] `status` field with default `StatusAgendamento.AGENDADO`
- [ ] `observacoes` field as `Optional[str]`
- [ ] `Agendamento` table model defined with `table=True`
- [ ] `id` field as primary key
- [ ] `paciente_id` foreign key field
- [ ] `medico_id` foreign key field
- [ ] Relationships to `Paciente` and `Medico` with `back_populates`
- [ ] Model can be imported and used

## Related Issues

- Depends on #010 (Model Medico)
- Depends on #011 (Model Paciente)
- Blocks #013 (Create schemas)
- Blocks #014 (Appointment service)
- Blocks #016 (Appointment endpoints)
- Part of EPIC 3: Domain Modeling with SQLModel

## Labels

`task`, `epic-3`, `database`, `sqlmodel`, `priority: high`, `models`

## References

- [SQLModel Relationships](https://sqlmodel.tiangolo.com/tutorial/relationship-attributes/)
- [SQLModel Foreign Keys](https://sqlmodel.tiangolo.com/tutorial/relationships/)
- [SQLModel Indexes](https://sqlmodel.tiangolo.com/tutorial/indexes/)
- [Python Enums](https://docs.python.org/3/library/enum.html)

