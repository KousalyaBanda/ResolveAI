from datetime import date, timedelta

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.dependencies import get_current_user

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/overview", response_model=schemas.AnalyticsResponse)
def get_analytics(
    days: int = Query(default=7, ge=1, le=90),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    # 1. Role-based filtering

    query = db.query(models.Incident)

    if current_user.role != "admin":
        query = query.filter(models.Incident.user_id == current_user.id)

    # 2. Total incident count

    total = query.count()

    # 3. Status distribution

    status_results = (
        query.with_entities(models.Incident.status, func.count(models.Incident.id))
        .group_by(models.Incident.status)
        .all()
    )

    status_counts = dict(status_results)

    # 4. Severity distribution

    severity_results = (
        query.with_entities(models.Incident.severity, func.count(models.Incident.id))
        .group_by(models.Incident.severity)
        .all()
    )

    severity_counts = dict(severity_results)

    # 5. Individual counts

    open_count = status_counts.get("Open", 0)

    in_progress_count = status_counts.get("In Progress", 0)

    resolved_count = status_counts.get("Resolved", 0)

    closed_count = status_counts.get("Closed", 0)

    critical_count = severity_counts.get("Critical", 0)

    # 6. Resolution percentage

    resolution_rate = round((resolved_count / total) * 100, 2) if total > 0 else 0.0

    # 7. Severity distribution response

    severity_distribution = [
        {"label": severity, "count": severity_counts.get(severity, 0)}
        for severity in ["Low", "Medium", "High", "Critical"]
    ]

    # 8. Status distribution response

    status_distribution = [
        {"label": status, "count": status_counts.get(status, 0)}
        for status in ["Open", "In Progress", "Resolved", "Closed"]
    ]

    # 9. Calculate date range

    today = date.today()

    start_date = today - timedelta(days=days - 1)

    end_date = today + timedelta(days=1)

    # 10. Daily incident counts

    trend_results = (
        query.filter(
            models.Incident.created_at >= start_date,
            models.Incident.created_at < end_date,
        )
        .with_entities(
            func.date(models.Incident.created_at), func.count(models.Incident.id)
        )
        .group_by(func.date(models.Incident.created_at))
        .order_by(func.date(models.Incident.created_at))
        .all()
    )

    trend_counts = {str(day): count for day, count in trend_results}

    # 11. Include dates with zero incidents

    daily_trend = []

    for i in range(days):
        current_date = start_date + timedelta(days=i)

        date_string = current_date.isoformat()

        daily_trend.append(
            {"date": date_string, "count": trend_counts.get(date_string, 0)}
        )

    # 12. Return analytics response

    return {
        "total_incidents": total,
        "open_incidents": open_count,
        "in_progress_incidents": in_progress_count,
        "resolved_incidents": resolved_count,
        "closed_incidents": closed_count,
        "critical_incidents": critical_count,
        "resolution_rate": resolution_rate,
        "severity_distribution": severity_distribution,
        "status_distribution": status_distribution,
        "daily_trend": daily_trend,
    }
