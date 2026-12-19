from pages.inventory_page import InventoryPage

def test_blue_pen_stock(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.goto_products()

    text = inventory.get_stock("Blue Pen")
    print(f"Card Text: {text}")

    assert "80" in text and "On Hand" in text
    print("✅ Blue Pen stock is 80. Test Passed!")