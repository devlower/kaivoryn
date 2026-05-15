"""FastAPI application entrypoint.

`create_app()` builds and returns the FastAPI instance. Splitting the
construction into a function (rather than a module-level `app = FastAPI()`)
makes the app easier to test — tests can build fresh instances with
different configuration without import-time side effects.
"""

from fastapi import FastAPI

from kaivoryn_api import __version__
from kaivoryn_api.routes import health, users


def create_app() -> FastAPI:
    """Build the FastAPI application and register all routes."""
    app = FastAPI(
        title="Kaivoryn API",
        description="Backend API for the Kaivoryn platform.",
        version=__version__,
    )

    app.include_router(health.router)
    app.include_router(users.router)

    return app


app = create_app()