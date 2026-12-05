"""
Приклад 1. class Student з name і grades
class Student:
def __init__(self, name, grades):
self.name = name
self.grades = grades
student = Student("Anna", [10, 11, 12])
print(student.name)
print(student.grades)

Приклад 2. Створення двох Student
class Student:
def __init__(self, name):
self.name = name
self.grades = []
student1 = Student("Anna")
student2 = Student("Ivan")
print(student1.name)
print(student2.name)

Приклад 3. Метод add_grade()
class Student:
def __init__(self, name):
self.name = name
self.grades = []
def add_grade(self, grade):
if 1 <= grade <= 12:
self.grades.append(grade)
else:
print("Оцінка повинна бути від 1 до 12.")
student = Student("Anna")
student.add_grade(11)
student.add_grade(15)
print(student.grades)

Приклад 4. Метод average()
class Student:
def __init__(self, name, grades):
self.name = name
self.grades = grades
def average(self):
if len(self.grades) == 0:
return 0
return sum(self.grades) / len(self.grades)
student = Student("Anna", [10, 11, 12])
print(student.average())

Приклад 5. Метод info()
class Student:
def __init__(self, name, grades):
self.name = name
self.grades = grades
def average(self):
if not self.grades:
return 0
return sum(self.grades) / len(self.grades)
def info(self):
print("ПІБ:", self.name)
print("Оцінки:", self.grades)
print("Середній:", round(self.average(), 2))
student = Student("Ivan Petrenko", [8, 10, 11])
student.info()

Приклад 6. __str__()
class Student:
def __init__(self, name, grades):
self.name = name
self.grades = grades
def __str__(self):
return f"{self.name}: {self.grades}"
student = Student("Olha", [12, 11, 12])
print(student)

Приклад 7. Список students
students = [
Student("Anna", [10, 11, 12]),
Student("Ivan", [8, 9, 10]),
Student("Olha", [12, 12, 11])
]
print("Кількість учнів:", len(students))

Приклад 8. Цикл по об'єктах
for student in students:
print(student.name)
print(student.grades)

Приклад 9. Пошук найкращого Student
best_student = students[0]
for student in students:
if student.average() > best_student.average():
best_student = student
print("Найкращий учень:", best_student.name)
print("Середній:", round(best_student.average(), 2))

Приклад 10. class Product
class Product:
def __init__(self, name, price, quantity):
self.name = name
self.price = price
self.quantity = quantity
product = Product("Keyboard", 1200, 3)
print(product.name)
print(product.price)
print(product.quantity)

Приклад 11. Метод total_cost()
class Product:
def __init__(self, name, price, quantity):
self.name = name
self.price = price
self.quantity = quantity
def total_cost(self):
return self.price * self.quantity
product = Product("Mouse", 650, 4)
print("Загальна вартість:", product.total_cost())

Приклад 12. dict і class — порівняння
# Через словник
product_dict = {
"name": "Monitor",
"price": 7000,
"quantity": 2
}
dict_total = product_dict["price"] * product_dict["quantity"]
# Через клас
class Product:
def __init__(self, name, price, quantity):
self.name = name
self.price = price
self.quantity = quantity
def total_cost(self):
return self.price * self.quantity
product = Product("Monitor", 7000, 2)
print("Словник:", dict_total)
print("Об'єкт:", product.total_cost())
"""