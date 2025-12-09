# Appointment service (conflict rule)

## Description

Implement the `AgendamentoService` class with business logic for appointment management, including conflict detection to prevent double-booking of doctors.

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

No service layer exists. Business logic would need to be implemented directly in API endpoints.

## Expected Behavior

A service class that:
- Checks for scheduling conflicts before creating appointments
- Prevents double-booking (same doctor, same time)
- Raises appropriate errors when conflicts are detected
- Separates business logic from API layer

## Implementation Steps

Create `app/services/agendamento_service.py`:

```python
"""
Agendamento (Appointment) service layer.
Contains business logic for appointment management, including conflict detection.
"""
from datetime import datetime
from sqlmodel import select, Session
from app.models.agendamento import Agendamento, AgendamentoBase, StatusAgendamento


class AgendamentoService:
    """
    Service class for appointment business logic.
    
    Encapsulates appointment-related operations and business rules.
    Separates business logic from API route handlers for better testability.
    """
    
    def __init__(self, session: Session) -> None:
        """
        Initialize service with a database session.
        
        Args:
            session: SQLModel database session for executing queries
        """
        self.session = session

    def _existe_conflito(
        self, medico_id: int, data_hora: datetime
    ) -> bool:
        """
        Check if there's a scheduling conflict for a doctor at a given time.
        
        A conflict exists if:
        - There's an appointment for the same doctor at the same time
        - The appointment is not cancelled
        
        Args:
            medico_id: ID of the doctor to check
            data_hora: Date and time to check for conflicts
            
        Returns:
            True if a conflict exists, False otherwise
        """
        stmt = (
            select(Agendamento)
            .where(Agendamento.medico_id == medico_id)
            .where(Agendamento.data_hora == data_hora)
            .where(Agendamento.status != StatusAgendamento.CANCELADO)
        )
        # Return True if any appointment matches the criteria
        return self.session.exec(stmt).first() is not None

    def criar_agendamento(
        self,
        agendamento: AgendamentoBase,
        paciente_id: int,
        medico_id: int
    ) -> Agendamento:
        """
        Create a new appointment with conflict validation.
        
        Business rules:
        - Cannot create appointment if doctor already has one at the same time
        - Automatically sets status to AGENDADO if not specified
        
        Args:
            agendamento: Appointment data (date, time, status, observations)
            paciente_id: ID of the patient
            medico_id: ID of the doctor
            
        Returns:
            Created Agendamento object with database-generated ID
            
        Raises:
            ValueError: If there's a scheduling conflict
        """
        # Check for conflicts before creating
        if self._existe_conflito(medico_id, agendamento.data_hora):
            raise ValueError(
                f"Horário já ocupado para este médico: {agendamento.data_hora}"
            )

        # Create new appointment instance
        novo = Agendamento(
            **agendamento.model_dump(),  # Copy fields from base schema
            paciente_id=paciente_id,
            medico_id=medico_id,
        )
        
        # Add to session and commit
        self.session.add(novo)
        self.session.commit()
        self.session.refresh(novo)  # Refresh to get database-generated fields
        
        return novo
```

## Acceptance Criteria

- [ ] `app/services/agendamento_service.py` created
- [ ] `AgendamentoService` class defined
- [ ] `__init__` method accepts `Session` parameter
- [ ] `_existe_conflito` private method implemented:
  - [ ] Checks for same doctor and same time
  - [ ] Excludes cancelled appointments
  - [ ] Returns boolean
- [ ] `criar_agendamento` method implemented:
  - [ ] Validates conflict before creating
  - [ ] Raises `ValueError` on conflict
  - [ ] Creates appointment instance
  - [ ] Commits to database
  - [ ] Returns created appointment
- [ ] Service can be instantiated and used
- [ ] Conflict detection works correctly

## Related Issues

- Depends on #012 (Model Agendamento)
- Blocks #019 (Appointment endpoints)
- Blocks #022 (Appointment conflict rule test)
- Part of EPIC 5: Service Layer and Business Rules

## Labels

`task`, `epic-5`, `service`, `business-logic`, `priority: high`

## References

- [FastAPI Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [SQLModel Queries](https://sqlmodel.tiangolo.com/tutorial/select/)
- [Service Layer Pattern](https://fastapi.tiangolo.com/tutorial/dependencies/)

