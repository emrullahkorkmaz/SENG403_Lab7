# Part B. UI tests: Playwright opens Juice Shop in a real browser (headless Chromium)
# and does what a customer does: it clicks, types and reads the page.
import pytest
from playwright.sync_api import expect


def search_for(page, text):
    """Opens the shop and searches like a customer: search icon, text, Enter."""
    page.goto("/")
    page.get_by_role("button", name="Open search").click()
    page.get_by_role("textbox").fill(text)
    page.keyboard.press("Enter")


# ---------------- Step B1: run this test and look at what it saved ----------------

def test_customer_can_log_in(page, new_customer):
    page.goto("/#/login")
    page.get_by_label("Text field for the login email").fill(new_customer["email"])
    page.get_by_label("Text field for the login password").fill(new_customer["password"])
    page.get_by_role("button", name="Login", exact=True).click()

    expect(page.get_by_text("All Products")).to_be_visible()
    expect(page.get_by_text("Apple Pomace")).to_be_visible()
    page.get_by_role("button", name="Show/hide account menu").click()
    expect(page.get_by_role("menuitem", name="Logout")).to_be_visible()
    expect(page.get_by_role("menuitem", name="Go to user profile")).to_contain_text(new_customer["email"])
    page.screenshot(path="screenshots/b1-logged-in.png", animations="disabled")


# ---------------- Step B2: this test passes. What does it check? ----------------

def test_search_for_lemon(page):
    search_for(page, "lemon")
    # Rule S: title, matching product visible, non-matching product not visible
    expect(page.get_by_text("Search Results - lemon")).to_be_visible()
    expect(page.get_by_text("Lemon Juice (500ml)", exact=True)).to_be_visible()
    expect(page.get_by_text("Apple Pomace", exact=True)).to_have_count(0)


# Step B2: write test_search_without_results here.

def test_search_without_results(page):
    search_for(page, "seng403")
    # Rule S: no product matches -> the page shows "No results found"
    expect(page.get_by_text("No results found")).to_be_visible()


# ---------------- Step B3: two customers look at the same product ----------------

def check_banana_juice_details(page):
    """Clicks the product Banana Juice and checks the name and the price in the dialog (rule D)."""
    page.get_by_text("Banana Juice (1000ml)", exact=True).click()
    dialog = page.get_by_role("dialog")
    expect(dialog.get_by_role("heading", name="Banana Juice (1000ml)")).to_be_visible()
    expect(dialog.get_by_text("1.99¤", exact=True)).to_be_visible()


def test_first_customer_sees_banana_juice_details(page):
    page.goto("/")
    check_banana_juice_details(page)


def test_second_customer_sees_banana_juice_details(page):
    search_for(page, "juice")
    # This customer looks at Apple Juice first and closes it again.
    page.get_by_text("Apple Juice (1000ml)", exact=True).click()
    page.get_by_role("button", name="Close Dialog").click()
    expect(page.get_by_role("dialog")).to_be_hidden()            # wait until the dialog is closed
    check_banana_juice_details(page)
