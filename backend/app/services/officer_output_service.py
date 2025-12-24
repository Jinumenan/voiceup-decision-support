from app.services.text_severity_service import calculate_text_severity
from app.services.gis_severity_service import calculate_gis_severity
from app.services.recurring_severity_service import calculate_recurring_severity
from app.services.priority_scoring_service import calculate_priority_score
from app.services.priority_level_service import determine_priority_level
from app.services.track_decision_service import determine_priority_track


def build_officer_output(
    category: str,
    expanded_text: str,
    latitude: float,
    longitude: float,
    near_public_place: bool,
    is_remote_area: bool,
    recurring_count: int,
    is_recurring: bool,
    gis_summary: str
) -> dict:
    # STEP 1: Text severity
    text_scores = calculate_text_severity(expanded_text)

    # STEP 2: GIS severity
    gis_scores = calculate_gis_severity(
        near_public_place=near_public_place,
        is_remote_area=is_remote_area
    )

    # STEP 3: Recurring severity
    recurring_scores = calculate_recurring_severity(recurring_count)

    # STEP 4: Final priority score
    score_result = calculate_priority_score(
        text_severity=text_scores["text_severity"],
        gis_severity=gis_scores["gis_severity"],
        recurring_severity=recurring_scores["recurring_severity"]
    )

    # STEP 5: Priority level
    level_result = determine_priority_level(score_result["priority_score"])

    # STEP 6: Track
    track_result = determine_priority_track(category, expanded_text, is_recurring)

    # Explanation list (Officer-friendly)
    explanation_points = []

    # Text-based reasons
    if text_scores["urgency_score"] >= 15:
        explanation_points.append("Text indicates high urgency.")
    if text_scores["impact_score"] >= 15:
        explanation_points.append("Text indicates high public impact.")
    if text_scores["frequency_score"] >= 10:
        explanation_points.append("Text indicates the issue is frequent or recurring.")

    # GIS reasons
    explanation_points.extend(gis_scores["gis_reasons"])
    explanation_points.append(gis_summary)

    # Recurring reason
    explanation_points.append(recurring_scores["recurring_reason"])

    # Recommended action time (simple)
    if level_result["priority_level"] == 1:
        action_time = "Immediate (0–24 hours)"
        risk_category = "Critical"
    elif level_result["priority_level"] == 2:
        action_time = "Soon (1–3 days)"
        risk_category = "Moderate"
    else:
        action_time = "Planned (within 1–2 weeks)"
        risk_category = "Low"

    return {
        "category": category,
        "complaint_text": expanded_text,
        "location": {"latitude": latitude, "longitude": longitude},

        "priority": {
            "priority_level": level_result["priority_level"],
            "priority_label": level_result["priority_label"],
            "priority_score": score_result["priority_score"],
            "score_breakdown": score_result["score_breakdown"],
            "risk_category": risk_category,
            "recommended_action_time": action_time
        },

        "track": {
            "track": track_result["track"],
            "reason": track_result["track_reason"]
        },

        "gis_context": {
            "near_public_place": near_public_place,
            "is_remote_area": is_remote_area,
            "gis_summary": gis_summary
        },

        "recurring": {
            "recurring_count": recurring_count,
            "is_recurring": is_recurring
        },

        "explanation": explanation_points
    }
