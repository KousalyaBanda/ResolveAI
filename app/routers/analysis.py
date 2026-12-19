from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.dependencies import get_current_user
from app.routers.incidents import get_authorized_incident
from app.services.hybrid_classification import hybrid_analyze_incident

router = APIRouter(prefix="/analysis", tags=["Incident Analysis"])


# Analyze incident before saving


@router.post("/preview", response_model=schemas.AnalysisResponse)
def preview_analysis(
    incident: schemas.AnalysisRequest,
    current_user: models.User = Depends(get_current_user),
):

    return hybrid_analyze_incident(
        incident.title, incident.description, incident.error_log
    )


# Retrieve saved incident recommendations


@router.get("/{incident_id}/solutions", response_model=list[schemas.SolutionResponse])
def get_solutions(
    incident_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    incident = get_authorized_incident(incident_id, db, current_user)

    solutions = (
        db.query(models.Solution)
        .filter(models.Solution.incident_id == incident.id)
        .order_by(models.Solution.id.desc())
        .all()
    )

    return solutions
