import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript((ROOT / "Checkin_2" / "schema_3nf.sql").read_text(encoding="utf-8"))
conn.executescript((ROOT / "Checkin_2" / "sample_data.sql").read_text(encoding="utf-8"))

print("Inserting invalid data directly with SQL (no app, no validation):")
print("  ItemName = 150 characters, Quantity = 'abc', ExpirationDate = 'not-a-date'")
try:
    conn.execute(
        "INSERT INTO GroceryItem VALUES (200, 1, 1, ?, 'abc', '2026-12-01', 'not-a-date', 'Active')",
        ("x" * 150,),
    )
    row = conn.execute(
        "SELECT length(ItemName), Quantity, typeof(Quantity), ExpirationDate FROM GroceryItem WHERE ItemID = 200"
    ).fetchone()
    print("Accepted by SQLite. Stored values:")
    print(f"  name length = {row[0]}, Quantity = {row[1]!r} (type {row[2]}), ExpirationDate = {row[3]!r}")
except sqlite3.Error as e:
    print("Rejected by SQLite:", e)

print("\nInserting Quantity = 0 directly with SQL:")
try:
    conn.execute("INSERT INTO GroceryItem VALUES (201, 1, 1, 'Test', 0, '2026-12-01', '2026-12-05', 'Active')")
    print("Accepted by SQLite.")
except sqlite3.Error as e:
    print("Rejected by SQLite:", e)
