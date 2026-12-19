from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.dependencies import get_current_user
from app.routers.incidents import get_authorized_incident
from app.services.historical_retrieval import find_similar_incidents

router = APIRouter(prefix="/history", tags=["Historical Incident Retrieval"])


# ==========================================
# SEARCH USING NEW INCIDENT DETAILS
# ==========================================


@router.post("/search", response_model=schemas.HistoricalSearchResponse)
def search_historical_incidents(
    incident: schemas.HistoricalSearchRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    results = find_similar_incidents(
        db=db,
        current_user=current_user,
        title=incident.title,
        description=incident.description,
        error_log=incident.error_log or "",
    )

    return {"total_matches": len(results), "similar_incidents": results}


# ==========================================
# SEARCH USING AN EXISTING INCIDENT
# ==========================================


@router.get("/{incident_id}/similar", response_model=schemas.HistoricalSearchResponse)
def get_similar_incidents(
    incident_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    incident = get_authorized_incident(incident_id, db, current_user)

    results = find_similar_incidents(
        db=db,
        current_user=current_user,
        title=incident.title,
        description=incident.description,
        error_log=incident.error_log or "",
        exclude_incident_id=incident.id,
    )

    return {"total_matches": len(results), "similar_incidents": results}
