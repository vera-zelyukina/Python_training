from random import randrange
from model.contact import Contact

def test_modify_contact(app):
    if app.contact.count() == 0:
        app.contact.create(Contact(firstname="test"))
    old_contacts = app.contact.get_contact_list()
    index = randrange(len(old_contacts))
    contact = Contact(
        firstname="ewrewr1",
        middlename="dfcfvgxdzgv1",
        lastname="gvfcxgfd1",
        nickname="sdfdgfg1",
        title="sfdsgfdg1",
        company="dsfgdgfg1",
        address="dsfdfrdg1",
        homephone="jhvjghdf1",
        mobilephone="dvfjhgsjkd1",
        workphone="bdhghgs1",
        email="sbahduid1",
        email2="dsbhugf1",
        email3="jdsnhff1",
        homepage="wqdrsdd1",
        bday="13",
        bmonth="July",
        byear="1901",
        aday="14",
        amonth="August",
        ayear="1921"
    )
    contact.id = old_contacts[index].id
    app.contact.modified_contact_by_index(index, contact)
    assert len(old_contacts) == app.contact.count()
    new_contacts = app.contact.get_contact_list()
    old_contacts[index] = contact
    assert sorted(old_contacts, key=Contact.id_or_max) == sorted(new_contacts, key=Contact.id_or_max)