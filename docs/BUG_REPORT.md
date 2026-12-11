# BUG_REPORT - Toolshop BUGGY (Buổi 4 — B4.5)

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest tests/buoi4/test_b4_loose.py -v --screenshot only-on-failure --tracing retain-on-failure`, 2026-12-11, branch `buoi-4/flaky-bug-ai`.

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Product detail / Add to cart | Add-to-cart displays error toast `"Oeps, something went wrong."` instead of confirmation | High | `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast` |
| BUG-002 | Shopping cart | Cart line price displays `$0.00` instead of `unit_price * quantity` | Critical | `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total` |

## BUG-001 - Add-to-cart displays error toast "Oeps, something went wrong." instead of confirmation

- **Feature:** Product detail — Add to cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD: `https://practicesoftwaretesting.com`)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/.
  2. Click the product **Combination Pliers** to open its product detail page.
  3. Click **Add to cart** and observe the toast notification at the top right.
- **Expected:** A confirmation toast displays `Product added to shopping cart.` (as observed on PROD).
- **Actual:** A red error toast (`bg-danger`) displays `Oeps, something went wrong.` even though the cart badge increments to `1`.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast`
- **Evidence:** [docs/screenshots/BUG-001.png](screenshots/BUG-001.png)
- **Notes:** PROD result: PASSED; BUGGY result: FAILED (`Actual value: " Oeps, something went wrong. "`).

## BUG-002 - Cart line price displays $0.00 instead of unit_price * quantity

- **Feature:** Shopping cart — Line item calculation
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD: `https://practicesoftwaretesting.com`)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/.
  2. Open **Combination Pliers** (unit price `$14.15`).
  3. Set quantity to `2` and click **Add to cart**.
  4. Click the cart icon in the navigation bar to open `/#/checkout`.
- **Expected:** The line price column for **Combination Pliers** displays `$28.30` (`$14.15 x 2`) and the cart total equals the sum of line prices.
- **Actual:** The line price column displays `$0.00` (`cart.line_totals() == [0.0]` instead of `[28.3]`).
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total`
- **Evidence:** [docs/screenshots/BUG-002.png](screenshots/BUG-002.png)
- **Notes:** PROD result: PASSED (`[28.3]`); BUGGY result: FAILED (`assert [0.0] == [28.3 ± 2.8e-05]`).
