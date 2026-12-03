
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








