"""Buoi 4 - Tightened assertions (B4.4).

Every test here uses the same business expectation on PROD and BUGGY:
  - PROD:  7 passed
  - BUGGY: 6 failed (real defects in a, b, c, d, e, g), 1 passed (f - pagination works on BUGGY)
"""
import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.regression
@pytest.mark.ui
def test_b4_a_add_to_cart_shows_a_toast(page):
    """Goal: user gets accurate feedback after add-to-cart.
    Precondition: Combination Pliers exists in the catalog.
    Expected: toast says 'Product added to shopping cart.'."""
    product = HomePage(page).open().open_product("Combination Pliers").add_to_cart()
    expect(product.toast.first).to_have_text("Product added to shopping cart.")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_b_cart_has_a_total(page):
    """Goal: cart computes line price and grand total accurately.
    Precondition: fresh cart with Combination Pliers added at quantity 2.
    Expected: line total equals unit_price * 2 and cart total equals sum of line totals."""
    product = HomePage(page).open().open_product("Combination Pliers")
    expect(product.unit_price).to_be_visible()
    unit_price = product.price()
    cart = product.add_to_cart(quantity=2).go_to_cart()
    expect(cart.product_titles.first).to_have_text("Combination Pliers")
    assert cart.line_totals() == [pytest.approx(unit_price * 2)]
    assert cart.total_value() == pytest.approx(sum(cart.line_totals()))


@pytest.mark.regression
@pytest.mark.ui
def test_b4_c_search_without_results_counts_zero(page):
    """Goal: empty search state informs the user why no products appear.
    Precondition: 'zzz-no-such-tool' matches no catalog items.
    Expected: 'There are no products found.' is displayed and 0 product cards render."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


@pytest.mark.regression
@pytest.mark.ui
def test_b4_d_login_empty_form_stays_on_login(page):
    """Goal: empty login submission shows field-level required validation messages.
    Precondition: login form is open with empty inputs.
    Expected: 'Email is required' and 'Password is required' appear and URL stays on /auth/login."""
    login = LoginPage(page).open()
    login.submit_button.click()
    expect(page).to_have_url(re.compile(r"/auth/login$"))
    expect(login.email_error).to_contain_text("Email is required")
    expect(login.password_error).to_contain_text("Password is required")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_e_header_has_contact_and_search(page):
    """Goal: header navigation and search controls display correct labels.
    Precondition: home page is open.
    Expected: nav contact link says 'Contact' and search button says 'Search'."""
    home = HomePage(page).open()
    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_f_home_lists_products(page, api):
    """Goal: catalog pagination lets the user browse beyond the first page.
    Precondition: catalog has more products than a single page.
    Expected: first page shows per_page items and clicking next loads a different product list."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    first_page_names = home.product_names.all_inner_texts()
    meta = api.get("/products", params={"page": 1}).json()
    assert len(first_page_names) == min(meta["per_page"], meta["total"])
    if meta["total"] > meta["per_page"]:
        home.go_to_next_page()
        expect(home.product_names.first).to_be_visible()
        expect(home.product_names).not_to_have_text(first_page_names)


@pytest.mark.regression
@pytest.mark.api
def test_b4_g_search_api_finds_wrench(api):
    """Goal: GET /products/search?q=wrench returns only matching wrench products.
    Precondition: catalog contains wrench products.
    Expected: non-empty list and every returned product name contains 'wrench'."""
    names = [p["name"] for p in api.get("/products/search", params={"q": "wrench"}).json()["data"]]
    assert names, "search returned no results for 'wrench'"
    assert all("wrench" in name.lower() for name in names), names
