"""
Grocery expiration and waste tracker
"""

from datetime import date

import toga
from peewee import IntegrityError
from toga.style import Pack
from toga.style.pack import COLUMN, ROW

from . import pantry
from .database import init_db
from .models import db
from .validation import validate_item

CURRENT_USER_ID = 1
ALL_CATEGORIES = "All categories"
CHOOSE_CATEGORY = "Choose a category"


class SmartPantry(toga.App):
    def startup(self):
        self.paths.data.mkdir(parents=True, exist_ok=True)
        init_db(self.paths.data / "smart_pantry.db")
        self.categories = pantry.category_names()

        self.main_box = self.build_main_screen()
        self.add_box = self.build_add_screen()

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = self.main_box
        self.refresh()
        self.view_select.on_change = self.refresh
        self.category_filter.on_change = self.refresh
        self.main_window.show()

    def build_main_screen(self):
        self.view_select = toga.Selection(
            items=pantry.VIEWS, style=Pack(flex=1, margin=5)
        )
        self.category_filter = toga.Selection(
            items=[ALL_CATEGORIES] + self.categories,
            style=Pack(flex=1, margin=5),
        )
        self.table = toga.Table(
            columns=["Item", "Category", "Qty", "Expires", "Status"],
            style=Pack(flex=1),
        )
        self.message = toga.Label("", style=Pack(margin=5))

        return toga.Box(
            children=[
                toga.Label("My groceries", style=Pack(margin=10, font_weight="bold")),
                toga.Box(children=[self.view_select, self.category_filter], style=Pack(direction=ROW)),
                self.table,
                self.message,
                toga.Box(
                    children=[
                        toga.Button("Add item", on_press=self.show_add_screen, style=Pack(flex=1, margin=5)),
                        toga.Button("Consumed", on_press=self.mark_consumed, style=Pack(flex=1, margin=5)),
                        toga.Button("Discarded", on_press=self.mark_discarded, style=Pack(flex=1, margin=5)),
                    ],
                    style=Pack(direction=ROW),
                ),
            ],
            style=Pack(direction=COLUMN),
        )

    def build_add_screen(self):
        self.name_input = toga.TextInput(placeholder="Item name, e.g. Milk", style=Pack(margin=5))
        self.category_input = toga.Selection(
            items=[CHOOSE_CATEGORY] + self.categories, style=Pack(margin=5)
        )
        self.qty_input = toga.TextInput(placeholder="Quantity, e.g. 2", style=Pack(margin=5))
        self.purchase_input = toga.TextInput(placeholder="Purchase date YYYY-MM-DD", style=Pack(margin=5))
        self.expiration_input = toga.TextInput(placeholder="Expiration date YYYY-MM-DD", style=Pack(margin=5))
        self.error_label = toga.Label("", style=Pack(margin=5, color="red"))

        return toga.Box(
            children=[
                toga.Label("Add grocery item", style=Pack(margin=10, font_weight="bold")),
                toga.Label("Name", style=Pack(margin_left=5)),
                self.name_input,
                toga.Label("Category", style=Pack(margin_left=5)),
                self.category_input,
                toga.Label("Quantity", style=Pack(margin_left=5)),
                self.qty_input,
                toga.Label("Purchase date", style=Pack(margin_left=5)),
                self.purchase_input,
                toga.Label("Expiration date", style=Pack(margin_left=5)),
                self.expiration_input,
                self.error_label,
                toga.Box(
                    children=[
                        toga.Button("Save", on_press=self.save_item, style=Pack(flex=1, margin=5)),
                        toga.Button("Cancel", on_press=self.show_main_screen, style=Pack(flex=1, margin=5)),
                    ],
                    style=Pack(direction=ROW),
                ),
            ],
            style=Pack(direction=COLUMN),
        )

    def refresh(self, widget=None, **kwargs):
        today = date.today()
        category = self.category_filter.value
        if category == ALL_CATEGORIES:
            category = None
        items = pantry.list_items(CURRENT_USER_ID, self.view_select.value, category, today)
        self.table.data = [
            {
                "item_id": item.item_id,
                "item": item.item_name,
                "category": item.category.category_name,
                "qty": item.quantity,
                "expires": str(item.expiration_date),
                "status": pantry.display_status(item, today),
            }
            for item in items
        ]

    def show_add_screen(self, widget):
        self.name_input.value = ""
        self.category_input.value = CHOOSE_CATEGORY
        self.qty_input.value = ""
        self.purchase_input.value = date.today().isoformat()
        self.expiration_input.value = ""
        self.error_label.text = ""
        self.main_window.content = self.add_box

    def show_main_screen(self, widget=None):
        self.main_window.content = self.main_box
        self.refresh()

    def save_item(self, widget):
        category = self.category_input.value
        if category == CHOOSE_CATEGORY:
            category = None
        errors, cleaned = validate_item(
            self.name_input.value,
            category,
            self.qty_input.value,
            self.purchase_input.value,
            self.expiration_input.value,
        )
        if errors:
            self.error_label.text = "\n".join(errors)
            return
        try:
            pantry.add_item(CURRENT_USER_ID, cleaned)
        except IntegrityError as e:
            self.error_label.text = f"The database rejected this item: {e}"
            return
        self.message.text = f"Added {cleaned['item_name']}."
        self.show_main_screen()

    def change_status(self, status):
        row = self.table.selection
        if row is None:
            self.message.text = "Select an item in the list first."
            return
        pantry.set_status(CURRENT_USER_ID, row.item_id, status)
        self.message.text = f"{row.item} marked as {status}."
        self.refresh()

    def mark_consumed(self, widget):
        self.change_status("Consumed")

    def mark_discarded(self, widget):
        self.change_status("Discarded")

    def on_exit(self):
        if not db.is_closed():
            db.close()
        return True


def main():
    return SmartPantry()
