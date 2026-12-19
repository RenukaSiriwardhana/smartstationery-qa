def test_login_success(logged_in_page):
    assert "odoo" in logged_in_page.url.lower()
    print("✅ Odoo Login Test Passed!")