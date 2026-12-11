# Приклад 1. Базовий class Person(name)
class Person:
    def __init__(self, n):
        self.name = n


p = Person("Ivan")
print(p.name)


# Приклад 2. Student(Person) і Teacher(Person)
class Person:
    def __init__(self, n):
        self.name = n


class Student(Person):
    pass


class Teacher(Person):
    pass


s = Student("Anna")
t = Teacher("Olena")


# Приклад 3. super().__init__(name)
class Student(Person):
    def __init__(self, n, g):
        super().__init__(n)
        self.group = g


s = Student("Anna", "IT-10")
print(s.name, s.group)


# Приклад 4. Метод info() у Person
class Person:
    def __init__(self, n):
        self.name = n

    def info(self):
        return f"Ім'я: {self.name}"


p = Person("Ivan")
print(p.info())


# Приклад 5. Перевизначення info()
class Student(Person):
    def __init__(self, n, g):
        super().__init__(n)
        self.group = g

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


class Teacher(Person):
    def __init__(self, n, b):
        super().__init__(n)
        self.subject = b

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


# Приклад 6. Змішаний список об'єктів
p = [
    Person("Ivan"),
    Student("Anna", "IT-10"),
    Teacher("Olena", "Python"),
]
for x in p:
    print(x.info())


# Приклад 7. class Course
class Course:
    def __init__(self, t, r):
        self.title = t
        self.teacher = r
        self.students = []


t = Teacher("Olena", "Python")
c = Course("Основи Python", t)


# Приклад 8. Course.add_student()
class Course:
    def __init__(self, t, r):
        self.title = t
        self.teacher = r
        self.students = []

    def add_student(self, s):
        self.students.append(s)


c.add_student(Student("Anna", "IT-10"))
c.add_student(Student("Ivan", "IT-10"))


# Приклад 9. Course.remove_student()
def remove_student(self, n):
    for s in self.students:
        if s.name.lower() == n.lower():
            self.students.remove(s)
            return True
    return False


# Приклад 10. Course.find_student()
def find_student(self, n):
    for s in self.students:
        if s.name.lower() == n.lower():
            return s
    return None


s = c.find_student("Anna")
if s:
    print(s.info())
else:
    print("Учня не знайдено.")


# Приклад 11. Course.average_rating()
def average_rating(self):
    if len(self.students) == 0:
        return 0
    k = 0
    for s in self.students:
        k += s.average()
    return k / len(self.students)


# Приклад 12. Міні-система з текстовим меню
while True:
    print("\n1 - Додати студента")
    print("2 - Показати студентів")
    print("3 - Знайти студента")
    print("0 - Вихід")
    w = input("Ваш вибір: ")
    if w == "1":
        n = input("ПІБ: ")
        g = input("Група: ")
        c.add_student(Student(n, g))
    elif w == "2":
        c.show_students()
    elif w == "3":
        n = input("ПІБ для пошуку: ")
        s = c.find_student(n)
        if s:
            print(s.info())
        else:
            print("Учня не знайдено.")
    elif w == "0":
        break
    else:
        print("Невідомий пункт меню.")