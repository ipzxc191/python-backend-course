# n = 5
# def sum_to_n(n):
#     if n == 0:
#         return 0
#     return n + sum_to_n(n - 1)

# print(sum_to_n(n))

# def factorial(n):
#     if n == 1:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(n))

# def reverse_string(text):
#     if text == '':
#         return text
#     return reverse_string(text[1:]) + text[0]
    
# print(reverse_string('python'))

# Напишите рекурсивную функцию `list_all_files(path)`, возвращающую плоский список полных путей ко всем файлам внутри указанной папки и всех вложенных папок (без разделения на файлы и папки в выводе — только итоговый список путей к файлам).

# инструменты: библиотека os и рекурсия
# логика: получаем адрес (параметром функции)
#         проходимся циклом по всем папкам listdir() забирая название
#         внутри цикла создаем путь до папки из списка listdir() с помощью path.join()
#         проверяем путь на условие папка это или файл isdir()
# ветвление: если адрес файл - это базовый случай
#           если адрес папка - запускаем функцию с адресом следующей папки
# import os
# from pprint import pprint

# def list_all_files(path):
#     list_files = []
    
#     for name in os.listdir(path):
#         full_path = os.path.abspath(os.path.join(path, name))
        
#         if os.path.isdir(full_path):
#             list_files += list_all_files(full_path)
#         else:
#             list_files.append(full_path)
            
#     return list_files

# lst_files = list_all_files(".")

# pprint(lst_files)

from datetime import datetime

now = datetime.now()
timestamp = now.timestamp()

print(timestamp)

restored = datetime.fromtimestamp(timestamp)
print(restored)