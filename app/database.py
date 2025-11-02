import psycopg2, os, logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Менеджер для работы с базой данных PostgreSQL"""

    def __init__(self):
        self.connection_string = os.getenv(
            "DATABASE_URL",
            "postgresql://postgres:password@localhost:5432/audience_db"
        )

    def get_connection(self):
        """Получить соединение с базой данных"""
        return psycopg2.connect(self.connection_string)

    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """Выполнить SQL запрос и вернуть результаты"""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params)
                    if cursor.description:
                        columns = [desc[0] for desc in cursor.description]
                        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
                        return results
                    return []
        except Exception as e:
            logger.error(f"Database error: {e}")
            raise

    def get_audience_avg_weights(self, audience_condition: str) -> Dict[str, float]:
        """
        Получить средние веса респондентов для аудитории
        """
        if not self._is_safe_condition(audience_condition):
            raise ValueError("Недопустимое условие в запросе")

        query = f"""
        SELECT respondent, AVG(weight) as avg_weight
        FROM respondent_data
        WHERE {audience_condition}
        GROUP BY respondent
        """

        try:
            results = self.execute_query(query)
            return {row['respondent']: float(row['avg_weight']) for row in results}
        except Exception as e:
            logger.error(f"Error getting audience weights: {e}")
            raise

    def _is_safe_condition(self, condition: str) -> bool:
        """
        Базовая проверка безопасности условия.
        В продакшн следует использовать более строгую валидацию.
        """
        dangerous_keywords = ['insert', 'update', 'delete', 'drop', 'create', 'alter']
        condition_lower = condition.lower()

        return not any(keyword in condition_lower for keyword in dangerous_keywords)


# Глобальный экземпляр менеджера БД
db_manager = DatabaseManager()