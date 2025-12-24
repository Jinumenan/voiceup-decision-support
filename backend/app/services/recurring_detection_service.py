from geopy.distance import geodesic
from sqlalchemy.orm import Session
from app.models.complaint import Complaint

DISTANCE_THRESHOLD_METERS = 200
RECURRING_THRESHOLD_COUNT = 3

def detect_recurring_complaints(db: Session, latitude: float, longitude: float) -> dict:
    current = (latitude, longitude)

    all_complaints = db.query(Complaint).all()
    count = 0

    for c in all_complaints:
        d = geodesic(current, (c.latitude, c.longitude)).meters
        if d <= DISTANCE_THRESHOLD_METERS:
            count += 1

    return {
        "recurring_count": count,
        "is_recurring": count >= RECURRING_THRESHOLD_COUNT
    }
