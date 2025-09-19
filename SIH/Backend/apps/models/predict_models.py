from pydantic import BaseModel
from typing import List

class PredictionItem(BaseModel):
    disease: str
    score: float
    color: str

class PredictionResponse(BaseModel):
    predictions: List[PredictionItem]
