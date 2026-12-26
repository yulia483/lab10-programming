f = "notes.txt"

# Записываем новые строки в конец файла (режим 'a')
with open(f, "a", encoding="utf-8") as file:
    while True:
        t = input("Введите заметку (или 'стоп' для выхода): ")
        if t.lower() == "стоп":
            break
        file.write(t + "\n")

# Функция чтения и вывода всех записей
def show_notes(fname):
    print("\n--- Ваши заметки ---")
    try:
        with open(fname, "r", encoding="utf-8") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("Файл заметок пока пуст или не найден.")

show_notes(f)
