import jsonpickle
import os.path
import random
import string
from model.group import Group
import getopt
import sys


try:
    opts, args = getopt.getopt(sys.argv[1:], "n:f:", ["number of groups", "file"])
except getopt.GetoptError as err:
    getopt.usage()
    sys.exit(2)

n=5
f="data/groups.json"

for opt, arg in opts:
    if opt == "-n":
        n = int(arg)
    elif opt == "-f":
        f = arg


def random_string(prefix, maxlen):
    # Создаем набор символов: 52 буквы + 10 цифр + 32 знака препинания + 10 пробелов
    simbols = string.ascii_letters + string.digits + string.punctuation + " "*10
    return (prefix +    # Добавлям префикс в начало
            "".join(    # Склеивам список символов в одну строку
                [random.choice(simbols) for i in range(     # Случайный символ из набора simbols
                 random.randrange(maxlen)                   # Cлучайная длина от 0 до maxlen-1
                )]
            ))

testdata = [Group(name = "", header = "", footer = "")] + [
    Group(name = random_string("name", 10),
          header = random_string("header", 20),
          footer = random_string("footer", 20))
    for x in range(n)
    ]

file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f)
with open(file, "w") as outfile:
    jsonpickle.set_encoder_options("json", indent=2)
    outfile.write(jsonpickle.encode(testdata, keys=False))