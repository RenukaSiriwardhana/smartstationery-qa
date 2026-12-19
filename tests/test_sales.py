from pages.sales_page import SalesPage

def test_create_sales_order(logged_in_page):
    sales = SalesPage(logged_in_page)
    sales.goto_new_quotation()
    sales.select_customer("test customer")
    sales.add_product("Blue Pen", 10)
    sales.save()
    sales.confirm()
    print("✅ Sales Order Test Passed!")
def test_bug001_invoice_tax_confirmed(logged_in_page):
    sales = SalesPage(logged_in_page)
    sales.goto_new_quotation()
    sales.select_customer("test customer")
    sales.add_product("Blue Pen", 10)
    sales.save()
    sales.confirm()
    sales.create_invoice()
    sales.save()

    total = sales.get_invoice_total()
    print(f"Invoice Total: {total}")

    assert "1,180" in total
    print("✅BUG-001 confirmed: Invoice total is 1180 (18% tax)")


def test_bug002_overselling_confirmed(logged_in_page):
    sales = SalesPage(logged_in_page)
    sales.goto_new_quotation()
    sales.select_customer("test customer")
    sales.add_product("Blue Pen", 81)
    sales.save()
    sales.confirm()
    print("✅ BUG-002 confirmed: System allows selling 81 when stock is 80")