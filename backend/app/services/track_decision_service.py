
def determine_priority_track(
    category: str,
    expanded_text: str,
    is_recurring: bool
) -> dict:
    """
    Returns Planning Track or Operational Track based on category + complaint meaning.
    """

    text = expanded_text.lower()
    category = category.lower().strip()

    # Planning keywords (long-term needs)
    planning_keywords = [
        "need new", "construct", "build", "new road", "road should be built",
        "upgrade", "widen", "permanent solution", "drainage needed",
        "need more bins", "need bin", "collection point", "waste collection center"
    ]

    # Operational keywords (immediate/maintenance)
    operational_keywords = [
        "not collected", "missed pickup", "overflow", "clean immediately",
        "blocked", "garbage blocks", "remove garbage", "maintenance",
        "still incomplete", "work not completed"
    ]

    # Decide track
    if any(k in text for k in planning_keywords):
        track = "Planning"
        reason = "Complaint indicates a long-term infrastructure requirement."
    elif any(k in text for k in operational_keywords):
        track = "Operational"
        reason = "Complaint indicates an immediate operational or maintenance issue."
    else:
        # fallback rule: recurring issues lean towards planning, otherwise operational
        if is_recurring:
            track = "Planning"
            reason = "Issue is recurring, indicating a chronic problem requiring planning-level action."
        else:
            track = "Operational"
            reason = "Defaulted to operational since it appears to be a service or maintenance issue."

    return {
        "track": track,
        "track_reason": reason
    }
