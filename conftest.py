"""Shared helpers (fixtures) for the tests. You do not need to change this file.

JUICE_URL is the address of Juice Shop. In the codespace it is
http://localhost:3000. You can change it with the environment variable
JUICE_URL, for example: JUICE_URL=https://juice.armikom.com pytest -v
"""
import os
import uuid

import pytest
import requests

JUICE_URL = os.environ.get("JUICE_URL", "http://localhost:3000").rstrip("/")


@pytest.fixture(scope="session")
def juice_url():
    """The address of Juice Shop. Stops with a clear message if it does not answer."""
    try:
        requests.get(JUICE_URL + "/rest/admin/application-version", timeout=5)
    except requests.RequestException:
        pytest.fail(f"Juice Shop does not answer at {JUICE_URL}. Is it running? See README, 'Juice Shop'.")
    return JUICE_URL


@pytest.fixture
def new_customer(juice_url):
    """Registers a new customer through the API, logs in, and returns
    {"email", "password", "token", "basket_id"}. Every test gets its own customer and basket."""
    email = f"lab7-{uuid.uuid4().hex[:10]}@test.local"
    password = "Lab7-secret!"
    r = requests.post(juice_url + "/api/Users",
                      json={"email": email, "password": password, "passwordRepeat": password}, timeout=10)
    assert r.status_code == 201, r.text
    r = requests.post(juice_url + "/rest/user/login", json={"email": email, "password": password}, timeout=10)
    assert r.status_code == 200, r.text
    auth = r.json()["authentication"]
    return {"email": email, "password": password, "token": auth["token"], "basket_id": auth["bid"]}


# ---------------- Part B: UI tests with Playwright ----------------
# The plugin pytest-playwright gives every test a fixture "page": a new, empty
# browser tab in a headless Chromium (a browser without a window).


@pytest.fixture(scope="session")
def base_url(juice_url):
    """With this, page.goto("/#/login") opens JUICE_URL + "/#/login"."""
    return juice_url


@pytest.fixture
def context(context, juice_url):
    """Every test is a visitor who has already closed the welcome dialog and the
    cookie message of Juice Shop (the shop remembers this in two cookies)."""
    context.add_cookies([{"name": name, "value": value, "url": juice_url} for name, value in
                         [("welcomebanner_status", "dismiss"), ("cookieconsent_status", "dismiss"), ("language", "en")]])
    context.set_default_timeout(10_000)   # a missing element fails the test after 10 seconds
    return context
