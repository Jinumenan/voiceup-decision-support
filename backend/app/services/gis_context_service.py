from geopy.distance import geodesic

# Demo public places (you can replace later with real GIS dataset)
PUBLIC_PLACES = [
    (11.0120, 77.0100),  # Example: school
    (11.0200, 77.0300),  # Example: hospital
]

def analyze_gis_context(latitude: float, longitude: float) -> dict:
    user_loc = (latitude, longitude)

    near_public_place = False
    nearest_distance_m = None

    for place in PUBLIC_PLACES:
        d = geodesic(user_loc, place).meters
        if nearest_distance_m is None or d < nearest_distance_m:
            nearest_distance_m = d
        if d <= 300:  # 300m threshold
            near_public_place = True

    is_remote_area = not near_public_place

    summary = (
        "Location is close to a public facility."
        if near_public_place
        else "Location appears to be remote or not close to public facilities."
    )

    return {
        "near_public_place": near_public_place,
        "is_remote_area": is_remote_area,
        "nearest_public_place_distance_m": round(nearest_distance_m or 0, 2),
        "gis_summary": summary
    }
