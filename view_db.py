import sqlite3

conn = sqlite3.connect("calculator.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM cache")
rows = cursor.fetchall()

print("Все записи в кэше:")
for row in rows:
    print(f"Операция: {row[0]}, Числа: {row[1]} и {row[2]}, Результат: {row[3]}")

conn.close()