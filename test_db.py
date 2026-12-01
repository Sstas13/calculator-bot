import sqlite3

# 1. Подключаемся к базе (файл создастся автоматически)
conn = sqlite3.connect("calculator.db")
cursor = conn.cursor()

# 2. Создаём таблицу для кэша
cursor.execute("""
    CREATE TABLE IF NOT EXISTS cache (
        operation TEXT,
        num1 REAL,
        num2 REAL,
        result REAL,
        UNIQUE(operation, num1, num2)
    )
""")

# 3. Добавляем запись
cursor.execute("INSERT OR IGNORE INTO cache VALUES ('+', 5.0, 3.0, 8.0)")
conn.commit()  # Сохраняем изменения!

# 4. Ищем запись
cursor.execute("SELECT result FROM cache WHERE operation='+' AND num1=5.0 AND num2=3.0")
row = cursor.fetchone()
print(f"Результат из БД: {row[0]}")

# 5. Закрываем соединение
conn.close()