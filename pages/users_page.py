class UsersPage:
    def __init__(self, page):
        self.page = page

    def goto_users(self):
        self.page.goto("https://smartstationeryrs.odoo.com/odoo/settings/users", wait_until="load", timeout=60000)
        self.page.wait_for_timeout(3000)

    def open_user(self, user_name):
        self.page.get_by_role("cell", name=user_name).click()
        self.page.wait_for_timeout(2000)

    def get_accounting_access(self):
        accounting_field = self.page.get_by_role("textbox", name="Accounting?")
        accounting_field.wait_for(state="visible", timeout=15000)
        return accounting_field.input_value()