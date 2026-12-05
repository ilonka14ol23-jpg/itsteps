import sqlite3

# Підключаємося до бази даних "AnimalKingdom" (файл створиться автоматично)
conn = sqlite3.connect("AnimalKingdom.db")
cursor = conn.cursor()

# Перестворюємо таблицю "Animals", щоб під час повторного запуску не дублювалися дані
cursor.execute("DROP TABLE IF EXISTS Animals")
cursor.execute("""
CREATE TABLE Animals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    animal_type TEXT NOT NULL
)
""")

# Вставляємо 5 записів про різних звірів
animals_data = [
    ("Лев", "Ссавець"),
    ("Крокодил", "Плазун"),
    ("Орел", "Птах"),
    ("Морська черепаха", "Плазун"),
    ("Мавпа", "Ссавець"),
]

cursor.executemany(
    "INSERT INTO Animals (name, animal_type) VALUES (?, ?)",
    animals_data
)

# Змінюємо назву звіра "Орел" на "Сокіл"
cursor.execute(
    "UPDATE Animals SET name = ? WHERE name = ?",
    ("Сокіл", "Орел")
)

# Зберігаємо зміни у базі даних
conn.commit()

# Вибираємо всіх звірів типу "Ссавець"
print("Усі звірі типу 'Ссавець':")
cursor.execute(
    "SELECT id, name, animal_type FROM Animals WHERE animal_type = ?",
    ("Ссавець",)
)
for row in cursor.fetchall():
    print(f"ID: {row[0]} | Назва: {row[1]} | Тип: {row[2]}")

print("-" * 40)

# Виводимо всі записи про звірів
print("Усі записи в таблиці 'Animals':")
cursor.execute("SELECT id, name, animal_type FROM Animals")
for row in cursor.fetchall():
    print(f"ID: {row[0]} | Назва: {row[1]} | Тип: {row[2]}")

# Закриваємо з'єднання з базою даних
conn.close()