import numpy as np
import joblib
from tensorflow.keras.models import load_model
from pathlib import Path
from apps.core.config import ARTIFACT_DIR

ART_DIR = Path(ARTIFACT_DIR)

# Load artifacts
label_encoder = joblib.load(ART_DIR / "label_encoder.pkl")
symptom_list = joblib.load(ART_DIR / "symptom_list.pkl")

# Load model choice
with open(ART_DIR / "model_choice.txt") as f:
    MODEL_CHOICE = f.read().strip()

if MODEL_CHOICE == "mlp":
    model = load_model(ART_DIR / "disease_model_mlp.h5")
elif MODEL_CHOICE == "xgb":
    model = joblib.load(ART_DIR / "disease_model_xgb.pkl")
else:
    raise ValueError("Unknown model choice in artifacts")

def symptoms_to_vector(symptom_dict: dict) -> np.ndarray:
    """
    Convert {symptom: 0/1} dict into a numpy array matching training features.
    """
    vec = [0] * len(symptom_list)
    for i, sym in enumerate(symptom_list):
        vec[i] = int(symptom_dict.get(sym, 0))
    return np.array(vec).reshape(1, -1)

def predict_from_symptom_vector(symptom_dict: dict, top_k: int = 5):
    """
    Predict top_k diseases given symptom dictionary {symptom: 0/1}.
    Returns list of {disease, score, color}.
    """
    vec = symptoms_to_vector(symptom_dict)

    if MODEL_CHOICE == "mlp":
        preds = model.predict(vec)[0]
    else:  # XGBoost
        preds = model.predict_proba(vec)[0]

    # Top K indices
    top_indices = np.argsort(preds)[::-1][:top_k]
    results = []
    for idx in top_indices:
        disease = label_encoder.inverse_transform([idx])[0]
        score = float(preds[idx])

        # Assign color
        if idx == top_indices[0]:
            color = "red"
        elif idx == top_indices[1]:
            color = "yellow"
        else:
            color = "green"

        results.append({
            "disease": disease,
            "score": score,
            "color": color
        })

    return results
