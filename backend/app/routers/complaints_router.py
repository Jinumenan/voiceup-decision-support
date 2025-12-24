from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.complaint_input import ComplaintInput
from app.models.complaint import Complaint
from app.services.text_expansion_service import expand_complaint_text

router = APIRouter(prefix="/complaints", tags=["Complaints"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/submit")
def submit_complaint(payload: ComplaintInput, db: Session = Depends(get_db)):

    expanded_text = (
        expand_complaint_text(payload.category, payload.text)
        if payload.expand_text
        else payload.text
    )


    complaint = Complaint(
        category=payload.category,
        text_original=payload.text,
        text_expanded=expanded_text,
        latitude=payload.latitude,
        longitude=payload.longitude
    )

    db.add(complaint)
    db.commit()
    db.refresh(complaint)

    return {
        "complaint_id": complaint.id,
        "message": "Complaint submitted successfully"
    }
