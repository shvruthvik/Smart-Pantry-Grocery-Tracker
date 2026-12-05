from datetime import date

from smartpantry.validation import validate_item

TODAY = date(2026, 12, 5)


def check(name="Milk", category="Dairy", qty="1",
          bought="2026-12-01", expires="2026-12-10"):
    errors, _ = validate_item(name, category, qty, bought, expires, today=TODAY)
    return errors


def test_valid_item():
    assert check() == []


def test_empty_name():
    assert "Item name is required." in check(name="   ")


def test_name_too_long():
    assert any("100 characters" in e for e in check(name="x" * 101))


def test_no_category():
    assert "Please choose a category." in check(category=None)


def test_quantity_not_number():
    assert "Quantity must be a whole number." in check(qty="abc")


def test_quantity_zero():
    assert any("between 1 and" in e for e in check(qty="0"))


def test_quantity_negative():
    assert "Quantity must be a whole number." in check(qty="-2")


def test_bad_date_format():
    assert "Purchase date must be in YYYY-MM-DD format." in check(bought="12/01/2026")


def test_purchase_in_future():
    assert "Purchase date cannot be in the future." in check(bought="2026-12-20", expires="2026-12-25")


def test_expiration_before_purchase():
    assert "Expiration date cannot be before the purchase date." in check(bought="2026-12-01", expires="2026-11-30")
