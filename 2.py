"""
Прочитать файл с числами (по одному числу на строку) и вычислить их сумму, среднее и
максимум.
"""
def analyze_numbers(filename):
    numbers = []  # Список для хранения корректных чисел
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    # Пробуем превратить строку в дробное число
                    numbers.append(float(line.strip()))
                except ValueError:
                    # Если в строке попался текст вместо числа — пропускаем её
                    print(f"Пропущено некорректное значение: {line.strip()}")
    except FileNotFoundError:
        return {"error": "Файл не найден"}

    # Если список остался пустым, считать нечего
    if not numbers:
        return {"error": "Нет корректнх чисел"}

    # Возвращаем словарь с основными показателями
    return {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers)
    }

print(analyze_numbers("numbers.txt"))
