from peewee import (
    AutoField,
    CharField,
    Check,
    DateField,
    ForeignKeyField,
    IntegerField,
    Model,
    SqliteDatabase,
)

db = SqliteDatabase(None, pragmas={"foreign_keys": 1})

STATUSES = ("Active", "Consumed", "Discarded")


class BaseModel(Model):
    class Meta:
        database = db


class User(BaseModel):
    user_id = AutoField(column_name="UserID")
    name = CharField(column_name="Name", max_length=100)
    email = CharField(column_name="Email", max_length=150, unique=True)

    class Meta:
        table_name = "Users"


class Category(BaseModel):
    category_id = AutoField(column_name="CategoryID")
    category_name = CharField(column_name="CategoryName", max_length=50, unique=True)

    class Meta:
        table_name = "Categories"


class GroceryItem(BaseModel):
    item_id = AutoField(column_name="ItemID")
    user = ForeignKeyField(User, column_name="UserID", backref="items")
    category = ForeignKeyField(Category, column_name="CategoryID", backref="items")
    item_name = CharField(column_name="ItemName", max_length=100)
    quantity = IntegerField(column_name="Quantity", constraints=[Check("Quantity > 0")])
    purchase_date = DateField(column_name="PurchaseDate")
    expiration_date = DateField(column_name="ExpirationDate")
    status = CharField(
        column_name="Status",
        max_length=20,
        default="Active",
        constraints=[Check("Status IN ('Active', 'Consumed', 'Discarded')")],
    )

    class Meta:
        table_name = "GroceryItem"
        constraints = [Check("ExpirationDate >= PurchaseDate")]
