from pages.sales_page import SalesPage

def test_create_sales_order(logged_in_page):
    sales = SalesPage(logged_in_page)
    sales.goto_new_quotation()
    sales.select_customer("test customer")
    sales.add_product("Blue Pen", 10)
    sales.save()
    sales.confirm()
    print("✅ Sales Order Test Passed!")