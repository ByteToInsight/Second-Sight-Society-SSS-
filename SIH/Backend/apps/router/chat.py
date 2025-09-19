from fastapi import APIRouter
from pydantic import BaseModel
from apps.services.predictor import predict_from_symptom_vector
from apps.services.symptom_extractor import extract_symptoms
from apps.services.question_policy import get_next_question

router = APIRouter()

# In-memory session storage
sessions = {}

class ExtractRequest(BaseModel):
    session_id: str
    text: str

class AskNextRequest(BaseModel):
    session_id: str

class PredictRequest(BaseModel):
    session_id: str
    top_k: int = 5

@router.post("/extract")
def extract(req: ExtractRequest):
    """Extract symptoms from user free-text and save to session."""
    extracted = extract_symptoms(req.text)
    if req.session_id not in sessions:
        sessions[req.session_id] = {}
    sessions[req.session_id].update(extracted)
    return {"extracted": extracted}

@router.post("/ask_next")
def ask_next(req: AskNextRequest):
    """Ask the next relevant symptom question."""
    symptoms = sessions.get(req.session_id, {})
    next_q = get_next_question(symptoms)
    return {"next_question": next_q, "symptom": next_q}

@router.post("/predict")
def predict(req: PredictRequest):
    """Predict possible diseases based on session symptoms."""
    symptoms = sessions.get(req.session_id, {})
    preds = predict_from_symptom_vector(symptoms, top_k=req.top_k)
    return {"predictions": preds}
