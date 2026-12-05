import logging
import sys
from datetime import date

from .models import Category, GroceryItem, User, db


def enable_sql_logging():
    logger = logging.getLogger("peewee")
    if not any(getattr(h, "sql_echo", False) for h in logger.handlers):
        handler = logging.StreamHandler(sys.stdout)
        handler.sql_echo = True
        handler.setFormatter(logging.Formatter("SQL: %(message)s"))
        logger.addHandler(handler)
    logger.setLevel(logging.DEBUG)


def init_db(path):
    enable_sql_logging()
    db.init(str(path))
    db.connect(reuse_if_open=True)
    db.create_tables([User, Category, GroceryItem])
    if User.select().count() == 0:
        seed_sample_data()


def seed_sample_data():
    with db.atomic():
        User.create(user_id=1, name="Ruthvik", email="ruthvik@mail.com")
        User.create(user_id=2, name="John", email="john@mail.com")

        for cid, cname in [(1, "Vegetables"), (2, "Dairy"), (3, "Fruits"), (4, "Bakery")]:
            Category.create(category_id=cid, category_name=cname)

        items = [
            (101, 1, 1, "Spinach", 1, date(2026, 10, 1), date(2026, 10, 6)),
            (102, 1, 2, "Milk", 1, date(2026, 10, 2), date(2026, 10, 5)),
            (103, 1, 3, "Apples", 5, date(2026, 10, 1), date(2026, 10, 15)),
            (104, 2, 2, "Yogurt", 2, date(2026, 10, 1), date(2026, 10, 3)),
            (105, 2, 4, "Bread", 1, date(2026, 10, 3), date(2026, 10, 8)),
            (106, 1, 3, "Bananas", 3, date(2026, 9, 28), date(2026, 10, 2)),
        ]
        for item_id, user_id, cat_id, name, qty, bought, expires in items:
            GroceryItem.create(
                item_id=item_id,
                user=user_id,
                category=cat_id,
                item_name=name,
                quantity=qty,
                purchase_date=bought,
                expiration_date=expires,
                status="Active",
            )
