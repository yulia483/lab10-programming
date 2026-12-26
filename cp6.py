FILENAME = "tasks.txt"

def load_tasks():
    try:
        # Пытаемся открыть уже существующий файл с задачами
        with open(FILENAME, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        # Если файла ещё нет — создаём его сами с двумя тестовыми задачами
        default_tasks = [
            "[ ] Сделать лабораторную работу №10",
            "[ ] Подготовиться к защите"
        ]
        save_tasks(default_tasks)
        return default_tasks

def save_tasks(tasks):
    # Перезаписываем файл актуальным списком задач
    with open(FILENAME, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")

tasks = load_tasks()  # Загружаем (или автоматически создаём) список задач

while True:
    print("\n1. Показать задачи | 2. Добавить | 3. Выполнить | 0. Выход")
    choice = input("Выберите действие: ")

    if choice == "1":
        # Выводим все задачи с нумерацией с 1
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
    elif choice == "2":
        title = input("Название новой задачи: ")
        tasks.append(f"[ ] {title}")  # Добавляем невыполненную задачу
        save_tasks(tasks)             # Сохраняем изменения в файл
        print("Задача добавлена!")
    elif choice == "3":
        # Переводим введённый номер (с 1) в индекс списка (с 0)
        num = int(input("Номер выполненной задачи: ")) - 1
        if 0 <= num < len(tasks):
            tasks[num] = tasks[num].replace("[ ]", "[X]", 1)
            save_tasks(tasks)
            print("Задача отмечена как выполненная!")
        else:
            print("Неверный номер задачи.")
    elif choice == "0":
        print("Выход из программы.")
        break
