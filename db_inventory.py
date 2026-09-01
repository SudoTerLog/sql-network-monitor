import sqlite3 # импортируем модуль sql
# Connect to database and create inventory table
# Подключитесь к базе данных и создайте таблицу инвентаризации
conn = sqlite3.connect("inventory.db") # создали переменную и создаем подключение к файлу базы
                                        # created a variable and created a connection to the database file
cursor = conn.cursor() # Создаём пульт управления # Creating a control panel
cursor.execute("""
CREATE TABLE IF NOT EXISTS computers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ip TEXT UNIQUE,
    employee TEXT,
    status TEXT
)
""") # SQL-запрос для создания таблицы # SQL-query to create a table
new_ip = "192.168.1.10" # переменная с айпи # IP variable
new_employee = "Nikita_admin" # переменная с именем админа  # variable with admin name
new_status = "ONLINE" # переменая со статусом # variable with status
# выполняет запрос на добавлнеие строки # executes a query to add a row
#cursor.execute("INSERT INTO computers (ip, employee, status) VALUES (?, ?, ?)", (new_ip, new_employee, new_status))
conn.commit() # сохраняет изменения на диск # saves changes to disk
# Read all computers from database
# Читаем все компьютеры из базы данных
cursor.execute("SELECT * FROM computers")
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close() # закрывает файл базы # closes the database file
print("Database and table created successfully!")