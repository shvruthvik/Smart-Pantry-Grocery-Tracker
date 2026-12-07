import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USER_ID = 1

ITEMS_SQL = (
    'SELECT "t1"."ItemID", "t1"."UserID", "t1"."CategoryID", "t1"."ItemName", "t1"."Quantity", '
    '"t1"."PurchaseDate", "t1"."ExpirationDate", "t1"."Status" FROM "GroceryItem" AS "t1" '
    'WHERE ("t1"."UserID" = ?) ORDER BY "t1"."ExpirationDate"'
)
CATEGORY_SQL = (
    'SELECT "t1"."CategoryID", "t1"."CategoryName" FROM "Categories" AS "t1" '
    'WHERE ("t1"."CategoryID" = ?) LIMIT ? OFFSET ?'
)
JOIN_SQL = (
    'SELECT "t1"."ItemID", "t1"."UserID", "t1"."CategoryID", "t1"."ItemName", "t1"."Quantity", '
    '"t1"."PurchaseDate", "t1"."ExpirationDate", "t1"."Status", "t2"."CategoryID", "t2"."CategoryName" '
    'FROM "GroceryItem" AS "t1" INNER JOIN "Categories" AS "t2" ON ("t1"."CategoryID" = "t2"."CategoryID") '
    'WHERE ("t1"."UserID" = ?) ORDER BY "t1"."ExpirationDate"'
)

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript((ROOT / "Checkin_2" / "schema_3nf.sql").read_text(encoding="utf-8"))
conn.executescript((ROOT / "Checkin_2" / "sample_data.sql").read_text(encoding="utf-8"))

executed = []
conn.set_trace_callback(executed.append)

print("=== 1. What the ORM did before the fix (N+1) ===")
executed.clear()
items = conn.execute(ITEMS_SQL, (USER_ID,)).fetchall()
before = []
for item in items:
    category = conn.execute(CATEGORY_SQL, (item[2], 1, 0)).fetchone()
    before.append((item[3], category[1], item[6]))
print(f"Statements sent to SQLite: {len(executed)}")
for row in before:
    print("  ", row)

print("\n=== 2. What the ORM does after the fix (JOIN) ===")
executed.clear()
after = [(r[3], r[9], r[6]) for r in conn.execute(JOIN_SQL, (USER_ID,)).fetchall()]
print(f"Statements sent to SQLite: {len(executed)}")
for row in after:
    print("  ", row)

print("\nSame results:", before == after)

conn.set_trace_callback(None)

print("\n=== 3. Query plan for the JOIN (Check-in 2 schema, no extra indexes) ===")
for row in conn.execute("EXPLAIN QUERY PLAN " + JOIN_SQL, (USER_ID,)):
    print("  ", row[3])

conn.execute('CREATE INDEX "groceryitem_UserID" ON "GroceryItem" ("UserID")')
print("\n=== 4. Query plan after adding the index Peewee creates on UserID ===")
for row in conn.execute("EXPLAIN QUERY PLAN " + JOIN_SQL, (USER_ID,)):
    print("  ", row[3])
