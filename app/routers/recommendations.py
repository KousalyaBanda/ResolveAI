from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.dependencies import get_current_user
from app.routers.incidents import get_authorized_incident
from app.services.recommendation import generate_recommendations

router = APIRouter(prefix="/recommendations", tags=["Troubleshooting Recommendations"])


# ==========================================
# PREVIEW TROUBLESHOOTING RECOMMENDATIONS
# ==========================================


@router.post("/preview", response_model=schemas.RecommendationResponse)
def preview_recommendations(
    incident: schemas.RecommendationRequest,
    current_user: models.User = Depends(get_current_user),
):

    result = generate_recommendations(
        title=incident.title,
        description=incident.description,
        error_log=incident.error_log or "",
        severity=incident.severity,
    )

    return result


# ==========================================
# RECOMMENDATIONS FOR EXISTING INCIDENT
# ==========================================


@router.get("/{incident_id}", response_model=schemas.RecommendationResponse)
def get_incident_recommendations(
    incident_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    incident = get_authorized_incident(incident_id, db, current_user)

    result = generate_recommendations(
        title=incident.title,
        description=incident.description,
        error_log=incident.error_log or "",
        severity=incident.severity,
    )

    return result
