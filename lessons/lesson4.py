# import filecmp

# ___________debugger_______________

# res = []
#
# for i in range(11):
#     tmp = i**2
#     res.append(tmp)
#
# res = []
# print('Start')
# def func():
#     for i in range(5):
#         tmp = i**2
#         res.append(tmp)
# func()
#
# print('Finish')



#______________errors____________________
#
# try:
#     kdkdkdkkkkdkd
#     # print(0/1)
# # except NameError as en:
# #     print("fixed", en)
# # except ZeroDivisionError:
# #     print("fixed zero ")
#
# except Exception as e:
#     print(e)
# else:
#     print('All ok')
# finally:
#     print('finally')
#
# print('Hello error')


#_______генератори_____________________

# g = (i for i in range(10))
#
# print(next(g))
# print ('some work')
# print(next(g))


# def gen(name:str):
#     for char in name:
#         yield char
#         print('Hello')
#
#
# g = gen('Alex')
# print(next(g))
# print('some')
# print(next(g))
#

#
# def gen():
#         yield 1
#         print('Hello')
#         yield 2
#         yield 3
#         print('Hello 4')
#         yield 4
#         return 'My return value'
#
#
# g = gen()
# try:
#     print(next(g))
#     print('some')
#     print(next(g))
#     print(next(g))
#     print(next(g))
#     print(next(g))
# except StopIteration as e:
#     print(e)


# команди учасників

# def gen1(n):
#     for i in range(1,n+1):
#         yield f'{i} - Team1'
#
#
# def gen2(n):
#     for i in range(1,n+1):
#         yield f'{i} - Team2'
#
# teams = [gen1(5),gen2(5)]
#
# while teams:
#     team = teams.pop(0)
#     try:
#         print(next(team))
#         teams.append(team)
#     except StopIteration:
#         pass


#_____генерація імені файла______________uuid________

# import uuid
#
# def gen_name_file():
#     pattern = '{}.jpg'
#     while True:
#         yield pattern.format(uuid.uuid1())
#
# filenames = gen_name_file()
# print(next(filenames))

# def my_range(length):
#     counter = 0
#     while counter < length:
#         yield counter
#         counter += 1
# for i in my_range(3):
#         print(i)


#____________Робота з файлами_________________

# my_file = open('lessons/1.txt')
# print(my_file.read())
# my_file.close()

#_____нова конструкція з закриванням файлу_________

# try:
#     with open('lessons/1.txt') as file:
#         #print(file.read())
#         # print(file.readline())
#         # print(file.readline())
#         # print(file.readlines()) #array
#         # for line in file:
#         #     print(line)
#
# except Exception as e:
#     print(e)

#_____режими_________


#-----запис
# try:
#     with open('lessons/2.txt', 'w') as file:
#         file.write('Hello world and i\nHello')
# except Exception as e:
#     print(e)


#--------add__________
# try:
#     with open('lessons/2.txt', 'a') as file:
#         file.write('\nYou are welcome my friend ')
# except Exception as e:
#     print(e)

#--------створює файл__________
# try:
#     with open('lessons/3.txt', 'x') as file:
#         file.write('\nYou are welcome my friend ')
# except Exception as e:
#     print(e)


#______write-read_______________
# try:
#     with open('lessons/2.txt', 'w+') as file:
#         file.write('You are welcome my friend')
#         file.seek(0)
#         print(file.read())
# except Exception as e:
#     print(e)


#______read-write_______________
# try:
#     with open('lessons/2.txt', 'r+') as file:
#         file.read('You are welcome my friend')
#         file.seek(0)
#         file.write()
# except Exception as e:
#     print(e)


# #_______бінарні данні___картинка__________
# import uuid
#
# def gen_name_file():
#     pattern = '{}.jpg'
#     while True:
#         yield pattern.format(uuid.uuid1())
#
# filenames = gen_name_file()
# print(next(filenames))
#
# try:
#     with open('lessons/images.jpeg', 'rb') as file:
#         data = file.read()
#         with open(next(gen_name_file()), 'wb') as file2:
#             file2.write(data)
# except Exception as e:
#     print(e)


#______бібліотеки pickle and json_______
#
# import pickle
# import json
# from encodings import utf_8
# from typing import TypedDict
# from unittest import case
#
# User = TypedDict('User', {'name': str, 'age': int})
# users:list[User] = [
#     {'name': 'Max',"age": 10 },
#     {'name': 'Alex',"age": 20 },
#     {'name': 'Maria',"age": 30 },
#     {'name': 'Roma',"age": 40 },
#     {'name': "Ivan","age": 50 },
# ]

# try:
#     with open('users.json', 'w', encoding='utf_8') as file:
#         json.dump(users, file, indent=4)
# except Exception as e:
#     print(e)

# try:
#     with open('users.json', 'r') as file:
#         users:list[User] = json.load(file)
#         print(users)
#         for user in users:
#             print(user)
# except Exception as e:
#     print(e)


#______з pickle_____________
# try:
#     with open('users.data', 'wb') as file:
#         pickle.dump(users, file)
# except Exception as e:
#     print(e)

# try:
#     with open('users.data', 'rb') as file:
#         users:list[User] = pickle.load(file)
#         print(users)
#         for user in users:
#             print(user)
# except Exception as e:
#     print(e)




#______Pattern match_____________

# any = input('enter any:')
#
# match any:
#     case 'hi':
#         print('hello')
#     case 'bye':
#         print('goodbye')
#     case _:
#         print('invalid input')


# a = ['lefts', '200s', 'something55s', 'kk']
#
# match a:
#     case 'left',value:
#         print('left1', value)
#     case 'right', value:
#         print('right1', value)
#     case a,b,c:
#         print("three cases: ",a +"," ,b + ",", c)
#     case _:
#         print("error")


# user_dict = {"name": 'Alexa', 'age': 25}
#
# class User:
#     __match_args__ = ("name", "age")
#     def __init__(self, name: str, age: int):
#         self.name = name
#         self.age = age
#
# user = User("Max", 35)

# def matcher(source: User|dict):
#     if isinstance(source, dict):
#         print(source["name"], source["age"])
#     elif isinstance(source, User):
#         print(source.name, source.age)

#-------через match__________
#
# def matcher(source: User|dict):
#    match source:
#         case User(name, age):
#             print(name, age)
#         case {'name': "Alex" as name, 'age': age}: # ще перевірка на ім'я
#             print(name, age)
#
# matcher(user_dict)
# matcher(user)


##############################################################################


#-------------HOMEWORK-------------------------

# #tекстовий урок
# BE. Python core. task 4
#
#
# 1) Створити файл email.txt та наповнити його інформацію наступного формату (використайте для цього ШІ).
#
# 9d3dc7094d3dcb31ffe2960ad891dd04 34hrap@gmail.com
#
# ec4f2883e9eb74770d02b30f06659a5f tele_nat@mail.i
#
# 44ab3c993daee2a9655925d53fbdd7bf telepaev.sn@gmail.com
#
# ….
#
# ваша задача:  записати в новий файл тільки email’ /-ли з доменом gmail.com
#
#
#
#
#
#
#
# 2) Створити записну книжку покупок:
#
# – у покупки повинна бути id, назва і ціна
#
# – всі покупки зберігаємо в файлі
#
#
#
# з функціоналу:
#
#  * вивід всіх покупок
#
#  * має бути змога додавати покупку в книгу
#
# * має бути змога шукати по будь-якому полю покупку
#
# * має бути змога показати найдорожчу покупку
#
# * має бути можливість видаляти покупку по id
#
# (ну і меню на це все)
#
#
#
#
#
# *********Кому буде замало? ось завдання зі співбесіди
#
#
#
# Є ось такий список:
#
# data = [
#
#     [
#
#         {“id”: 1110, “field”: {}},
#
#         {“id”: 1111, “field”: {}},
#
#         {“id”: 1112, “field”: {}},
#
#         {“id”: 1113, “field”: {}},
#
#         {“id”: 1114, “field”: {}},
#
#         {“id”: 1115, “field”: {}},
#
#     ],
#
#     [
#
#         {“id”: 1110, “field”: {}},
#
#         {“id”: 1120, “field”: {}},
#
#         {“id”: 1122, “field”: {}},
#
#         {“id”: 1123, “field”: {}},
#
#         {“id”: 1124, “field”: {}},
#
#         {“id”: 1125, “field”: {}},
#
#
#
#     ],
#
#     [
#
#         {“id”: 1130, “field”: {}},
#
#         {“id”: 1131, “field”: {}},
#
#         {“id”: 1122, “field”: {}},
#
#         {“id”: 1132, “field”: {}},
#
#         {“id”: 1133, “field”: {}},
#
#
#
#     ]
#
# ]
#
#
#
# потрібно брати по черзі з кожного списку id і класти в список res.  Якщо таке значення вже є в результуючому списку, то брати наступне з того ж підсписку
#
#
#
# з даним списком має вийти ось такий результат:
#
# res = [1110, 1120, 1130, 1111, 1122, …….]










