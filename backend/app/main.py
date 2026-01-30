from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.settings import get_settings
from app.api.routes import router as api_router
from app.db.base import Base
from app.db.session import engine


def create_app() -> FastAPI:
    settings = get_settings()

    Base.metadata.create_all(bind=engine)

    app = FastAPI(
        title="AI Resume Analyzer API",
        version="1.0.0",
    )

    cors_origins = [o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()]
    allow_all_origins = not cors_origins
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins if cors_origins else ["*"],
        allow_credentials=not allow_all_origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router, prefix="/api")
    return app


app = create_app()


@app.get("/")
def root():
    return {"status": "ok"}
