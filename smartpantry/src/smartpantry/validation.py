from datetime import date

MAX_NAME_LENGTH = 100
MAX_QUANTITY = 999


def parse_date(text):
    try:
        return date.fromisoformat(text.strip())
    except ValueError:
        return None


def validate_item(name, category, quantity_text, purchase_text, expiration_text, today=None):
    today = today or date.today()
    errors = []
    cleaned = {}

    name = (name or "").strip()
    if not name:
        errors.append("Item name is required.")
    elif len(name) > MAX_NAME_LENGTH:
        errors.append(f"Item name must be {MAX_NAME_LENGTH} characters or fewer.")
    cleaned["item_name"] = name

    if not category:
        errors.append("Please choose a category.")
    cleaned["category"] = category

    quantity_text = (quantity_text or "").strip()
    if not quantity_text.isdigit():
        errors.append("Quantity must be a whole number.")
    else:
        quantity = int(quantity_text)
        if quantity < 1 or quantity > MAX_QUANTITY:
            errors.append(f"Quantity must be between 1 and {MAX_QUANTITY}.")
        cleaned["quantity"] = quantity

    purchase = parse_date(purchase_text or "")
    if purchase is None:
        errors.append("Purchase date must be in YYYY-MM-DD format.")
    elif purchase > today:
        errors.append("Purchase date cannot be in the future.")
    cleaned["purchase_date"] = purchase

    expiration = parse_date(expiration_text or "")
    if expiration is None:
        errors.append("Expiration date must be in YYYY-MM-DD format.")
    elif purchase is not None and expiration < purchase:
        errors.append("Expiration date cannot be before the purchase date.")
    cleaned["expiration_date"] = expiration

    return errors, cleaned
