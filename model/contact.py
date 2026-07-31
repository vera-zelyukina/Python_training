class Contact:
    def __init__(
            self,
            firstname=None, middlename=None, lastname=None, nickname=None,
            title=None, company=None, address=None, home=None, mobile=None,
            work=None, email=None, email2=None, email3=None, homepage=None,
            bday=None, bmonth=None, byear=None, aday=None, amonth=None, ayear=None,
    ):
        self.firstname = firstname or ""
        self.middlename = middlename or ""
        self.lastname = lastname or ""
        self.nickname = nickname or ""
        self.title = title or ""
        self.company = company or ""
        self.address = address or ""
        self.home = home or ""
        self.mobile = mobile or ""
        self.work = work or ""
        self.email = email or ""
        self.email2 = email2 or ""
        self.email3 = email3 or ""
        self.homepage = homepage or ""
        self.bday = bday or ""
        self.bmonth = bmonth or "-"
        self.byear = byear or ""
        self.aday = aday or ""
        self.amonth = amonth or "-"
        self.ayear = ayear or ""





