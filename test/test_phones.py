import re


def test_phones_on_home_page(app):
    contact_from_home_page = app.contact.get_contact_list()[0]
    contact_from_edit_page = app.contact.get_contact_info_from_edit_page(0)
    assert (contact_from_home_page.all_phones_from_home_page ==
            merge_phones_like_on_home_page(contact_from_edit_page))

def test_phones_on_contact_view_page(app):
    contact_from_view_page = app.contact.get_contact_from_view_page(0)
    contact_from_edit_page = app.contact.get_contact_info_from_edit_page(0)
    assert (contact_from_view_page.all_phones_from_view_page ==
            merge_phones_like_on_view_page(contact_from_edit_page))
    
def clear(s):
    return re.sub("[() -]", "", s) if s is not None else ""   # Убрать скобки и дефисы

def merge_phones_like_on_home_page(contact):
    phones = [contact.homephone, contact.mobilephone, contact.workphone]
    # Убираем None, очищаем, убираем пустые
    cleaned = [clear(p) for p in phones if p is not None and p != ""]
    # Склеиваем через перенос строки
    return "\n".join(cleaned)
    # return "\n".join(                               # 5. Склеить через перенос строки
    #     filter(lambda x: x != "",                   # 4. Убрать пустые строки
    #            map(lambda x: clear(x),              # 3. Очистить каждый телефон
    #                filter(lambda x: x is not None,  # 2. Убрать None
    #                       [contact.homephone,       # 1. Исходный список
    #                        contact.mobilephone,
    #                        contact.workphone]
    #                       )
    #                )
    #            )
    # )

def merge_phones_like_on_view_page(contact):
    phones = []
    # Если поля не None и не состоит только из пробелов
    if contact.homephone and contact.homephone.strip():
        phones.append(f"H: {contact.homephone}")
    if contact.mobilephone and contact.mobilephone.strip():
        phones.append(f"M: {contact.mobilephone}")
    if contact.workphone and contact.workphone.strip():
        phones.append(f"W: {contact.workphone}")
    # Склеиваем через перенос строки
    return "\n".join(phones)