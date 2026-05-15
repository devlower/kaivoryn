"""Pydantic schemas for the User resource.

These define the API contract: what the client sends and what it receives.
They are intentionally separate from the ORM model to allow the storage
schema and the API schema to evolve independently.
"""

import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    """Fields a client must provide when creating a user."""

    email: EmailStr = Field(
        description="Unique email address; used as the primary identifier."
    )
    full_name: str | None = Field(
        default=None,
        max_length=255,
        description="Display name. Optional.",
    )


class UserRead(BaseModel):
    """User representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: EmailStr
    full_name: str | None
    is_active: bool
    created_at: datetime