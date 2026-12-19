from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.dependencies import get_current_user
from app.services.hybrid_classification import hybrid_analyze_incident

router = APIRouter(prefix="/incidents", tags=["Incidents"])


@router.post("/", response_model=schemas.IncidentResponse, status_code=201)
def create_incident(
    incident: schemas.IncidentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    # Perform hybrid analysis

    result = hybrid_analyze_incident(
        incident.title, incident.description, incident.error_log
    )

    # Create incident

    new_incident = models.Incident(
        **incident.model_dump(), user_id=current_user.id, category=result["category"]
    )

    try:
        db.add(new_incident)

        db.flush()

        # Save troubleshooting recommendation

        solution = models.Solution(
            incident_id=new_incident.id,
            suggestion=result["suggestion"],
            source=result["source"],
        )

        db.add(solution)

        db.commit()

    except Exception:
        db.rollback()

        raise

    db.refresh(new_incident)

    return new_incident


# GET ALL INCIDENTS


@router.get("/", response_model=list[schemas.IncidentResponse])
def get_incidents(
    db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)
):
    query = db.query(models.Incident)

    if current_user.role != "admin":
        query = query.filter(models.Incident.user_id == current_user.id)

    return query.all()


@router.get("/{incident_id}", response_model=schemas.IncidentResponse)
def get_incident(
    incident_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return get_authorized_incident(incident_id, db, current_user)


@router.put("/{incident_id}", response_model=schemas.IncidentResponse)
def replace_incident(
    incident_id: int,
    incident_update: schemas.IncidentReplace,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    incident = get_authorized_incident(incident_id, db, current_user)

    try:
        for key, value in incident_update.model_dump().items():
            setattr(incident, key, value)

        refresh_classification(incident, db)

        db.commit()

    except Exception:
        db.rollback()
        raise

    db.refresh(incident)

    return incident


@router.patch("/{incident_id}", response_model=schemas.IncidentResponse)
def update_incident(
    incident_id: int,
    incident_update: schemas.IncidentUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    incident = get_authorized_incident(incident_id, db, current_user)

    update_data = incident_update.model_dump(exclude_unset=True)

    try:
        for key, value in update_data.items():
            if value is None and key != "error_log":
                raise HTTPException(status_code=422, detail=f"{key} cannot be null")

            setattr(incident, key, value)

        # Reclassify only when incident text changes
        if any(key in update_data for key in ["title", "description", "error_log"]):
            refresh_classification(incident, db)

        db.commit()

    except Exception:
        db.rollback()
        raise

    db.refresh(incident)

    return incident


def get_authorized_incident(incident_id: int, db: Session, current_user: models.User):
    incident = (
        db.query(models.Incident).filter(models.Incident.id == incident_id).first()
    )

    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")

    if current_user.role != "admin" and incident.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You cannot access this incident")

    return incident


def refresh_classification(incident, db):

    result = hybrid_analyze_incident(
        incident.title, incident.description, incident.error_log or ""
    )

    incident.category = result["category"]

    # Remove previous automated recommendations
    db.query(models.Solution).filter(
        models.Solution.incident_id == incident.id,
        models.Solution.source.in_(["rule_based", "machine_learning", "hybrid"]),
    ).delete(synchronize_session=False)

    # Store updated recommendation
    solution = models.Solution(
        incident_id=incident.id,
        suggestion=result["suggestion"],
        source=result["source"],
    )

    db.add(solution)


# ==============================
# AUTOMATIC RECLASSIFICATION
# ==============================


def refresh_classification(incident, db):

    result = hybrid_analyze_incident(
        incident.title, incident.description, incident.error_log
    )

    # Update incident category
    incident.category = result["category"]

    # Remove outdated rule-based solutions
    db.query(models.Solution).filter(
        models.Solution.incident_id == incident.id,
        models.Solution.source == "rule_based",
    ).delete(synchronize_session=False)

    # Create updated solution
    solution = models.Solution(
        incident_id=incident.id,
        suggestion=result["suggestion"],
        source=result["source"],
    )

    db.add(solution)


@router.delete("/{incident_id}")
def delete_incident(
    incident_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    incident = get_authorized_incident(incident_id, db, current_user)

    db.delete(incident)
    db.commit()

    return {"message": "Incident deleted successfully"}
