#  автоматически создаём файл app.log с тестовыми логами
with open("app.log", "w", encoding="utf-8") as f:
    f.write("2026-12-26 10:00:00 [INFO] Запуск сервера\n")
    f.write("2026-12-26 10:05:12 [ERROR] Ошибка подключения к базе данных\n")
    f.write("2026-12-26 10:10:00 [WARNING] Высокая нагрузка на процессор\n")
    f.write("2026-12-26 10:15:45 [ERROR] Неверный пароль пользователя\n")

#  читаем app.log и записываем только ошибки в новый файл
with open("app.log", "r", encoding="utf-8") as infile, \
     open("errors_only.log", "w", encoding="utf-8") as outfile:
    for line in infile:
        if "ERROR" in line:
            outfile.write(line)

print("Готово! Файл app.log создан, ошибки сохранены в errors_only.log")
