def calculate_gis_severity(
    near_public_place: bool,
    is_remote_area: bool
) -> dict:

    gis_severity = 0
    reasons = []

    if near_public_place:
        gis_severity += 20
        reasons.append("Location is near an important public place.")

    if is_remote_area:
        gis_severity += 10
        reasons.append("Location is in a remote or less connected area.")

    gis_severity = min(gis_severity, 30)

    return {
        "gis_severity": gis_severity,
        "gis_reasons": reasons
    }
