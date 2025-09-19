import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv("SECRET_KEY", "change_this_in_production")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))

ML_DATA_PATH = os.getenv("ML_DATA_PATH", str(BASE_DIR / "ml" / "disease_symptoms_100k.csv"))
ARTIFACT_DIR = os.getenv("ARTIFACT_DIR", str(BASE_DIR / "ml" / "artifacts"))
