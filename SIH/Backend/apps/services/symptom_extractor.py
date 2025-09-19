# apps/services/symptom_extractor.py
import re
import joblib
from pathlib import Path
from apps.core.config import ARTIFACT_DIR

ART_DIR = Path(ARTIFACT_DIR)

# Load the master symptom list
symptom_list = joblib.load(ART_DIR / "symptom_list.pkl")

# Dictionary of synonyms (expand as needed)
SYMPTOM_SYNONYMS = {
    "fever": ["temperature", "high temp", "hot body"],
    "headache": ["migraine", "pain in head"],
    "fatigue": ["tired", "exhaustion", "weakness"],
    "abdominal pain": ["stomach ache", "belly pain", "tummy ache"],
    "nausea": ["feeling sick", "queasy"],
    "cough": ["dry cough", "wet cough"],
    "chest pain": ["tight chest", "pressure in chest"],
    "dizziness": ["lightheaded", "vertigo"],
    "sore throat": ["throat pain", "scratchy throat"],
    "shortness of breath": ["breathless", "difficulty breathing"],
    # ... you can extend this list
}

def normalize_text(text: str) -> str:
    return text.lower()

def extract_symptoms(text: str) -> dict:
    """
    Extract symptoms from free-text input using both direct matches
    and synonyms.
    Returns {symptom: 0/1}.
    """
    text = normalize_text(text)
    extracted = {sym: 0 for sym in symptom_list}

    for sym in symptom_list:
        # Direct match
        if re.search(rf"\b{sym.lower()}\b", text):
            extracted[sym] = 1
            continue

        # Synonym match
        for syn in SYMPTOM_SYNONYMS.get(sym, []):
            if re.search(rf"\b{syn.lower()}\b", text):
                extracted[sym] = 1
                break

    return extracted
