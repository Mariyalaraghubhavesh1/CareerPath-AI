from collections import defaultdict, deque
from time import monotonic

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text
from app.api.routes import auth, careers, profile, recommendations, resumes
from app.core.config import settings
from app.database import Base, engine

# Temporary bootstrap for this starter project. A versioned migration system is
# still required before production schema changes; see SECURITY.md.
Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0",
              description="Career guidance, resume skill extraction and explainable skill-gap matching API.")

origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

# Lightweight per-process protection for a single instance. Not distributed.
_auth_attempts = defaultdict(deque)
_AUTH_LIMIT = 10
_AUTH_WINDOW_SECONDS = 60


@app.middleware("http")
async def security_controls(request: Request, call_next):
    if request.url.path in {"/api/v1/auth/login", "/api/v1/auth/register"}:
        client_ip = request.client.host if request.client else "unknown"
        bucket = _auth_attempts[(client_ip, request.url.path)]
        now = monotonic()
        while bucket and now - bucket[0] >= _AUTH_WINDOW_SECONDS:
            bucket.popleft()
        if len(bucket) >= _AUTH_LIMIT:
            return JSONResponse(
                status_code=429,
                content={"detail": "Too many authentication attempts. Please try again shortly."},
                headers={"Retry-After": str(_AUTH_WINDOW_SECONDS)},
            )
        bucket.append(now)

    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    if settings.environment.strip().lower() in {"production", "prod"}:
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response


for router in (auth.router, careers.router, profile.router, recommendations.router, resumes.router):
    app.include_router(router, prefix="/api/v1")


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok", "app": settings.app_name, "version": "0.1.0"}


@app.get("/ready", tags=["system"])
def readiness():
    # Do not reveal connection strings or database error details in public output.
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except Exception:
        return JSONResponse(status_code=503, content={"status": "not_ready", "database": "unavailable"})
    return {"status": "ready", "database": "connected"}
