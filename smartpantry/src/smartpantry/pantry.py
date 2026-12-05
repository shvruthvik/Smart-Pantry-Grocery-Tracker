from datetime import timedelta

from .models import Category, GroceryItem

VIEW_ACTIVE = "Active items"
VIEW_EXPIRED = "Expired"
VIEW_SOON = "Expiring in 7 days"
VIEW_ALL = "All items"
VIEWS = [VIEW_ACTIVE, VIEW_EXPIRED, VIEW_SOON, VIEW_ALL]

SOON_DAYS = 7


def category_names():
    return [c.category_name for c in Category.select().order_by(Category.category_name)]


def list_items(user_id, view, category_name, today):
    query = (
        GroceryItem.select(GroceryItem, Category)
        .join(Category)
        .where(GroceryItem.user == user_id)
    )
    if view in (VIEW_ACTIVE, VIEW_EXPIRED, VIEW_SOON):
        query = query.where(GroceryItem.status == "Active")
    if view == VIEW_EXPIRED:
        query = query.where(GroceryItem.expiration_date < today)
    elif view == VIEW_SOON:
        query = query.where(
            (GroceryItem.expiration_date >= today)
            & (GroceryItem.expiration_date <= today + timedelta(days=SOON_DAYS))
        )
    if category_name:
        query = query.where(Category.category_name == category_name)
    return query.order_by(GroceryItem.expiration_date)


def display_status(item, today):
    if item.status != "Active":
        return item.status
    if item.expiration_date < today:
        return "Expired"
    if item.expiration_date <= today + timedelta(days=SOON_DAYS):
        return "Expires soon"
    return "Active"


def add_item(user_id, cleaned):
    category = Category.get(Category.category_name == cleaned["category"])
    return GroceryItem.create(
        user=user_id,
        category=category,
        item_name=cleaned["item_name"],
        quantity=cleaned["quantity"],
        purchase_date=cleaned["purchase_date"],
        expiration_date=cleaned["expiration_date"],
        status="Active",
    )


def set_status(user_id, item_id, status):
    return (
        GroceryItem.update(status=status)
        .where((GroceryItem.item_id == item_id) & (GroceryItem.user == user_id))
        .execute()
    )
