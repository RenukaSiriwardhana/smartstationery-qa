import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

load_dotenv()

LOGIN_URL = "https://smartstationeryrs.odoo.com/web/login"

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()

@pytest.fixture(scope="function")
def logged_in_page(page):
    page.goto(LOGIN_URL, wait_until="domcontentloaded")

    login = page.locator("input[name='login']")
    login.wait_for(state="visible", timeout=15000)
    login.fill(os.getenv("ODOO_EMAIL"))

    password = page.locator("input[name='password']")
    password.fill(os.getenv("ODOO_PASSWORD"))
    password.press("Enter")

    page.wait_for_function(
        "() => !location.pathname.includes('/web/login')",
        timeout=15000,
    )
    yield page