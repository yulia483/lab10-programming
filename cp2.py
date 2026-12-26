import random  

#создаём файл и записываем в него 10 случайных чисел от 1 до 100
with open("numbers.txt", "w", encoding="utf-8") as file:
    for _ in range(10):
        file.write(f"{random.randint(1, 100)}\n")

# читаем числа из файла в список (пропуская пустые строки)
with open("numbers.txt", "r", encoding="utf-8") as file:
    nums = [float(line.strip()) for line in file if line.strip()]

# Вычисляем сумму и среднее арифметическое
total = sum(nums)
avg = total / len(nums)

#  записываем результаты в новый файл result.txt
with open("result.txt", "w", encoding="utf-8") as out:
    out.write(f"Сумма: {total}\n")
    out.write(f"Среднее арифметическое: {avg:.2f}\n")

print("Готово! Результат записан в result.txt")


