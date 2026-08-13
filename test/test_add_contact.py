# -*- coding: utf-8 -*-
from model.contact import Contact

def test_add_contact(app):
    old_contacts = app.contact.get_contact_list()
    contact = Contact(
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
    app.contact.create(contact)
    assert len(old_contacts) + 1 == app.contact.count()
    new_contacts = app.contact.get_contact_list()
    old_contacts.append(contact)
    assert sorted(old_contacts, key=Contact.id_or_max) == sorted(new_contacts, key=Contact.id_or_max)

# def test_add_empty_contact(app):
#     old_contacts = app.contact.get_contact_list()
#     contact = Contact(
#         firstname="",
#         middlename="",
#         lastname="",
#         nickname="",
#         title="",
#         company="",
#         address="",
#         home="",
#         mobile="",
#         work="",
#         email="",
#         email2="",
#         email3="",
#         homepage="",
#         bday="",
#         bmonth="-",
#         byear="",
#         aday="",
#         amonth="-",
#         ayear=""
#     )
#     app.contact.create(contact)
#     new_contacts = app.contact.get_contact_list()
#     assert len(old_contacts) + 1 == len(new_contacts)
#     old_contacts.append(contact)
#     assert sorted(old_contacts, key=Contact.id_or_max) == sorted(new_contacts, key=Contact.id_or_max)
