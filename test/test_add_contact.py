# -*- coding: utf-8 -*-
from model.contact import Contact

def test_add_contact(app):
    app.session.login(username="admin", password="secret")
    app.contact.open_add_contact_page()
    app.contact.create(Contact(
        firstname="ewrewr",
        middlename="dfcfvgxdzgv",
        lastname="gvfcxgfd",
        nickname="sdfdgfg",
        title="sfdsgfdg",
        company="dsfgdgfg",
        address="dsfdfrdg",
        home="jhvjghdf",
        mobile="dvfjhgsjkd",
        work="bdhghgs",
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
    ))
    app.session.logout()

def test_add_empty_contact(app):
    app.session.login(username="admin", password="secret")
    app.contact.open_add_contact_page()
    app.contact.create(Contact(
        firstname="",
        middlename="",
        lastname="",
        nickname="",
        title="",
        company="",
        address="",
        home="",
        mobile="",
        work="",
        email="",
        email2="",
        email3="",
        homepage="",
        bday="",
        bmonth="-",
        byear="",
        aday="",
        amonth="-",
        ayear=""
    ))
    app.session.logout()
