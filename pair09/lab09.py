#Завдання 1. Клас Rectangle
class Rectangle:
    def __init__(self, w, h):
        self.width = w
        self.height = h
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def info(self):
        print(f"{self.width} × {self.height}: площа = {self.area()}, периметр = {self.perimeter()}")

a = Rectangle(5, 3)
b = Rectangle(10, 4)
a.info()
b.info()

#Завдання 2. Клас Student
class Student:
    def __init__(self, n):
        self.name = n
        self.grades = []

    def add_grade(self, g):
        if 1 <= g <= 12:
            self.grades.append(g)
        else:
            print(f"Оцінка {g} не додається")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"


s = Student("Ivan Petrenko")
s.add_grade(10)
s.add_grade(12)
s.add_grade(15)
s.add_grade(9)
print(s)

#Завдання 3. Група об'єктів Student
c = [
    Student("Anna"),
    Student("Ivan"),
    Student("Olha"),
    Student("Mira"),
    Student("Sofiia")
]

c[0].add_grade(10)
c[0].add_grade(11)
c[0].add_grade(11)

c[1].add_grade(9)
c[1].add_grade(10)

c[2].add_grade(11)
c[2].add_grade(12)
c[2].add_grade(11)

c[3].add_grade(8)
c[3].add_grade(9)

c[4].add_grade(10)
c[4].add_grade(10)

m = c[0].average()
for x in c:
    print(f"{x.name} — {x.average():.2f}")
    if x.average() > m:
        m = x.average()
for x in c:
    if x.average() == m:
        print(f"Найкращий результат: {x.name} — {x.average():.2f}")
#Завдання 4. Клас BankAccount або Wallet
class BankAccount:
    def __init__(self, o, b):
        self.owner = o
        self.balance = b

    def deposit(self, d):
        if d > 0:
            self.balance += d
        else:
            print(f"Помилка: некоректна сума для +{d}")

    def withdraw(self, w):
        if w <= 0:
            print(f"Помилка: некоректна сума для -{w}")
        elif w > self.balance:
            print(f"Помилка: недостатньо коштів для -{w}")
        else:
            self.balance -= w

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")
p = BankAccount("Ivan", 1000)
p.deposit(500)
p.withdraw(300)
p.withdraw(2000)
q = BankAccount("Olha", 700)
q.withdraw(200)
q.deposit(100)
p.info()
q.info()

