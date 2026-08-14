import re
from random import randrange


def test_phones_on_home_page(app):
    index = randrange(app.contact.count())
    contact_from_home_page = app.contact.get_contact_list()[index]
    contact_from_edit_page = app.contact.get_contact_info_from_edit_page(index)
    assert contact_from_home_page.firstname == contact_from_edit_page.firstname
    assert contact_from_home_page.lastname == contact_from_edit_page.lastname
    assert contact_from_home_page.address == contact_from_edit_page.address
    assert contact_from_home_page.id == contact_from_edit_page.id
    assert (contact_from_home_page.all_phones_from_home_page ==
            merge_phones_like_on_home_page(contact_from_edit_page))
    assert (contact_from_home_page.all_emails_from_home_page ==
            merge_emails_like_on_home_page(contact_from_edit_page))

def clear(s):
    return re.sub("[() -]", "", s) if s is not None else ""   # Убрать скобки и дефисы

def merge_phones_like_on_home_page(contact):
    phones = [contact.homephone, contact.mobilephone, contact.workphone]
    # Убираем None, очищаем, убираем пустые
    cleaned = [clear(p) for p in phones if p is not None and p != ""]
    # Склеиваем через перенос строки
    return "\n".join(cleaned)

def merge_emails_like_on_home_page(contact):
    emails = [contact.email, contact.email2, contact.email3]
    # Убираем пустые значения и пробелы по краям
    cleaned = [em.strip() for em in emails if em != ""]
    return "".join(cleaned)
