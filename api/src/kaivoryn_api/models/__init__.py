"""ORM models package.

Importing this package ensures every model is registered with the
declarative `Base.metadata`, which is needed for:
  - Creating tables via `Base.metadata.create_all()`
  - Alembic migration autogeneration
"""

from kaivoryn_api.models.user import User

__all__ = ["User"]