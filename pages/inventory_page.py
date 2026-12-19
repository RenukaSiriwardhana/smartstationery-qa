class InventoryPage:
    def __init__(self, page):
        self.page = page

    def goto_products(self):
        # Inventory menu to go
        self.page.wait_for_timeout(3000)
        self.page.goto("https://smartstationeryrs.odoo.com/odoo/inventory/products", wait_until="load", timeout=60000)
        self.page.wait_for_timeout(3000)

    def get_stock(self, product_name):
        card = self.page.get_by_role("link", name=f"{product_name} Add to Favorites 100")
        card.wait_for(state="visible", timeout=15000)
        return card.inner_text()