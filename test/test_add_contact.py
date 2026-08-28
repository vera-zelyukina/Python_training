import re
from model.contact import Contact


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

#@pytest.mark.parametrize("contact", testdata, ids=[repr(x) for x in testdata])

def test_add_contact(app, json_contacts):
    contact = json_contacts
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

