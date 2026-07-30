from model.group import Group

def test_add_group_name(app):
    app.group.modify_first_group(Group(name="qwert1"))

def test_add_group_header(app):
    app.group.modify_first_group(Group(header="qwerty1"))

def test_add_group_footer(app):
    app.group.modify_first_group(Group(footer="qwertyu1"))
