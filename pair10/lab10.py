# Завдання 1. Person → Student
class Person:
    def __init__(self, n):
        self.name = n

    def info(self):
        return f"Ім'я: {self.name}"
class Student(Person):
    def __init__(self, n, g):
        super().__init__(n)
        self.group = g
        self.grades = []
    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

    def add_grade(self, m):
        if 1 <= m <= 12:
            self.grades.append(m)
            return True
        return False

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
s1 = Student("Anna Ivanenko", "IT-10")
s2 = Student("Maksym Petrenko", "IT-10")
print(s1.info())

# Завдання 2. Teacher і спільний метод info()
class Teacher(Person):
    def __init__(self, n, b):
        super().__init__(n)
        self.subject = b

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"
p = [
    Person("Ivan Komarov"),
    Student("Anna Ivanenko", "IT-10"),
    Student("Olha Sahan", "IT-10"),
    Teacher("Olena Kovalenko", "Python"),
]
for x in p:
    print(x.info())

# Завдання 3. Клас Course
class Course:
    def __init__(self, t, r):
        self.title = t
        self.teacher = r
        self.students = []

    def add_student(self, s):
        if self.find_student(s.name) is not None:
            return False
        self.students.append(s)
        return True

    def remove_student(self, n):
        s = self.find_student(n)
        if s:
            self.students.remove(s)
            return True
        return False

    def find_student(self, n):
        for x in self.students:
            if x.name.lower() == n.lower():
                return x
        return None

    def add_grade_to_student(self, n, m):
        s = self.find_student(n)
        if not s:
            return "not_found"
        if not s.add_grade(m):
            return "bad_grade"
        return "ok"

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        print("Студенти:")
        if not self.students:
            print("Список порожній.")
        else:
            for i, x in enumerate(self.students, 1):
                print(f"{i}. {x.info()}")

    def show_rating(self):
        print("Рейтинг:")
        if not self.students:
            print("Немає студентів.")
            return
        r = sorted(self.students, key=lambda x: x.average(), reverse=True)
        for i, x in enumerate(r, 1):
            print(f"{i}. {x.name} — {x.average():.2f}")

t = Teacher("Olena Kovalenko", "Python")
c = Course("Python", t)
c.add_student(Student("Anna Ivanenko", "IT-10"))
c.add_student(Student("Olha Sahan", "IT-10"))
c.add_student(Student("Olha Sydorenko", "IT-11"))
c.add_student(Student("Ivan Koval", "IT-11"))
c.remove_student("Olha Sahan")
c.show_students()

# Завдання 4. Підсумкова система «Навчальний курс»
def save_data(u, f="course_data.txt"):
    with open(f, "w", encoding="utf-8") as d:
        for x in u.students:
            g = ",".join(str(m) for m in x.grades)
            print(f"{x.name};{x.group};{g}", file=d)


def load_data(u, f="course_data.txt"):
    try:
        with open(f, "r", encoding="utf-8") as d:
            for l in d:
                l = l.strip()
                if not l:
                    continue
                k = l.split(";")
                if len(k) != 3:
                    print("Помилка формату рядка у файлі.")
                    continue
                n, g, e = k
                s = Student(n, g)
                if e:
                    for m in e.split(","):
                        v = int(m)
                        if not s.add_grade(v):
                            print(f"Некоректна оцінка у файлі для {n}.")
                u.add_student(s)
    except FileNotFoundError:
        print("Файл даних не знайдено. Створено порожній список.")
    except ValueError:
        print("Помилка читання числових даних із файлу.")


o = Course("Python", Teacher("Olena Kovalenko", "Python"))
load_data(o)

a = Student("Olha", "IT-10")
a.grades = [11, 12]
b = Student("Anna", "IT-10")
b.grades = [10, 11, 11]
d = Student("Ivan", "IT-10")
d.grades = [9, 9, 9, 10]
for x in (a, b, d):
    o.add_student(x)
o.show_rating()
save_data(o)
print("Дані збережено.")

while True:
    print("\n1 — показати курс")
    print("2 — додати студента")
    print("3 — видалити студента")
    print("4 — знайти студента")
    print("5 — виставити оцінку")
    print("6 — показати рейтинг")
    print("7 — зберегти дані")
    print("0 — вихід")

    w = input("Ваш вибір: ").strip()
    if w == "1":
        o.show_students()
    elif w == "2":
        n = input("ПІБ: ").strip()
        g = input("Група: ").strip()
        if not n or not g:
            print("ПІБ та група не можуть бути порожніми.")
        elif o.add_student(Student(n, g)):
            print("Студента додано.")
        else:
            print("Студент із таким ПІБ уже існує.")
    elif w == "3":
        n = input("ПІБ для видалення: ").strip()
        if o.remove_student(n):
            print("Студента видалено.")
        else:
            print("Студента не знайдено.")
    elif w == "4":
        n = input("ПІБ для пошуку: ").strip()
        s = o.find_student(n)
        if s:
            print(s.info())
        else:
            print("Студента не знайдено.")
    elif w == "5":
        n = input("ПІБ студента: ").strip()
        try:
            m = int(input("Оцінка (1-12): "))
            r = o.add_grade_to_student(n, m)
            if r == "ok":
                print("Оцінку виставлено.")
            elif r == "not_found":
                print("Студента не знайдено.")
            else:
                print("Оцінка має бути від 1 до 12.")
        except ValueError:
            print("Потрібно ввести ціле число.")
    elif w == "6":
        o.show_rating()
    elif w == "7":
        save_data(o)
        print("Дані збережено.")
    elif w == "0":
        break
    else:
        print("Невідомий пункт меню.")