# Define base model (id, optional timestamps)

## Description

Create a base SQLModel class with common fields (id, created_at, updated_at) that can be inherited by all database models to ensure consistency and reduce code duplication.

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

No base model exists. Each model would need to define common fields individually.

## Expected Behavior

A reusable base model class (`TimestampedModel`) that provides:
- `id`: Primary key field (optional, auto-generated)
- `created_at`: Timestamp automatically set on creation
- `updated_at`: Optional timestamp for tracking updates

## Implementation Steps

Create `app/models/base.py`:

```python
"""
Base model with common fields for all database tables.
Provides id, created_at, and updated_at fields that can be inherited.
"""
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class TimestampedModel(SQLModel):
    """
    Base model with timestamp fields.
    
    All models that need timestamps should inherit from this class.
    Provides created_at (automatically set on creation) and updated_at
    (manually updated when record changes).
    """
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        nullable=False,
        description="Timestamp when the record was created",
    )
    updated_at: Optional[datetime] = Field(
        default=None,
        nullable=True,
        description="Timestamp when the record was last updated",
    )
```

**Note**: The base model doesn't include `id` as a field since SQLModel models typically define their own primary keys. Models can inherit from `TimestampedModel` and add their own `id` field.

## Acceptance Criteria

- [ ] `app/models/base.py` created
- [ ] `TimestampedModel` class defined
- [ ] `created_at` field with `default_factory=datetime.utcnow`
- [ ] `created_at` field is `nullable=False`
- [ ] `updated_at` field is `Optional[datetime]`
- [ ] `updated_at` field is `nullable=True`
- [ ] Both fields have descriptive docstrings
- [ ] Model can be imported and used by other models

## Related Issues

- Depends on #007 (Configure SQLModel engine and session)
- Blocks #009 (Model Especialidade)
- Blocks #010 (Model Medico)
- Blocks #011 (Model Paciente)
- Blocks #012 (Model Agendamento)
- Part of EPIC 3: Domain Modeling with SQLModel

## Labels

`task`, `epic-3`, `database`, `sqlmodel`, `priority: high`, `models`

## References

- [SQLModel Tutorial](https://sqlmodel.tiangolo.com/tutorial/)
- [SQLModel Fields](https://sqlmodel.tiangolo.com/tutorial/fields/)
- [SQLModel Relationships](https://sqlmodel.tiangolo.com/tutorial/relationship-attributes/)

