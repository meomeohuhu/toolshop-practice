"""Flaky clinic (buoi 4, exercise B4.1). Five sick tests diagnosed and cured without sleep."""
import pytest
from playwright.sync_api import expect

from conftest import new_email, register_user, strong_password
from pages.home_page import HomePage, PRODUCT_LIST


@pytest.fixture
def cart_id(api):
    """Create a fresh cart per test so cart tests stay independent and parallel-safe."""
    response = api.post("/carts")
    assert response.status == 201, response.text()
    return response.json()["id"]


# Patient 1 - wait for search_completed before reading product names
def test_patient1_search_hammer(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.search("hammer")
    expect(home.search_completed).to_be_visible()
    names = home.product_names.all_inner_texts()
    assert names and all("hammer" in n.lower() for n in names), names


# Patient 2 - wait for the sorted /products response and sorting_completed marker
def test_patient2_sort_price_desc(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    with page.expect_response(lambda r: PRODUCT_LIST.search(r.url) is not None):
        home.sort_by("price,desc")
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert prices == sorted(prices, reverse=True), prices


# Patient 3 - eliminate shared global CART_ID using an isolated cart_id fixture
def test_patient3_a_create_cart(cart_id):
    assert cart_id


def test_patient3_b_add_product_to_the_same_cart(api, cart_id):
    product = api.get("/products", params={"page": 1}).json()["data"][0]
    response = api.post(f"/carts/{cart_id}", data={"product_id": product["id"], "quantity": 1})
    assert response.ok, response.text()


# Patient 4 - generate a unique email per run instead of reusing a fixed email
def test_patient4_register_clinic_user(api):
    response = register_user(api, new_email(), strong_password())
    assert response.status == 201, response.text()


# Patient 5 - move slider with 4 PageDown steps, synchronize each /products response, verify max <= 20
def test_patient5_price_slider_max_20(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.price_slider_max.focus()
    last_response = None
    for _ in range(4):
        with page.expect_response(lambda r: PRODUCT_LIST.search(r.url) is not None) as response_info:
            page.keyboard.press("PageDown")
        last_response = response_info.value
    expect(home.price_slider_max).to_have_attribute("aria-valuenow", "20")
    expected_names = [product["name"] for product in last_response.json()["data"]]
    expect(home.product_names).to_have_text(expected_names)
    prices = home.prices()
    assert prices and all(p <= 20 for p in prices), prices
