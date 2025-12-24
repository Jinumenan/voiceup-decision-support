# backend/app/services/priority_scoring_service.py

def calculate_priority_score(
    text_severity: int,
    gis_severity: int,
    recurring_severity: int
) -> dict:
    """
    Combines text, GIS, and recurring severity into a final priority score (0–100)
    """

    total_score = text_severity + gis_severity + recurring_severity
    total_score = min(total_score, 100)

    return {
        "priority_score": total_score,
        "score_breakdown": {
            "text_severity": text_severity,
            "gis_severity": gis_severity,
            "recurring_severity": recurring_severity
        }
    }
