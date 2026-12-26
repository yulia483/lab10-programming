# Шаг 1: создаём тестовый файл test.txt, чтобы проверить успешное чтение
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("Первая строка\n")
    f.write("Вторая строка\n")
    f.write("Третья строка\n")

# Функция принимает имя файла и безопасно возвращает список его строк
def safe_read_lines(filename):
    try:
        # Пытаемся открыть файл и считать все строки без символа переноса \n
        with open(filename, "r", encoding="utf-8") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        # Сработает, если файла с таким именем нет
        print(f"Ошибка: файл '{filename}' не найден.")
        return []
    except PermissionError:
        # Сработает, если нет прав на чтение этого файла
        print(f"Ошибка: нет прав доступа к файлу '{filename}'.")
        return []

# Проверка 1: читаем существующий файл test.txt
lines = safe_read_lines("test.txt")
print("Содержимое test.txt:", lines)

# Проверка 2: пробуем прочитать несуществующий файл (программа не упадёт)
missing = safe_read_lines("fail.txt")
print("Результат для несуществующего файла:", missing)
