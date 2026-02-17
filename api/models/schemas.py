from pydantic import BaseModel


class AnalysisResponse(BaseModel):
    filename: str
    analysis: str


class HealthResponse(BaseModel):
    status: str
