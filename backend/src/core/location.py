# location.py - Responsible for resolving a user's location from their IP address. This module uses the ipapi.co API to perform the lookup, which provides geolocation data based on the IP. The function includes error handling to manage cases where the lookup fails or returns incomplete data, ensuring that our application can still function even if we can't determine the user's location.
import requests

def get_location_from_ip(ip: str | None) -> str | None:
    """
    Resolve a user's location from their IP address.

    Returns:
        str: City, Country (e.g., "Nairobi, Kenya")
        None: if lookup fails
    """
    if not ip or ip.startswith("127.") or ip == "localhost": # for me during testing, and also to avoid unnecessary API calls for local IPs
        return "Nairobi, Kenya"

    try:
        response = requests.get(
            f"https://ipapi.co/{ip}/json/", 
            timeout=5
        )

        if response.status_code != 200:
            return None

        data = response.json()

        city = data.get("city")
        country = data.get("country_name")

        if city and country:
            return f"{city}, {country}"
        elif country:
            return country
        else:
            return None

    except requests.RequestException:
        return None