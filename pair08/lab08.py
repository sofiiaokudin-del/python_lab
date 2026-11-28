#Завдання 1. Безпечний калькулятор
try:
    a = float(input("A: "))
    b = float(input("B: "))
    o = input("Операція: ")
    if o == "+":
        r = a + b
    elif o == "-":
        r = a - b
    elif o == "*":
        r = a * b
    elif o == "/":
        if b == 0:
            raise ZeroDivisionError("на нуль ділити не можна.")
        r = a / b
    else:
        raise ValueError("невідома операція.")
except ValueError as e:
    if str(e) == "невідома операція.":
        print("Помилка:", e)
    else:
        print("Помилка: потрібно ввести коректні числа.")
except ZeroDivisionError as e:
    print("Помилка:", e)
else:
    print("Результат:", r)
#Завдання 2. Надійне введення оцінки
def input_grade():
    while True:
        try:
            g = int(input("Оцінка: "))
            if g < 1 or g > 12:
                raise ValueError("оцінка повинна бути від 1 до 12.")
            return g
        except ValueError as e:
            if str(e) == "оцінка повинна бути від 1 до 12.":
                print("Помилка:", e)
            else:
                print("Помилка: потрібно ввести ціле число.")

g = input_grade()
print("Прийнято:", g)
#Завдання 3. Безпечний пошук у колекціях
s = ["Максим", "Мирослава", "Уля", "Софія"]
d = {"математика": 10, "фізика": 11, "інформатика": 12}

try:
    m = int(input("1 - учень, 2 - предмет: "))
    if m == 1:
        i = int(input("Індекс: "))
        print("Результат:", s[i])
    elif m == 2:
        k = input("Предмет: ")
        print("Результат:", d[k])
    else:
        print("Помилка: невідомий пункт меню.")
except ValueError:
    print("Помилка: очікувалося ціле число.")
except IndexError:
    print("Помилка: учня з таким індексом немає.")
except KeyError:
    print("Помилка: такого предмета немає.")
#Завдання 4. Надійна обробка файлу студентів
try:
    with open("students.txt", "r", encoding="utf-8") as f:
        r = []
        c = 0
        w = 0
        for n, x in enumerate(f, 1):
            t = x.strip()
            if not t:
                continue
            if ";" not in t:
                print(f"Рядок {n} пропущено: відсутній роздільник ';'.")
                w += 1
                continue
            p = t.split(";")
            if len(p) != 2:
                print(f"Рядок {n} пропущено: неправильна кількість полів.")
                w += 1
                continue
            u = p[0].strip()
            if not u:
                print(f"Рядок {n} пропущено: порожнє ім'я учня.")
                w += 1
                continue
            try:
                v = int(p[1].strip())
            except ValueError as e:
                print(f"Рядок {n} пропущено: бал не є цілим числом ({e}).")
                w += 1
                continue
            if v < 0 or v > 100:
                print(f"Рядок {n} пропущено: бал поза діапазоном 0..100.")
                w += 1
                continue
            r.append((u, v))
            c += 1
    r.sort(key=lambda x: x[1], reverse=True)
    with open("report.txt", "w", encoding="utf-8") as f:
        for u, v in r:
            f.write(f"{u};{v}\n")
    print(f"Правильних записів: {c}")
    print(f"Пропущено: {w}")
    print("Створено report.txt")
except FileNotFoundError as e:
    print(f"Помилка: файл students.txt не знайдено ({e}).")

