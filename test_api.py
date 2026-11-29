# Part A. API tests: our tests talk to the real Juice Shop over HTTP. No browser.
import requests


def test_search_answers(juice_url):
    r = requests.get(juice_url + "/rest/products/search", params={"q": "apple"}, timeout=10)
    assert r.status_code == 200


# Step A1: write test_search_finds_only_matching_products here.

# Step A2: write the login tests here.

# Step A3: write the quantity tests here.
