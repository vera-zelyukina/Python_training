from model.contact import Contact

def test_modify_contact(app):
    if app.contact.count() == 0:
        app.contact.create(Contact(firstname="test"))
    app.contact.modified_first_contact(Contact(
        firstname="ewrewr1",
        middlename="dfcfvgxdzgv1",
        lastname="gvfcxgfd1",
        nickname="sdfdgfg1",
        title="sfdsgfdg1",
        company="dsfgdgfg1",
        address="dsfdfrdg1",
        home="jhvjghdf1",
        mobile="dvfjhgsjkd1",
        work="bdhghgs1",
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
    ))