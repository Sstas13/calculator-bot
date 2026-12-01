import sqlite3

# Путь к файлу базы данных
DB_NAME = "calculator.db"


def get_connection():
    """Создаёт и возвращает подключение к базе данных"""
    conn = sqlite3.connect(DB_NAME)
    return conn


def init_db():
    """Создаёт таблицу cache, если её ещё нет"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cache (
            operation TEXT,
            num1 REAL,
            num2 REAL,
            result REAL,
            UNIQUE(operation, num1, num2)
        )
    """)
    conn.commit()
    conn.close()


def get_from_cache(operation, num1, num2):
    """Ищет результат в кэше. Возвращает число или None, если не найдено"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT result FROM cache WHERE operation=? AND num1=? AND num2=?",
        (operation, num1, num2)
    )
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return row[0]  # Возвращаем результат
    return None  # Не найдено


def save_to_cache(operation, num1, num2, result):
    """Сохраняет результат в кэш"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO cache VALUES (?, ?, ?, ?)",
        (operation, num1, num2, result)
    )
    conn.commit()
    conn.close()