# apps/services/question_policy.py
import joblib
from pathlib import Path
from apps.core.config import ARTIFACT_DIR

ART_DIR = Path(ARTIFACT_DIR)

# Load the full list of symptoms
symptom_list = joblib.load(ART_DIR / "symptom_list.pkl")

def get_next_question(symptoms: dict) -> str | None:
    """
    Given the current symptom dict {symptom: 0/1}, 
    return the next symptom to ask about (string).
    If all symptoms are answered, return None.
    """
    for sym in symptom_list:
        if sym not in symptoms:   # not asked yet
            return sym
    return None
