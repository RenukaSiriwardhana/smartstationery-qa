class SalesPage:
    def __init__(self, page):
        self.page = page

    def goto_new_quotation(self):
        self.page.goto("https://smartstationeryrs.odoo.com/odoo/sales/new", wait_until="load", timeout=60000)
        self.page.wait_for_timeout(3000)

    def select_customer(self, customer_name):
        self.page.get_by_role("combobox", name="Customer").fill(customer_name)
        self.page.get_by_role("option", name=customer_name, exact=True).click()

    def add_product(self, product_name, quantity):
        self.page.get_by_role("button", name="Add Line").click()
        self.page.wait_for_timeout(1000)

        # Product combobox to type
        self.page.locator("textarea").fill(product_name.lower())
        self.page.wait_for_timeout(1000)
        self.page.get_by_role("option", name=product_name).click()

        # Quantity to add
        self.page.get_by_role("cell", name="1.00").get_by_role("textbox").fill(str(quantity))

    def save(self):
        save_btn = self.page.get_by_role("button", name="Save manually")
        save_btn.wait_for(state="visible", timeout=15000)
        save_btn.click()

    def confirm(self):
        self.page.get_by_role("button", name="Confirm").click()

    def create_invoice(self):
        invoice_btn = self.page.get_by_role("button", name="Create Invoice")
        invoice_btn.wait_for(state="visible", timeout=15000)
        invoice_btn.click()
        self.page.wait_for_timeout(3000)

    def get_invoice_total(self):
        # Invoice to get the total
        return self.page.locator("span[name='amount_total']").inner_text()