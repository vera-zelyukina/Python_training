# -*- coding: utf-8 -*-
import re

from model.contact import Contact
import pytest
import random
import string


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

"""
testdata = Contact(
        firstname="ewrewr",
        middlename="dfcfvgxdzgv",
        lastname="gvfcxgfd",
        nickname="sdfdgfg",
        title="sfdsgfdg",
        company="dsfgdgfg",
        address="dsfdfrdg",
        homephone="jhvjghdf",
        mobilephone="dvfjhgsjkd",
        workphone="bdhghgs",
        email="sbahduid",
        email2="dsbhugf",
        email3="jdsnhff",
        homepage="wqdrsdd",
        bday="12",
        bmonth="June",
        byear="1900",
        aday="13",
        amonth="July",
        ayear="1920"
    )
"""
def clear(s):
    return re.sub("[() -]", "", s) if s is not None else ""

@pytest.mark.parametrize("contact", testdata, ids=[repr(x) for x in testdata])
def test_add_contact(app, contact):
    old_contacts = app.contact.get_contact_list()
    app.contact.create(contact)
    assert len(old_contacts) + 1 == app.contact.count()

    new_contacts = app.contact.get_contact_list()

    phones = [contact.homephone, contact.mobilephone, contact.workphone]
    cleaned_phones = [clear(p) for p in phones if p is not None and p != ""]
    contact.all_phones_from_home_page = "".join(cleaned_phones)

    emails = [contact.email, contact.email2, contact.email3]
    cleaned_emails = [em.strip() for em in emails if em != ""]
    contact.all_emails_from_home_page = "".join(cleaned_emails)

    old_contacts.append(contact)

    assert sorted(old_contacts, key=Contact.id_or_max) == sorted(new_contacts, key=Contact.id_or_max)

