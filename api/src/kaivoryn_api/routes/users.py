"""User-related HTTP endpoints."""

import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from kaivoryn_api.database import get_session
from kaivoryn_api.models.user import User
from kaivoryn_api.schemas.user import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
)
async def create_user(
    payload: UserCreate,
    session: AsyncSession = Depends(get_session),
) -> User:
    """Create a user with the given email and (optional) full name.

    Returns 201 with the created user on success.
    Returns 409 if the email is already taken.
    """
    user = User(email=payload.email, full_name=payload.full_name)
    session.add(user)
    try:
        await session.flush()
    except IntegrityError:
        # Unique constraint violation on email
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with that email already exists.",
        )
    await session.refresh(user)
    return user


@router.get(
    "",
    response_model=list[UserRead],
    summary="List users",
)
async def list_users(
    session: AsyncSession = Depends(get_session),
) -> list[User]:
    """Return all users, ordered by creation time (newest first)."""
    result = await session.execute(
        select(User).order_by(User.created_at.desc())
    )
    return list(result.scalars().all())


@router.get(
    "/{user_id}",
    response_model=UserRead,
    summary="Get a user by ID",
)
async def get_user(
    user_id: uuid.UUID,
    session: AsyncSession = Depends(get_session),
) -> User:
    """Return a single user by UUID.

    Returns 404 if no user exists with that ID.
    """
    user = await session.get(User, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )
    return user