# -*- coding: utf-8 -*-
import pytest
from model.group import Group
import random
import string


def random_string(prefix, maxlen):
    # Создаем набор символов: 52 буквы + 10 цифр + 32 знака препинания + 10 пробелов
    simbols = string.ascii_letters + string.digits + string.punctuation + " "*10
    return (prefix +    # Добавлям префикс в начало
            "".join(    # Склеивам список символов в одну строку
                [random.choice(simbols) for i in range(     # Случайный символ из набора simbols
                 random.randrange(maxlen)                   # Cлучайная длина от 0 до maxlen-1
                )]
            ))

testdata = [
    Group(name = name, header = header, footer = footer)
    for name in ["", random_string("name", 10)]
    for header in ["", random_string("header", 20)]
    for footer in ["", random_string("footer", 20)]
    ]

@pytest.mark.parametrize("group", testdata, ids=[repr(x) for x in testdata])
def test_add_group(app, group):
    old_groups = app.group.get_group_list()
    app.group.create(group)
    assert len(old_groups) +1 == app.group.count()
    new_groups = app.group.get_group_list()
    old_groups.append(group)
    assert sorted(old_groups, key=Group.id_or_max) == sorted(new_groups, key=Group.id_or_max)
