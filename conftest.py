import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

load_dotenv()

LOGIN_URL = "https://smartstationeryrs.odoo.com/web/login"

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        headless = os.getenv("CI") == "true"
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()
        yield page
        browser.close()

@pytest.fixture(scope="function")
def logged_in_page(page):
    login_page = LoginPage(page)
    login_page.goto(LOGIN_URL)
    login_page.login(os.getenv("ODOO_EMAIL"), os.getenv("ODOO_PASSWORD"))
    login_page.wait_for_login()
    yield page