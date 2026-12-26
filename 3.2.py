# Имя файла с оценками
f = "grades.txt"
# Счетчик суммы оценок, количества учеников и список отличников
s = 0
k = 0
top = []

try:
    # Открываем файл безопасно с кодировкой utf-8
    with open(f, "r", encoding="utf-8") as file:
        for line in file:
            # Пропускаем пустые строки
            if not line.strip():
                continue
            try:
                # Делим строку по запятой на ФИО и оценку
                p = line.strip().split(",")
                name = p[0].strip()
                mark = int(p[1].strip())
                
                s += mark
                k += 1
                # Если оценка 5, добавляем в список отличников
                if mark == 5:
                    top.append(name)
            except (IndexError, ValueError):
                # Если строка записана неправильно
                print("Ошибка формата в строке:", line.strip())

    # Выводим результаты, если в файле были корректные оценки
    if k > 0:
        avg = s / k
        print(f"Средний балл группы: {avg:.2f}")
        print("Отличники:", ", ".join(top) if top else "нет")
    else:
        print("В файле нет корректных оценок.")

except FileNotFoundError:
    print("Ошибка: файл не найден!")
