import jsonpickle
import os.path
import random
import string
from model.contact import Contact
import getopt
import sys
import re


try:
    opts, args = getopt.getopt(sys.argv[1:], "n:f:", ["number of contacts", "file"])
except getopt.GetoptError as err:
    getopt.usage()
    sys.exit(2)


f="data/contacts.json"

for opt, arg in opts:
    if opt == "-n":
        n = int(arg)
    elif opt == "-f":
        f = arg


# def random_string(prefix, maxlen):
#     # Создаем набор символов: 52 буквы + 10 цифр + 32 знака препинания + 10 пробелов
#     simbols = string.ascii_letters + string.digits + string.punctuation + " "*10
#     return (prefix +    # Добавлям префикс в начало
#             "".join(    # Склеивам список символов в одну строку
#                 [random.choice(simbols) for i in range(     # Случайный символ из набора simbols
#                  random.randrange(maxlen)                   # Cлучайная длина от 0 до maxlen-1
#                 )]
#             ))

def random_string(prefix="qwert", maxlen=10):
    # Убираем обратный слеш из набора пунктуации
    safe_punctuation = string.punctuation.replace("\\", "")
    # Создаем набор символов: 52 буквы + 10 цифр + 31 знака препинания + 10 пробелов
    symbols = string.ascii_letters + string.digits + safe_punctuation + " "*10
    # Выбираем случайную длина от 0 до maxlen-1
    length = random.randrange(maxlen)
    # Для каждой позиции выбираем случайный символ
    random_part = "".join(random.choice(symbols) for _ in range(length))
    # Склеиваем с префиксом
    result = prefix + random_part
    # Заменяем любые последовательности пробелов на один пробел
    result = re.sub(r' +', ' ', result)
    # Убираем пробелы с краёв строки
    return result.strip()

def random_phone(prefix="", maxlen=10):
    #  Создаем набор символов: цифры + спецсимволы телефона
    symbols = string.digits + "()- " * 3
    # Выбираем случайную длина от 0 до maxlen-1
    length = random.randrange(maxlen)
    # Для каждой позиции выбираем случайный символ
    random_part = "".join(random.choice(symbols) for _ in range(length))
    return prefix + random_part


def random_email(prefix="mail", maxlen=10):
    # Символы для локальной части (до @) без спецсимволов вроде пробелов, скобок, кавычек
    local_chars = string.ascii_letters + string.digits + "._-"
    # Генерируем локальную часть
    local_length = random.randrange(maxlen)
    local_part = prefix + "".join(random.choice(local_chars) for _ in range(local_length))
    # Случайный домен из списка
    domains = ["test.com", "mail.ru", "example.org", "yandex.ru", "gmail.com"]
    domain = random.choice(domains)
    return f"{local_part}@{domain}"

testdata = [
    # Полностью заполненный контакт
    Contact(
        firstname=random_string("firstname", 10),
        lastname=random_string("lastname", 10),
        address=random_string("address", 40),
        homephone=random_phone("+7", 10),
        mobilephone=random_phone("+7", 10),
        workphone=random_phone("+7", 10),
        email=random_email("user1", 8),
        email2=random_email("user2", 8),
        email3=random_email("user3", 8)
    ),
    # Только имя-фамилия
    Contact(
        firstname=random_string("firstname", 10),
        lastname=random_string("lastname", 10)
    ),
    # Только телефоны
    Contact(
        firstname=random_string("firstname", 10),
        homephone=random_phone("+7", 10),
        mobilephone=random_phone("+7", 10)
    ),
    # Только email
    Contact(
        firstname=random_string("firstname", 10),
        email=random_email("user1", 8),
        email2=random_email("user2", 8)
    ),
    # Пустой контакт
    Contact()
]




file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f)
with open(file, "w") as outfile:
    jsonpickle.set_encoder_options("json", indent=2)
    outfile.write(jsonpickle.encode(testdata, keys=False))