from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth, careers, profile, recommendations, resumes
from app.core.config import settings
from app.database import Base, engine

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0",
              description="Career guidance, resume skill extraction and explainable skill-gap matching API.")
origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])
for router in (auth.router, careers.router, profile.router, recommendations.router, resumes.router):
    app.include_router(router, prefix="/api/v1")

@app.get("/health", tags=["system"])
def health():
    return {"status":"ok","app":settings.app_name,"version":"0.1.0"}
