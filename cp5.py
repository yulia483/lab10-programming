# автоматически создаём файл app.log с тестовыми данными
with open("app.log", "w", encoding="utf-8") as f:
    f.write("2026-12-26 10:00:00 [INFO] Вход в систему\n")
    f.write("2026-12-26 10:01:00 [INFO] Загрузка профиля\n")
    f.write("2026-12-26 10:05:00 [WARNING] Медленный ответ сети\n")
    f.write("2026-12-26 10:10:00 [ERROR] Сбой сохранения файла\n")
    f.write("2026-12-26 10:12:00 [ERROR] Таймаут соединения\n")

# Словарь для подсчёта нужных уровней
counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}

# читаем лог и считаем совпадения
with open("app.log", "r", encoding="utf-8") as file:
    for line in file:
        for level in counts:
            if level in line:
                counts[level] += 1

# Формируем текст отчёта
result_lines = [f"{k}: {v}" for k, v in counts.items()]
output = "\n".join(result_lines)

# Выводим в консоль и записываем в report.txt
print(output)
with open("report.txt", "w", encoding="utf-8") as out:
    out.write(output + "\n")
