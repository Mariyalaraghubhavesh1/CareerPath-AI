from collections import defaultdict, deque
from time import monotonic

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api.routes import auth, careers, profile, recommendations, resumes
from app.core.config import settings
from app.database import Base, engine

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

# Lightweight per-process protection for the single-instance Free deployment.
# For multiple instances, replace this with a shared Redis-backed limiter.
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
    # Startup validation has already checked production JWT configuration.
    return {"status": "ok", "app": settings.app_name, "version": "0.1.0"}
