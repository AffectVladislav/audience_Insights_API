from fastapi import FastAPI, HTTPException, Query
from typing import Dict, Any
import logging
from .database import db_manager
from .models import PercentResponse, AudienceRequest

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Audience Analytics API",
    description="API для анализа пересечения аудиторий",
    version="1.0.0"
)


@app.get("/")
async def root() -> Dict[str, str]:
    """Корневой эндпоинт для проверки работы API"""
    return {"message": "Audience Analytics API is running"}


@app.get("/getPercent", response_model=PercentResponse)
async def get_percent(
        audience1: str = Query(..., description="SQL условие для первой аудитории, например: 'Age BETWEEN 18 AND 35'"),
        audience2: str = Query(..., description="SQL условие для второй аудитории, например: 'Sex = 2 AND Age >= 18'")
) -> PercentResponse:
    """
    Вычислить процент вхождения второй аудитории в первую на основе средних весов

    Args:
        audience1: SQL условие для первой аудитории
        audience2: SQL условие для второй аудитории

    Returns:
        PercentResponse: Объект с результатом процента вхождения
    """
    try:
        logger.info(f"Calculating percent for audiences: '{audience1}' and '{audience2}'")

        # Получаем средние веса для обеих аудиторий
        audience1_weights = db_manager.get_audience_avg_weights(audience1)
        audience2_weights = db_manager.get_audience_avg_weights(audience2)

        # Вычисляем пересечение респондентов
        common_respondents = set(audience1_weights.keys()) & set(audience2_weights.keys())

        # Суммы весов для вычисления процента
        sum_common_weights = sum(audience1_weights[resp] for resp in common_respondents)
        sum_audience1_weights = sum(audience1_weights.values())

        # Вычисляем процент
        if sum_audience1_weights == 0:
            percent = 0.0
        else:
            percent = sum_common_weights / sum_audience1_weights

        logger.info(f"Calculation completed: {percent}")

        return PercentResponse(percent=round(percent, 4))

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/health")
async def health_check() -> Dict[str, str]:
    """Эндпоинт для проверки здоровья приложения"""
    try:
        # Проверяем соединение с базой данных
        db_manager.execute_query("SELECT 1")
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=503, detail="Service unavailable")