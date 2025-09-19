from pydantic import BaseModel

class ExtractRequest(BaseModel):
    session_id: str
    text: str

class AskNextRequest(BaseModel):
    session_id: str

class PredictRequest(BaseModel):
    session_id: str
    top_k: int = 10
