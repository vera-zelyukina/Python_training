from model.group import Group

def test_add_group(app):
    app.session.login(username="admin", password="secret")
    app.group.modified_first_group(Group(name="qwert1", header="qwerty1", footer="qwertyu1"))
    app.session.logout()