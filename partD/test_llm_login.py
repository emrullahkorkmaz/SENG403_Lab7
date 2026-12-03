import re

import pytest
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:3000"
VALID_EMAIL = "admin@juice-sh.op"      # default seeded Juice Shop account
VALID_PASSWORD = "admin123"
WRONG_PASSWORD = "definitely-wrong-123"


def dismiss_overlays(page: Page) -> None:
    """Close the welcome dialog and the cookie banner if they are shown."""
    welcome = page.get_by_role("button", name="Close Welcome Banner")
    try:
        welcome.click(timeout=3000)
    except Exception:
        pass
    cookie = page.get_by_role("button", name=re.compile("dismiss cookie message", re.I))
    try:
        cookie.click(timeout=2000)
    except Exception:
        pass


def open_login(page: Page) -> None:
    page.goto(f"{BASE_URL}/#/login")
    dismiss_overlays(page)
    expect(page.locator("#email")).to_be_visible()


def fill_and_submit(page: Page, email: str, password: str) -> None:
    page.locator("#email").fill(email)
    page.locator("#password").fill(password)
    page.locator("#loginButton").click()


def test_login_with_correct_credentials(page: Page) -> None:
    open_login(page)
    fill_and_submit(page, VALID_EMAIL, VALID_PASSWORD)

    # Rule U: product list "All Products" is shown after correct login
    expect(page).to_have_url(re.compile(r"/#/search"))
    expect(page.get_by_text("All Products", exact=True)).to_be_visible()

    # Rule U: account menu shows the customer's e-mail and "Logout"
    page.locator("#navbarAccount").click()
    menu = page.get_by_role("menu")
    expect(menu).to_be_visible()
    expect(menu.get_by_text(VALID_EMAIL)).to_be_visible()
    expect(page.locator("#navbarLogoutButton")).to_be_visible()
    expect(page.locator("#navbarLogoutButton")).to_contain_text("Logout")


def test_login_with_wrong_password(page: Page) -> None:
    open_login(page)
    fill_and_submit(page, VALID_EMAIL, WRONG_PASSWORD)

    # Error message is shown and we stay on the login page
    expect(page.get_by_text("Invalid email or password.")).to_be_visible()
    expect(page).to_have_url(re.compile(r"/#/login"))

    # Not logged in: account menu offers Login, no Logout, no product list
    expect(page.get_by_text("All Products", exact=True)).to_have_count(0)
    page.locator("#navbarAccount").click()
    expect(page.locator("#navbarLoginButton")).to_be_visible()
    expect(page.locator("#navbarLogoutButton")).to_have_count(0)
