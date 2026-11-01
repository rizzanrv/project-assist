import requests
from config import UNSPLASH_ACCESS_KEY

def get_random_gta5_photo() -> str | None:
    url = f"https://api.unsplash.com/photos/random?query=gta5&client_id={UNSPLASH_ACCESS_KEY}"
    try:
        r = requests.get(url, timeout=6)
        r.raise_for_status()
        data = r.json()
        return data["urls"]["regular"]
    except Exception:
        return None