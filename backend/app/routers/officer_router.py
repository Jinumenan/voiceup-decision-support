from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.complaint import Complaint
from app.models.analysis_result import AnalysisResult
from app.services.gis_context_service import analyze_gis_context
from app.services.recurring_detection_service import detect_recurring_complaints
from app.services.officer_output_service import build_officer_output

router = APIRouter(prefix="/officer", tags=["Officer"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/complaint/{complaint_id}")
def officer_view(complaint_id: int, db: Session = Depends(get_db)):

    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        return {"error": "Complaint not found"}

    # Day 2 data
    gis_data = analyze_gis_context(complaint.latitude, complaint.longitude)
    recurring_data = detect_recurring_complaints(db, complaint.latitude, complaint.longitude)

    # Day 3 final officer output
    officer_output = build_officer_output(
        category=complaint.category,
        expanded_text=complaint.text_expanded,
        latitude=complaint.latitude,
        longitude=complaint.longitude,
        near_public_place=gis_data["near_public_place"],
        is_remote_area=gis_data["is_remote_area"],
        recurring_count=recurring_data["recurring_count"],
        is_recurring=recurring_data["is_recurring"],
        gis_summary=gis_data["gis_summary"]
    )

    # Save final result in DB (analysis_results)
    analysis = AnalysisResult(
        complaint_id=complaint.id,
        priority_level=officer_output["priority"]["priority_level"],
        priority_score=float(officer_output["priority"]["priority_score"]),
        track=officer_output["track"]["track"],
        near_public_place=gis_data["near_public_place"],
        is_remote_area=gis_data["is_remote_area"],
        gis_summary=gis_data["gis_summary"],
        recurring_count=recurring_data["recurring_count"],
        is_recurring=recurring_data["is_recurring"],
        explanation=str(officer_output["explanation"])
    )

    db.add(analysis)
    db.commit()

    return officer_output
