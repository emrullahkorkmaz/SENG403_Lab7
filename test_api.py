# Part A. API tests: our tests talk to the real Juice Shop over HTTP. No browser.
import pytest
import requests


def test_search_answers(juice_url):
    r = requests.get(juice_url + "/rest/products/search", params={"q": "apple"}, timeout=10)
    assert r.status_code == 200


# Step A1: write test_search_finds_only_matching_products here.

def test_search_finds_only_matching_products(juice_url):
    r = requests.get(juice_url + "/rest/products/search", params={"q": "apple"}, timeout=10)

    # (1) status code (rule P: 200)
    assert r.status_code == 200
    # (2) the answer is JSON (rule P)
    assert r.headers["Content-Type"].startswith("application/json")
    products = r.json()["data"]
    # (3) the list is not empty: otherwise check (4) passes for an empty list and checks nothing
    assert len(products) > 0
    # (4) every product contains "apple" in its name or description; case does not matter (rule P)
    for p in products:
        text = (p["name"] + " " + p["description"]).lower()
        assert "apple" in text, f"{p['name']} does not contain 'apple'"


# Step A2: write the login tests here.

def test_login_with_wrong_password_is_refused(juice_url, new_customer):
    r = requests.post(juice_url + "/rest/user/login",
                      json={"email": new_customer["email"], "password": "wrong-password"}, timeout=10)
    assert r.status_code == 401   # rule L: wrong password -> 401


def test_login_gives_a_token(juice_url, new_customer):
    r = requests.post(juice_url + "/rest/user/login",
                      json={"email": new_customer["email"], "password": new_customer["password"]}, timeout=10)
    assert r.status_code == 200   # rule L: correct password -> 200
    token = r.json()["authentication"]["token"]
    assert isinstance(token, str)
    assert len(token) > 20        # rule L: the token is a long text


# Step A3: write the quantity tests here.
#
# Rule Q, partitions of the quantity:
#   invalid  (quantity <= 0)  -> 400
#   valid    (1 .. 5)         -> 200
#   invalid  (quantity >= 6)  -> 400
# Two-value boundary values: 0 | 1 , 5 | 6

@pytest.mark.parametrize("quantity, expected_status", [
    pytest.param(0, 400, marks=pytest.mark.xfail(  # just below the lower boundary
        reason="bug: Juice Shop accepts quantity 0 with 200 (rule Q says 400)", strict=True)),
    (1, 200),   # lower boundary
    (5, 200),   # upper boundary
    (6, 400),   # just above the upper boundary
])
def test_basket_quantity_boundaries(juice_url, new_customer, quantity, expected_status):
    r = requests.post(juice_url + "/api/BasketItems",
                      headers={"Authorization": "Bearer " + new_customer["token"]},
                      json={"ProductId": 1, "BasketId": str(new_customer["basket_id"]), "quantity": quantity},
                      timeout=10)
    assert r.status_code == expected_status, r.text
