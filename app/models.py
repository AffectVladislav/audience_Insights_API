from pydantic import BaseModel
from typing import Optional


class PercentResponse(BaseModel):
    """Модель ответа для эндпоинта /getPercent"""
    percent: float


class AudienceRequest(BaseModel):
    """Модель запроса для эндпоинта /getPercent"""
    audience1: str
    audience2: str