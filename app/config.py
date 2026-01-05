from dotenv import load_dotenv
import os

load_dotenv()

GEOAPIFY_API_KEY = os.getenv("GEOAPIFY_API_KEY")

if not GEOAPIFY_API_KEY:
    raise RuntimeError("GEOAPIFY_API_KEY not set in .env")

