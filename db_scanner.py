import os
import sqlite3

# Ping network hosts and update SQL database
# Пингуем сетевые узлы и обновляем базу данных SQL
# Connect to database file / Подключаемся к файлу базы данных
conn = sqlite3.connect("inventory.db")
# Create control cursor / Создаем курсор управления
cursor = conn.cursor()

# List of IP addresses to scan / Список IP-адресов для проверки
ip_to_chek = ["192.168.1.10", "8.8.8.8"]
# Start loop for each IP / Запускаем цикл для каждого адреса
for ip in ip_to_chek:
    # Ping host and hide terminal output / Пингуем комп и прячем мусор в пустоту
    response = os.system(f"ping -n 1 {ip} > nu1")
    # Check ping result / Проверяем код ответа системы
    if response == 0:
        # If host is online, update status to ONLINE / Если комп в сети, ставим ONLINE
        print("UPDATE computers SET status = 'ONLINE' WHERE ip = ?", (ip,))
    else:
        # If host is offline, update status to OFFLINE / Если комп выключен, ставим OFFLINE
        cursor.execute("UPDATE computers SET status = 'OFFLINE' WHERE ip = ?", (ip,))
        
# Save changes to disk / Сохраняем все изменения в файл базы данных
conn.commit()
# Close database connection / Закрываем соединение с базой данных
conn.close()
# Print completion log / Выводим отчет об успешном завершении
print("Network scan complete. Database updated!")