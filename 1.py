"""
Прочитать текстовый файл и вывести только те строки, которые содержат слово "ERROR"
"""
def filter_errors(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for num, line in enumerate(file, 1):
                if "ERROR" in line:
                    print(f"Строка {num}: {line.strip()}")
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")

filter_errors("app.log")
