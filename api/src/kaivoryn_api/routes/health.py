"""Health-check endpoints.

These are used by orchestrators (Docker, Kubernetes, load balancers) and
monitoring systems to verify the service is alive and ready to serve traffic.
Kept intentionally minimal so they answer fast and depend on nothing.
"""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str]:
    """Return a basic liveness signal.

    A 200 response from this endpoint means: the process is running and
    the web framework is responding to requests. It does NOT mean the
    database is reachable — that will live at /health/ready later.
    """
    return {"status": "ok"}