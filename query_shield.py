import re
import logging

# Настройка логирования в файл
logging.basicConfig(filename='attacks.log', level=logging.WARNING, 
                    format='%(asctime)s - ВНИМАНИЕ: %(message)s')

class QueryShield:
    @staticmethod
    def validate_column(column_name: str) -> str:
        """Белый список колонок для безопасной сортировки."""
        allowed = ['id', 'username', 'role']
        if column_name not in allowed:
            logging.warning(f"Попытка инъекции через колонку: {column_name}")
            return 'id' # Возвращаем безопасное значение по умолчанию
        return column_name

    @staticmethod
    def detect_sqli(payload: str) -> bool:
        """Эвристика для поиска опасных паттернов SQL-инъекций."""
        dangerous_patterns = [r"UNION", r"SELECT", r"--", r"OR\s+['\"]?\d['\"]?=['\"]\d"]
        for pattern in dangerous_patterns:
            if re.search(pattern, payload, re.IGNORECASE):
                logging.warning(f"Обнаружен опасный пейлоад: {payload}")
                return True
        return False