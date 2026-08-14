from sys import maxsize


class Contact:
    def __init__(
            self,
            firstname=None, middlename=None, lastname=None, nickname=None,
            title=None, company=None, address=None,
            all_phones_from_home_page = None, all_phones_from_view_page = None,
            all_emails_from_home_page = None,
            homephone=None, mobilephone=None, workphone=None,
            email=None, email2=None, email3=None,
            homepage=None,
            bday=None, bmonth=None, byear=None,
            aday=None, amonth=None, ayear=None, id = None
    ):
        self.firstname = firstname or ""
        self.middlename = middlename or ""
        self.lastname = lastname or ""
        self.nickname = nickname or ""
        self.title = title or ""
        self.company = company or ""
        self.address = address or ""
        self.homephone = homephone or ""
        self.mobilephone = mobilephone or ""
        self.workphone = workphone or ""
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
        self.id = id
        self.all_phones_from_home_page = all_phones_from_home_page
        self.all_phones_from_view_page = all_phones_from_view_page
        self.all_emails_from_home_page = all_emails_from_home_page

    def __repr__(self):
        return (f"<{self.id}:{self.firstname}:{self.lastname}:{self.address}:"
                f"{self.all_phones_from_home_page}:"
                f"{self.all_emails_from_home_page}>")

    def __eq__(self, other):
        return ((self.id is None or other.id is None or self.id == other.id) and
                self.firstname == other.firstname and self.lastname == other.lastname)

    def id_or_max(self):
        if self.id:
            return int(self.id)
        else:
            return maxsize
