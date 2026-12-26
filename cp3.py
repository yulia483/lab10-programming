import csv  # Стандартный модуль для работы с CSV-файлами

student_grades = {}  # Обычный пустой словарь для хранения списков оценок

with open("students.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)  # Читаем строки как словари по заголовкам столбцов
    for row in reader:
        name = row["ФИО"]
        grade = float(row["Оценка"])
        
        # Если студента ещё нет в словаре — создаём для него пустой список
        if name not in student_grades:
            student_grades[name] = []
            
        # Добавляем текущую оценку в список этого студента
        student_grades[name].append(grade)

# Считаем и выводим средний балл для каждого студента
for name, grades in student_grades.items():
    avg = sum(grades) / len(grades)
    print(f"{name}: средний балл = {avg:.2f}")
