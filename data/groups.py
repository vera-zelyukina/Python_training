# -*- coding: utf-8 -*-
import random
import string
from model.group import Group


testdata = [
    Group(name = "name1", header = "header1", footer = "footer1"),
    Group(name = "name2", header = "header2", footer = "footer2")
]

#
# def random_string(prefix, maxlen):
#     # Создаем набор символов: 52 буквы + 10 цифр + 32 знака препинания + 10 пробелов
#     simbols = string.ascii_letters + string.digits + string.punctuation + " "*10
#     return (prefix +    # Добавлям префикс в начало
#             "".join(    # Склеивам список символов в одну строку
#                 [random.choice(simbols) for i in range(     # Случайный символ из набора simbols
#                  random.randrange(maxlen)                   # Cлучайная длина от 0 до maxlen-1
#                 )]
#             ))
#
# testdata = [
#     Group(name = name, header = header, footer = footer)
#     for name in ["", random_string("name", 10)]
#     for header in ["", random_string("header", 20)]
#     for footer in ["", random_string("footer", 20)]
#     ]