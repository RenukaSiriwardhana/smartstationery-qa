from pages.users_page import UsersPage

def test_sales_staff_no_accounting(logged_in_page):
    users = UsersPage(logged_in_page)
    users.goto_users()
    users.open_user("Sales Staff")

    access = users.get_accounting_access()
    print(f"Accounting Access: {access}")

    assert access == "No"
    print("✅ TC-004 Passed: Sales Staff cannot access Accounting")