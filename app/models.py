from pydantic import BaseModel


class PercentResponse(BaseModel):
    """Модель ответа для эндпоинта /getPercent"""
    percent: float


class AudienceRequest(BaseModel):
    """Модель запроса для эндпоинта /getPercent"""
    audience1: str
    audience2: str