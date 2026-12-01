#
#
#____________________Classes_________________
#
#
# from docutils.nodes import status


#___Назви класів завжди CamelCase____________
#
# class Person:
#     count = 0
#     __slots__ = ['name', 'age', 'house']
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __str__(self):
#         return f'{self.name} is {self.age} years old {self.house}'
#         # return str(self.__dict__)      #{'name': 'alex', 'age': 18}
#     def __repr__(self):
#         return self.__str__()
#     def getname(self):
#         return self.name
#
# user = Person("alex", 18)
# user.house = 44
# print(user)
# print(user.name)

# users = [user, ("max", 44)]
# print(users)
#
# class User:
#
#     # __counter = 0 # приватний
#     counter = 0
#     def __init__(self, name, age):
#         self.__name = name  # приватна змінна
#         self.__age = age # протектед
#
#     def get_name(self):
#         return self.__name
#     def get_age(self):
#         return self.__age
#
#
# user = User("John", 25)
# user1 = User("Max", 33)
# print(user.get_name())
# print(user.get_age())
# print(user.get_name())
# print(user.get_age())
# print(user.age)

#____доступ до приватних змінних, але не використовується
# print(User._User__counter)
# print(user._User__name)

#-------------------------
# User.counter = 33
# print(user.counter)
# print(user1.counter)


#_____Наслідування класів____ extends___________
#
# class Tools:
#     def greeting(self):
#         print("Hello")
#
#     def greeting2(self):
#         print("Hello greeting")
#
#
# class Parent (User, Tools):
#     def __init__(self, name, age, status):
#         super().__init__(name, age)
#         self.status = status
#     def get_status(self):
#         return self.status
# parent = Parent("John", 25, True)
# print(parent.counter)
# print(parent.get_name())
# print(parent.get_age())
# print(parent.status)
# print(parent.get_status())
# parent.greeting()
# parent.greeting2()


#_____get___set_________

# class User:
#     def __init__(self, name):
#         self.__name = name
#     def __get_name(self, password):
#         if password == '1111':
#             return self.__name
#         return 'Error'
#     def __set_name(self, name):
#         self.__name = name
#     def __del_name(self):
#         del self.__name  # видалити
#
# user = User('John')

# class User:
#     def __init__(self, name):
#         self.__name = name
#     @property
#     def name(self):
#             return self.__name
#     @name.setter
#     def name(self, name):
#         self.__name = name
#     @name.deleter
#     def name(self):
#         del self.__name  # видалити
#
# user = User('John')
# print(user.name)
# user.name = 'Sofia'
# print(user.name)
# del user.name
# print(user.name)


# class Shape:
#     def area(self):
#         print("Area = ", end= '')
#     def perimeter(self):
#         print("Perimeter = ", end= '')
#
#
# class Triangle(Shape):
#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c
#
#     def area(self):
#         super().area()
#         print(self.a* self.b* self.c)
#
#     def perimeter(self):
#         super().perimeter()
#         print(self.a- self.b+ self.c)
#
# class Rectangle(Shape):
#     def __init__(self, a,b):
#        self.a = a
#        self.b = b
#
#     def perimeter(self):
#         super().perimeter()
#         print(self.a* self.b)
#
#     def area(self):
#         super().area()
#         print(self.a* self.b)
#
# #
# triangle = Triangle(5, 2, 3)
# triangle.area()
# triangle.perimeter()
# rectangle = Rectangle(5, 2)
# rectangle.area()
# rectangle.perimeter()
#
#
# shapes:list[Shape] = [
#     triangle,
#     rectangle,
#     Triangle(5, 2, 6),
# ]
#
# for shape in shapes:
#     shape.area()
#     shape.perimeter()


# from abc import ABC, abstractmethod
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         # print("Area = ", end= '')
#         pass
#
#     @abstractmethod
#     def perimeter(self):
#         # print("Perimeter = ", end= '')
#         pass
#
# class Triangle(Shape):
#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c
#
#     def area(self):
#         # super().area()
#         return self.a* self.b* self.c
#
#     def perimeter(self):
#         # super().perimeter()
#         return self.a* self.b* self.c
#
# class Rectangle(Shape):
#     def __init__(self, a,b):
#        self.a = a
#        self.b = b
#
#     def area(self):
#            # super().area()
#            return self.a * self.b
#
#     def perimeter(self):
#         # super().perimeter()
#         return self.a* self.b
#
#
# #
# triangle = Triangle(5, 2, 3)
# rectangle = Rectangle(5, 2)
#
# shapes:list[Shape] = [
#     rectangle,
#     triangle,
#     Triangle(5, 2, 6),
# ]
#
# for shape in shapes:
#     # shape.area()
#     # shape.perimeter()
#     print(shape.area())
#     print(shape.perimeter())


#_____staticmethod___and___class_method_______

# class User:
#     count = 10
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     @classmethod
#     def get_count(cls):
#         return cls.count
#
#     @staticmethod
#     def greeting():
#         print("Hello, world!")
#
# print(User.get_count())
# user = User("John", 25)
# user.greeting()
# User.greeting()


#____перевантаження методів____________
#
# from typing import Self
#
# class User:
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __str__(self):
#         return str(self.__dict__)
#
#     def __repr__(self):
#         return self.__str__()
#
#     def __add__(self, other: Self):
#         return self.age + other.age
#
#     def __sub__(self, other: Self):
#         return self.age - other.age
#     def __len__(self):
#         return len(self.name)
#
# user1 = User("John", 25)
# user2 = User("Jane", 35)
#
# print(user1 + user2)
# print(len(user1))

#______Singleton______________
# #
# class User:
#     __instance = None
#
#     def __new__(cls, *args, **kwargs):
#         if not isinstance(cls.__instance, cls):
#             cls.__instance = super().__new__(cls)
#
#         return cls.__instance
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __call__(self, value):
#         self.age += value
#
# user1 = User("John", 25)
# user1(15)
# # user2 = User("max", 33)
# print(user1.name)
# # print(user2.name)
# print(user1.age)


# class Array:
#     def __init__(self, *args):
#         self.__arr = [*args]
#
#     def __str__(self):
#         return str(self.__arr)
#
#     def __len__(self):
#         return len(self.__arr)
#
#     def __setitem__(self, key, value):
#         self.__arr[key] = value
#
#     def __getitem__(self, key):
#             return self.__arr[key]
#
#     def __delitem__(self, key):
#         del self.__arr[key]
#
#     def push(self, item):
#         self.__arr.append(item)
#
#     def map(self, cb):
#         return Array(*[cb(item) for item in self.__arr])
#
#     def filter(self, cb):
#         return Array(*[item for item in self.__arr if cb(item)])
#
#
# arr = Array(1,2,3,4,5,6,7,8,9,10)
# # print(arr)
# #
# # arr.push(1)
# # arr.push(2)
# # arr.push(3)
# # arr[1]= 55
# # print(arr[1])
#
# arr_map = arr.map(lambda x: x * 2)
# arr_filter = arr.filter(lambda x: x < 7)
#
# print(arr)
# print(arr_map)
# print(arr_filter)


#_________HOMEWORK_____________________

#Текстовий урок
# BE. Python core. task 3
# #ДЗ core3
# Створити клас Rectangle:
#
# -він має приймати дві сторони a,b
#
# Описати поведінку арифметичним методом:
#
#   + сума площин двох екземплярів класу
#
#   – різниця площин двох екземплярів класу
#
#   == площин на рівність
#
#   != площин на нерівність
#
#   >, < менше більше
#
#   при виклику метода len() підраховувати суму сторін
#
# from typing import Self, TypeVar
# class Rectangle:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#         self.area = self.a * self.b
#
#     def __add__(self,other: Self):
#         return self.area+other.area
#     def __sub__(self,other: Self):
#         return self.area-other.area
#     def __eq__(self,other: Self):
#         return self.area == other.area
#     def __ne__(self,other: Self):
#         return self.area != other.area
#     def __lt__(self,other: Self):
#         return self.area<other.area
#     def __gt__(self,other: Self):
#         return self.area>other.area
#     def __len__(self):
#         return (self.a + self.b)*2


#
#   ###############################################################################
#
#
#
# створити клас Human (name, age)
#
# class Human:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# # створити два класи Prince и Cinderella, які наслідуються від Human:
# #
# class Cinderella(Human):
#     __count = 0
#     def __init__(self, name, age, foot_size):
#         super().__init__(name, age)
#         self.foot_size = foot_size
#         Cinderella.__count += 1
#
#     @classmethod
#     def get_count(cls):
#         return cls.__count
#
#     def __str__(self):
#         return str(self.__dict__)
#
#
# class Prince(Human):
#     def __init__(self, name, age, shoe_size):
#         super().__init__(name, age)
#         self.shoe_size = shoe_size
#
#     def find_cinderella(self, cinderella_list:list[Cinderella]):
#         for cinderella in cinderella_list:
#             if cinderella.foot_size == self.shoe_size:
#                 print(cinderella)
#                 return
#
# cinderella_list:list = [
#     Cinderella("Sofia", 20, 39),
#     Cinderella("Maria", 17, 39),
#     Cinderella("Zoria", 21, 36),
#     Cinderella("Klava", 34, 40),
#     Cinderella("Motria", 65, 34),
#     Cinderella("Frisky", 34, 42),
#     Cinderella("Maria", 18, 37),
# ]
#
# prince = Prince("Prince", 20, 37)
# prince.find_cinderella(cinderella_list)
#
# print("Загальна кількість папелюшок:", Cinderella.get_count())

# у попелюшки має бути ім’я, вік, розмір ноги
#
# у принца має бути ім’я, вік, та розмір знайденого черевичка, а також метод, котрий буде приймати список попелюшок, та шукати ту саму
#
#
#
# в класі попелюшки має бути count, який буде зберігати кількість створених екземплярів класу
#
# також має бути метод класу, який буде виводити це значення
#
#
#
#
#
# ###############################################################################
#
#
#
# 1) Створити абстрактний клас Printable, який буде описувати абстрактний метод print()

from abc import ABC, abstractmethod
from logging import setLogRecordFactory


class Printable(ABC):
    @abstractmethod
    def print(self):
        pass
#
# 2) Створити класи Book та Magazine, в кожного в конструкторі змінна name, та який наслідується від класу Printable

class Book(Printable):
    def __init__(self, name):
        self.name = name

    def print(self):
        print(f"This is book {self.name}")

class Magazine(Printable):
    def __init__(self, name):
        self.name = name
    def print(self):
        print(f"This is magazine {self.name}")

my_book = Book("My book")
print(my_book.name)




# 3) Створити клас Main, в якому буде:
#
# – змінна класу printable_list, яка буде зберігати книжки та журнали
#
# – метод add, за допомогою якого можна додавати екземпляри класів в список і робити перевірку, чи то, що передають, є класом Book або Magazine інакше ігнорувати додавання
#
# – метод show_all_magazines, який буде виводити всі журнали, викликаючи метод print абстрактного класу
#
# – метод show_all_books, який буде виводити всі книги, викликаючи метод print абстрактного класу
#
# class Main:
#     __printable_list:list[Printable] = []
#
#     @classmethod
#     def add(cls, item: Book|Magazine):
#         if isinstance(item,(Book,Magazine)):
#             cls.__printable_list.append(item)
#
#     @classmethod
#     def show_all_magazines(cls):
#         for item in cls.__printable_list:
#             if isinstance(item,Magazine):
#                 item.print()
#
#     @classmethod
#     def show_all_books(cls):
#         for item in cls.__printable_list:
#             if isinstance(item,Book):
#                 item.print()
#
#
# Main.add(Magazine("Magazine4"))
# Main.add(Magazine("Magazine1"))
# Main.add(Magazine("Magazine2"))
# Main.add(Magazine("Magazine3"))
# Main.add(Book("Book4"))
# Main.add(Book("Book3"))
# Main.add(Book("Book2"))
# Main.add('Kdkkkkdkdkdd')
#
# Main.show_all_magazines()
# print('--------------------------')
# Main.show_all_books()

#
#
# Приклад:
#
#
#
# Main.add(Magazine(‘Magazine1’))
#
#     Main.add(Book(‘Book1’))
#
#     Main.add(Magazine(‘Magazine3’))
#
#     Main.add(Magazine(‘Magazine2’))
#
#     Main.add(Book(‘Book2’))
#
#
#
#     Main.show_all_magazines()
#
#     print(‘-‘ * 40)
#
#     Main.show_all_books()
#
#
#
#
#
# для перевірки класів використовуємо метод isinstance, приклад:
#
#
#
#
#
# user = User(‘Max’, 15)
#
# shape = Shape()
#
#
#
# isinstance(max, User) -> True
#
# isinstance(shape, User) -> False

