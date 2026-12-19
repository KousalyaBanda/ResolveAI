from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy.orm import Session

from app import models

# ==========================================
# RETRIEVAL CONFIGURATION
# ==========================================

SIMILARITY_THRESHOLD = 0.20

MAX_RESULTS = 5

MAX_CANDIDATES = 500


# ==========================================
# COMBINE INCIDENT TEXT
# ==========================================


def build_incident_text(title, description, error_log=""):

    text = " ".join([title or "", description or "", error_log or ""])

    return " ".join(text.lower().split())


# ==========================================
# RETRIEVE AUTHORIZED HISTORICAL INCIDENTS
# ==========================================


def get_historical_incidents(
    db: Session, current_user: models.User, exclude_incident_id=None
):

    query = db.query(models.Incident).filter(
        models.Incident.status.in_(["Resolved", "Closed"])
    )

    # Developers can access only their own incidents

    if current_user.role != "admin":
        query = query.filter(models.Incident.user_id == current_user.id)

    # Exclude the incident currently being analyzed

    if exclude_incident_id is not None:
        query = query.filter(models.Incident.id != exclude_incident_id)

    return query.order_by(models.Incident.id.desc()).limit(MAX_CANDIDATES).all()


# ==========================================
# FIND SIMILAR HISTORICAL INCIDENTS
# ==========================================


def find_similar_incidents(
    db: Session,
    current_user: models.User,
    title: str,
    description: str,
    error_log: str = "",
    exclude_incident_id=None,
):

    # Step 1: Prepare the new incident text

    query_text = build_incident_text(title, description, error_log)

    if not query_text:
        return []

    # Step 2: Retrieve authorized incidents

    historical_incidents = get_historical_incidents(
        db, current_user, exclude_incident_id
    )

    if not historical_incidents:
        return []

    # Step 3: Prepare historical incident text

    historical_texts = [
        build_incident_text(incident.title, incident.description, incident.error_log)
        for incident in historical_incidents
    ]

    # Step 4: Create a retrieval vectorizer

    vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2), min_df=1)

    # Step 5: Convert historical text into vectors

    try:
        historical_vectors = vectorizer.fit_transform(historical_texts)

    except ValueError as error:
        if "empty vocabulary" in str(error).lower():
            return []

        raise

    # Step 6: Transform the new incident

    query_vector = vectorizer.transform([query_text])

    if query_vector.nnz == 0:
        return []

    # Step 7: Calculate cosine similarity

    similarity_scores = cosine_similarity(query_vector, historical_vectors)[0]

    # Step 8: Rank incidents by similarity

    ranked_indices = sorted(
        range(len(similarity_scores)),
        key=lambda index: similarity_scores[index],
        reverse=True,
    )

    results = []

    # Step 9: Filter and retrieve saved suggestions

    for index in ranked_indices:
        score = float(similarity_scores[index])

        if score < SIMILARITY_THRESHOLD:
            continue

        incident = historical_incidents[index]

        solutions = (
            db.query(models.Solution)
            .filter(models.Solution.incident_id == incident.id)
            .order_by(models.Solution.id.desc())
            .limit(5)
            .all()
        )

        saved_solutions = [
            {"suggestion": solution.suggestion, "source": solution.source}
            for solution in solutions
        ]

        results.append(
            {
                "incident_id": incident.id,
                "title": incident.title,
                "category": incident.category,
                "severity": incident.severity,
                "status": incident.status,
                "similarity_score": round(score, 4),
                "similarity_percentage": round(score * 100, 2),
                "solutions": saved_solutions,
            }
        )

        if len(results) >= MAX_RESULTS:
            break

    return results
