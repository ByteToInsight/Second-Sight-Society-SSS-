from fastapi import APIRouter
from pydantic import BaseModel
from apps.services.predictor import predict_from_symptom_vector

router = APIRouter()

class PredictRequest(BaseModel):
    symptoms: dict
    top_k: int = 5

@router.post("/")
def predict(req: PredictRequest):
    return {"predictions": predict_from_symptom_vector(req.symptoms, req.top_k)}
