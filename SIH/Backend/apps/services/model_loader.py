import joblib
from pathlib import Path
from tensorflow.keras.models import load_model
from apps.core.config import ARTIFACT_DIR

MODEL_FILE = Path(ARTIFACT_DIR) / "disease_model.h5"
LABEL_ENCODER_FILE = Path(ARTIFACT_DIR) / "label_encoder.pkl"
SYMPTOM_LIST_FILE = Path(ARTIFACT_DIR) / "symptom_list.pkl"
SYMPTOM_MI_FILE = Path(ARTIFACT_DIR) / "symptom_mi.pkl"

class MLArtifacts:
    def __init__(self):
        self.model = None
        self.label_encoder = None
        self.symptom_list = None
        self.symptom_mi = None

    def load(self):
        self.model = load_model(str(MODEL_FILE))
        self.label_encoder = joblib.load(str(LABEL_ENCODER_FILE))
        self.symptom_list = joblib.load(str(SYMPTOM_LIST_FILE))
        try:
            self.symptom_mi = joblib.load(str(SYMPTOM_MI_FILE))
        except:
            self.symptom_mi = None

ART = MLArtifacts()
