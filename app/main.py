import os
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

import logging

from app.logging_config import configure_logging
from app.database import Base, engine, get_db
from app.routers import (
    analysis,
    analytics,
    auth,
    history,
    incidents,
    pages,
    recommendations,
)

if os.getenv("TESTING") != "1":
    Base.metadata.create_all(bind=engine)

configure_logging()

logger = logging.getLogger(__name__)

logger.info("Initializing ResolveAI application")
app = FastAPI(
    title="ResolveAI",
    description="AI-Powered Incident Management System",
    version="1.0.0",
    swagger_ui_parameters={"persistAuthorization": True},
)

BASE_DIR = Path(__file__).resolve().parent.parent


app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.include_router(incidents.router)
app.include_router(auth.router)
app.include_router(pages.router)
app.include_router(analytics.router)
app.include_router(analysis.router)
app.include_router(recommendations.router)
app.include_router(history.router)


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/login")


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {"status": "success", "message": "MySQL connected successfully"}

    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="Database connection failed")
