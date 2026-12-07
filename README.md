

# Project Check-in 1

# SMART PANTRY: GROCERY EXPIRATION & WASTE TRACKER

**Student:** Chiranjeevi Venkata Shiva Ruthvik Savaram  
**Student ID:** Y247K345

---

## 1. Problem Definition and Mobile Scope

### 1.1 Problem Definition

People often buy groceries and forget what they already have at home or when those items will expire. This can result in food being wasted because items are forgotten until they expire. It can also cause people to buy groceries that they already have.

For this project, I plan to develop a mobile application called **Smart Pantry: Grocery Expiration & Waste Tracker**. The application will allow users to record groceries they have at home and keep track of their quantity, purchase date, and expiration date.

The main purpose of the application is to help users see what groceries they have, identify items that have expired, and identify items that will expire soon. This can help users decide which groceries they should use first and reduce unnecessary food waste.

### 1.2 Target Users and Platform

The application will be designed for individual users and small households.

The target platform is **Android**. I will focus on Android instead of trying to support both Android and iOS so that I can keep the project manageable during the semester.

### 1.3 Application Scope

The main features I plan to include are:

- Add a grocery item
- View grocery items
- Edit grocery information
- Delete a grocery item
- Store quantity, purchase date, and expiration date
- Assign a category to each grocery
- Mark an item as consumed or discarded
- View expired groceries
- View groceries expiring within the next seven days
- Filter groceries by category or status

An item is considered expired when its expiration date is before the current date. Items with an expiration date within the next seven days are shown as expiring soon. Expired and expiring soon are calculated from the expiration date instead of being stored in the database, so they always stay accurate as time passes.

---

## 2. Initial Database Design

For Check-in 1, I started with two tables: **Users** and **GroceryItem**. I planned to expand and normalize the database during Check-in 2 after identifying possible dependencies and problems in the initial design.

### Users

| Column | Key | Description |
|---|---|---|
| UserID | Primary Key | Unique ID for a user |
| Name | | User's name |
| Email | UNIQUE | User's email address; all emails must be unique |

### GroceryItem

| Column | Key | Description |
|---|---|---|
| ItemID | Primary Key | Unique ID for a grocery item |
| UserID | Foreign Key | User who owns the item |
| ItemName | | Name of grocery |
| Category | | Grocery category |
| Quantity | | Number of items |
| PurchaseDate | | Date purchased |
| ExpirationDate | | Expiration date |
| Status | | Active, Consumed, or Discarded |

The relationship is **one-to-many**. One user can have multiple grocery items, while each grocery item belongs to one user. The `UserID` in the `GroceryItem` table is a foreign key that references `UserID` in the `Users` table.

Status only records what the user did with the item (still has it, used it, or threw it away). It does not store `"Expired"`, because that is calculated from `ExpirationDate`.

---

## 3. SQL and Relational Algebra

The following SQL and relational algebra examples show how the database will support some of the main features of the application.

For the example SQL queries below, I use **October 4, 2026, as a fixed reference date** to demonstrate the expired and expiring-soon calculations. This date is used for the examples and does not represent the actual current date whenever the application is used.

### 3.1 Database Creation

#### SQL Code

```sql
CREATE TABLE Users (
    UserID INTEGER PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(150) NOT NULL UNIQUE
);

CREATE TABLE GroceryItem (
    ItemID INTEGER PRIMARY KEY,
    UserID INTEGER NOT NULL,
    ItemName VARCHAR(100) NOT NULL,
    Category VARCHAR(50) NOT NULL,
    Quantity INTEGER NOT NULL CHECK (Quantity > 0),
    PurchaseDate DATE NOT NULL,
    ExpirationDate DATE NOT NULL,
    Status VARCHAR(20) NOT NULL
        CHECK (Status IN ('Active', 'Consumed', 'Discarded')),
    FOREIGN KEY (UserID) REFERENCES Users(UserID),
    CHECK (ExpirationDate >= PurchaseDate)
);
```

The primary keys uniquely identify records in each table. The foreign key creates the relationship between the user and the grocery items.

I also added a few simple constraints: emails must be unique, quantity must be more than zero, status can only be one of three values, and the expiration date cannot be before the purchase date.

### Sample Data

```sql
INSERT INTO Users (UserID, Name, Email)
VALUES
    (1, 'Ruthvik', 'ruthvik@mail.com'),
    (2, 'John', 'john@mail.com');

INSERT INTO GroceryItem
    (ItemID, UserID, ItemName, Category, Quantity,
     PurchaseDate, ExpirationDate, Status)
VALUES
    (101, 1, 'Spinach', 'Vegetables', 1, '2026-10-01', '2026-10-06', 'Active'),
    (102, 1, 'Milk', 'Dairy', 1, '2026-10-02', '2026-10-05', 'Active'),
    (103, 1, 'Apples', 'Fruits', 5, '2026-10-01', '2026-10-15', 'Active'),
    (104, 2, 'Yogurt', 'Dairy', 2, '2026-10-01', '2026-10-03', 'Active'),
    (105, 2, 'Bread', 'Bakery', 1, '2026-10-03', '2026-10-08', 'Active'),
    (106, 1, 'Bananas', 'Fruits', 3, '2026-09-28', '2026-10-02', 'Active');
```

---

### 3.2 Query 1 — Display Grocery Information

#### Relational Algebra

$$
\pi_{ItemID,ItemName,Category,Quantity,ExpirationDate}
\left(
\sigma_{UserID=1}(GroceryItem)
\right)
$$

#### SQL

```sql
SELECT ItemID, ItemName, Category, Quantity, ExpirationDate
FROM GroceryItem
WHERE UserID = 1;
```

**Expected result:** Spinach, Milk, Apples, Bananas

Selection keeps only User 1's items, and projection picks the columns needed for the grocery list screen.

---

### 3.3 Query 2 — Find Expired Groceries

#### Relational Algebra

$$
\sigma_{
UserID=1 \land
Status='Active' \land
ExpirationDate<'2026-10-04'
}
(GroceryItem)
$$

#### SQL

```sql
SELECT *
FROM GroceryItem
WHERE UserID = 1
  AND Status = 'Active'
  AND ExpirationDate < '2026-10-04';
```

**Expected result:** Bananas

This finds items the user still has whose expiration date has already passed. Items that were already consumed or discarded are not shown.

---

### 3.4 Query 3 — Find Groceries Expiring Within Seven Days

#### Relational Algebra

$$
\sigma_{
UserID=1 \land
Status='Active' \land
ExpirationDate\geq'2026-10-04' \land
ExpirationDate\leq'2026-10-11'
}
(GroceryItem)
$$

#### SQL

```sql
SELECT *
FROM GroceryItem
WHERE UserID = 1
  AND Status = 'Active'
  AND ExpirationDate >= '2026-10-04'
  AND ExpirationDate <= '2026-10-11';
```

**Expected result:** Spinach, Milk

This query supports the **Expiring Soon** feature of the application.

---

### 3.5 Query 4 — Filter Groceries by Category

#### Relational Algebra

$$
\sigma_{
Category='Vegetables' \land
UserID=1
}
(GroceryItem)
$$

#### SQL

```sql
SELECT *
FROM GroceryItem
WHERE UserID = 1
  AND Category = 'Vegetables';
```

**Expected result:** Spinach

This lets the user view their groceries in one category.

---

### 3.6 Query 5 — Connect Users and Grocery Items

#### Relational Algebra

$$
\pi_{Name,ItemName,Category,ExpirationDate}
\left(
\sigma_{UserID=1}(Users)
\bowtie
GroceryItem
\right)
$$

#### SQL Code

```sql
SELECT Users.Name,
       GroceryItem.ItemName,
       GroceryItem.Category,
       GroceryItem.ExpirationDate
FROM Users
JOIN GroceryItem
  ON Users.UserID = GroceryItem.UserID
WHERE Users.UserID = 1;
```

**Expected result:** Ruthvik with Spinach, Milk, Apples, and Bananas

This query shows the relationship between the two tables. First, selection keeps only User 1 from the `Users` table. Then the join matches that user to their grocery items using the shared `UserID` column. Finally, projection shows the user's name next to each item.

---

## 4. AI Utilization Plan

I plan to use generative AI mainly as a learning and debugging tool during the project. My main AI tool will be **ChatGPT**. I may also use Claude or Gemini when I want to compare explanations, verify documentation, or get another perspective on a problem.

I do not plan to have AI generate the project for me. I will try each problem myself first and only ask AI after I have found a specific gap in my understanding. I will use it to learn concepts, troubleshoot errors, review my decisions, and understand code that I am working with.

### Example Uses and Prompts

#### Learning Relational Algebra

> Explain the difference between selection and projection in relational algebra using a small grocery database. Explain how I can decide which one to use.

#### SQL Debugging

> I am getting this SQL error. Explain what the error means and help me identify what I should check before giving me the corrected query.

#### Database Design

> Review my initial grocery database design and point out possible duplicates or dependencies that I should investigate. Don't redesign it for me yet.

#### Understanding Android/Database Code

> Explain this Android database code line by line. I want to understand how the application is interacting with the database before I make changes.

I will verify important AI suggestions by testing the SQL/code myself and checking documentation when necessary. I will also keep an AI log throughout the project to record meaningful AI interactions and what I learned from them.

---

# Project Check-in 2 — Database Normalization and Implementation

## 1. Overview

For Check-in 2, I reviewed the initial database design, documented functional dependencies, evaluated normalization, and implemented a revised SQLite schema.

The updated design uses three tables:

- `Users` — stores user information.
- `Categories` — stores standardized grocery category names.
- `GroceryItem` — stores grocery records and references the associated user and category.

The revised design uses primary keys, foreign keys, and constraints to help maintain data consistency.

## 2. Final Database Structure

### Users

| Column | Key / Constraint | Description |
|---|---|---|
| UserID | Primary Key | Unique user identifier |
| Name | NOT NULL | User's name |
| Email | UNIQUE, NOT NULL | User's email address |

### Categories

| Column | Key / Constraint | Description |
|---|---|---|
| CategoryID | Primary Key | Unique category identifier |
| CategoryName | UNIQUE, NOT NULL | Category name |

### GroceryItem

| Column | Key / Constraint | Description |
|---|---|---|
| ItemID | Primary Key | Unique grocery identifier |
| UserID | Foreign Key, NOT NULL | References `Users(UserID)` |
| CategoryID | Foreign Key, NOT NULL | References `Categories(CategoryID)` |
| ItemName | NOT NULL | Grocery name |
| Quantity | NOT NULL, CHECK > 0 | Quantity of the item |
| PurchaseDate | NOT NULL | Date purchased |
| ExpirationDate | NOT NULL | Expiration date |
| Status | NOT NULL, CHECK constraint | Active, Consumed, or Discarded |

The `GroceryItem` table references `Users` and `Categories` through foreign keys. One user can have multiple grocery items, and one category can be associated with multiple grocery items.

Expired and Expiring Soon are calculated from `ExpirationDate` and the current date instead of being stored as permanent status values.

## 3. Normalization Summary

The original `Users` and `GroceryItem` tables were reviewed using 1NF, 2NF, and 3NF.

The identified functional dependencies include:

- `UserID → Name, Email`
- `Email → UserID, Name`, because `Email` is UNIQUE and NOT NULL.
- `ItemID → UserID, ItemName, Category, Quantity, PurchaseDate, ExpirationDate, Status` in the original `GroceryItem` design.

Under these functional dependencies and the stated assumptions, the original tables satisfy 1NF, 2NF, and 3NF.

The revised design introduces a separate `Categories` table to standardize category names and reduce repeated category text. This is a design improvement rather than a correction of a demonstrated 3NF violation.

The normalization analysis and design decisions are documented in `Checkin_2/normalization_notes.md`.

## 4. Check-in 2 Files

The `Checkin_2` directory contains the following deliverables:

| File | Purpose |
|---|---|
| `schema_3nf.sql` | Creates the Users, Categories, and GroceryItem tables |
| `sample_data.sql` | Inserts sample users, categories, and grocery records |
| `normalization_notes.md` | Documents functional dependencies, normalization, and design decisions |
| `AI_Log.md` | Records AI assistance used during the project |
| `Project_Checkin-2_Grocery Tracker` | Summarizes the design, normalization analysis, and implementation |

The SQLite database file is stored separately in the project's `database` directory.

## 5. Running the SQL Files

The database was tested locally using SQLite and Python's built-in `sqlite3` module.

The database file used for testing is:

`database/smart_pantry.db`

The schema script drops and recreates the tables before creating the database structure. Running it against an existing database will delete the existing records, so back up any data you want to keep first. After running the schema, run `sample_data.sql` once to insert the sample records.

Run the schema script first, followed by the sample data script.

From the project directory, the following Python commands can be used in PowerShell.

### Create the Schema

```powershell
@'
import sqlite3

db_path = r"database\smart_pantry.db"
sql_path = r"Checkin_2\schema_3nf.sql"

connection = sqlite3.connect(db_path)
connection.execute("PRAGMA foreign_keys = ON")

with open(sql_path, encoding="utf-8") as file:
    connection.executescript(file.read())

connection.commit()
connection.close()

print("Schema executed successfully")
'@ | py -
```

### Insert the Sample Data

```powershell
@'
import sqlite3

db_path = r"database\smart_pantry.db"
sql_path = r"Checkin_2\sample_data.sql"

connection = sqlite3.connect(db_path)
connection.execute("PRAGMA foreign_keys = ON")

with open(sql_path, encoding="utf-8") as file:
    connection.executescript(file.read())

connection.commit()
connection.close()

print("Sample data inserted successfully")
'@ | py -
```

These commands assume the current working directory is the project root and the relative paths match the folder structure.

**Important:** Running `sample_data.sql` a second time without first running `schema_3nf.sql` fails, because the sample records already exist (`UNIQUE constraint failed: Users.UserID`). To reset the database to the sample data, run `schema_3nf.sql` first, followed by `sample_data.sql`.

## 6. Sample Data and Testing Results

The sample database contains the following records:

| Table | Expected Records |
|---|---:|
| Users | 2 |
| Categories | 4 |
| GroceryItem | 6 |

The following checks were performed:

- Confirmed that all three tables existed in the SQLite database.
- Verified the record counts for Users, Categories, and GroceryItem.
- Executed a JOIN query across all three tables.
- Confirmed that all six grocery records displayed the expected user names and category names.

The JOIN results included Spinach, Milk, Apples, Yogurt, Bread, and Bananas, associated with the expected users and categories.

These tests confirmed that the schema and sample data worked together as expected for the tested records.

## 7. AI Assistance

ChatGPT was used as a supporting tool for understanding normalization concepts, organizing SQL scripts, troubleshooting SQLite execution, and preparing documentation.

The SQL scripts were executed locally, and the resulting table counts and JOIN output were reviewed to verify the database implementation.

The AI interaction record is maintained in `Checkin_2/AI_Log.md`.

---

# Project Check-in 3 — Application Integration, Testing, and Abstraction Roadblocks

## 1. Overview

For Check-in 3, I connected the normalized Check-in 2 database to a working Android application. The app uses an ORM layer to read and write the database, validates user input before it reaches the database, and was tested on the Android emulator using a defined set of test cases.

The app uses the same three tables, columns, constraints, and sample data as `Checkin_2/schema_3nf.sql` and `Checkin_2/sample_data.sql`. I verified this by comparing the `CREATE TABLE` statements that Peewee generated (shown in the app's SQL log) with `schema_3nf.sql`. Status is still stored as `Active`, `Consumed`, or `Discarded`, and Expired and Expiring Soon are still calculated from `ExpirationDate` and the current date.

**Demo video:** https://youtu.be/6hwvDXyDR90

## 2. Technology Used

| Part | Tool | Purpose |
|---|---|---|
| Language | Python 3.14 | Application code |
| User interface | Toga (BeeWare) | Screens, dropdowns, table, buttons, text inputs |
| Android packaging | Briefcase (BeeWare) | Builds the Python app into an Android app and runs it on the emulator |
| ORM | Peewee 4.5 | Maps the tables to Python classes and generates the SQL |
| Database | SQLite | Stores the data in a file on the device |
| Testing | pytest | Automated tests for the validation rules |
| Device | Android emulator (beePhone-31) | Runs the app for testing and the demo video |

## 3. Application Architecture

The app code is in `smartpantry/src/smartpantry/`. Each layer only talks to the layer next to it, so the screen code never writes SQL directly.

| Layer | File | Responsibility |
|---|---|---|
| Screens | `app.py` | Main screen (filters, grocery table, buttons) and Add Item screen |
| Validation | `validation.py` | Checks user input before anything is sent to the database |
| Data access | `pantry.py` | Database operations for the features: list, filter, add, change status |
| ORM models | `models.py` | `Users`, `Categories`, and `GroceryItem` as Peewee classes with keys and constraints |
| Database setup | `database.py` | Opens the database, creates tables, loads sample data, turns on SQL logging |
| Database | `smart_pantry.db` | SQLite file stored in the app's private storage on the phone |

### Core Features and the SQL Behind Them

| Feature | SQL sent by the ORM (simplified) | Check-in 1 |
|---|---|---|
| Show active items | `SELECT ... FROM GroceryItem INNER JOIN Categories ... WHERE UserID = ? AND Status = ? ORDER BY ExpirationDate` | Query 1, Query 5 |
| Expired filter | `... AND ExpirationDate < ?` | Query 2 |
| Expiring in 7 days | `... AND ExpirationDate >= ? AND ExpirationDate <= ?` | Query 3 |
| Category filter | `... AND Categories.CategoryName = ?` | Query 4 |
| Add item | `INSERT INTO GroceryItem (UserID, CategoryID, ItemName, ...) VALUES (?, ?, ?, ...)` | New |
| Consumed / Discarded | `UPDATE GroceryItem SET Status = ? WHERE ItemID = ? AND UserID = ?` | New |

The first time the app opens, it creates the tables and loads the same sample data as Check-in 2 (2 users, 4 categories, 6 grocery items). The app currently uses one fixed user (UserID 1).

The app does not use `database/smart_pantry.db` from Check-in 2. That file is the local development database on the PC. The Android app creates and uses its own `smart_pantry.db` in the app's private storage on the phone, with the same schema.

## 4. Front-End Validation

When the user presses **Save** on the Add Item screen, the input is checked before anything is sent to the database. If anything is wrong, the errors are shown in red and nothing is saved.

| Field | Rule | What the database enforces |
|---|---|---|
| Item name | Required | NOT NULL |
| Item name | 100 characters or fewer | App only: SQLite does not enforce the `VARCHAR(100)` length |
| Category | Must be chosen from the list | Foreign key to `Categories` |
| Quantity | Whole number | App only: `INTEGER` is a type affinity in SQLite and can still store text |
| Quantity | Between 1 and 999 | `CHECK (Quantity > 0)`; the 999 limit is app only |
| Dates | `YYYY-MM-DD` format | NOT NULL only: SQLite's `DATE` type does not check the format |
| Purchase date | Not in the future | App only |
| Expiration date | Not before purchase date | `CHECK (ExpirationDate >= PurchaseDate)` |

`Checkin_3/sqlite_typing_check.py` inserts data directly into the Check-in 2 schema without the app. SQLite rejected `Quantity = 0`, but accepted a 150-character name, the text `'abc'` as a quantity, and `'not-a-date'` as an expiration date. This is why the front-end validation is needed.

The ORM sends values separately from the SQL using `?` placeholders, so user input is never pasted into the SQL text.

## 5. Running the App

### First-Time Setup

The virtual environment is not stored on GitHub, so create it once from the project directory and install Briefcase:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install briefcase
```

The first Android run downloads the Java JDK and Android SDK and can create an emulator. This can take several minutes.

### Running

From the project directory, activate the virtual environment and go to the app folder:

```powershell
.\.venv\Scripts\Activate.ps1
cd smartpantry
```

Run the app on the Android emulator:

```powershell
python -m briefcase run android
```

Run the app on the PC (quick testing):

```powershell
python -m briefcase dev
```

Run the automated tests:

```powershell
python -m briefcase dev --test
```

The app prints every SQL statement it sends to the database, starting with `SQL:`.

## 6. Testing

### Test Cases

15 test cases cover the core features: viewing and filtering the list (TC01–TC04), input validation (TC05–TC10), adding a valid item (TC11), and changing status and checking that data persists (TC12–TC15). All 15 passed on the Android emulator. The full table with steps and results is in `Checkin_3/test_cases.md`.

The demo video follows TC01 to TC15 in order, with the SQL log shown next to the emulator.

### Automated Tests

`smartpantry/tests/test_validation.py` contains 10 tests for the validation rules.

| Metric | Result |
|---|---|
| Automated tests passed | 11 / 11 |
| Validation tests | 10 |
| Briefcase starter test | 1 |

### Checking the Stored Data

After recording the demo, I copied the database from the emulator and queried User 1's items with plain SQL (`Checkin_3/phone_db_query_output.txt`):

| ItemID | ItemName | Category | Qty | ExpirationDate | Status |
|---|---|---|---:|---|---|
| 101 | Spinach | Vegetables | 1 | 2026-10-06 | Active |
| 102 | Milk | Dairy | 1 | 2026-10-05 | Active |
| 103 | Apples | Fruits | 5 | 2026-10-15 | Active |
| 106 | Bananas | Fruits | 3 | 2026-10-02 | Discarded |
| 107 | Yogurt | Dairy | 2 | 2026-12-11 | Consumed |

The original sample data contains six grocery records across two users. This output contains the five records that belong to User 1 after the demo: the four User 1 sample items (101, 102, 103, 106) and the Yogurt added in the video (107). Items 104 and 105 belong to User 2, so they are not included in this query.

## 7. Abstraction Roadblock: N+1 Queries

When loading a list of four grocery items, the SQL log showed **five SELECT queries** for that operation: one query to retrieve the grocery items and four additional queries to retrieve their categories (one for each `item.category.category_name`). This is the N+1 query problem.

| | SQL statements | Log |
|---|---:|---|
| Before the fix | 5 | `Checkin_3/sql_log_before_fix.txt` |
| After the fix (JOIN) | 1 | `Checkin_3/sql_log_after_fix.txt` |

`Checkin_3/raw_sql_check.py` checks this without the ORM, using plain `sqlite3`. It confirmed 5 statements before and 1 after, with the same results, and used `EXPLAIN QUERY PLAN` to show that the index Peewee creates on `UserID` changes the query from `SCAN` to `SEARCH ... USING INDEX`. The output is in `Checkin_3/raw_sql_check_output.txt`.

The fix was to join the Categories table in the same query:

```python
GroceryItem.select(GroceryItem, Category).join(Category)
```

```powershell
python Checkin_3\raw_sql_check.py
```

## 8. Entity-Relationship Diagram

![Smart Pantry ER Diagram](Checkin_3/Smart_Pantry_ERD.png)

## 9. Check-in 3 Files

| File | Purpose |
|---|---|
| `smartpantry/` | Android app source code and tests |
| `Checkin_3/Project_Checkin-3_Grocery Tracker.pdf` | Check-in 3 report |
| `Checkin_3/test_cases.md` | Test cases and results |
| `Checkin_3/sql_log_before_fix.txt`, `sql_log_after_fix.txt` | SQL logs before and after the N+1 fix |
| `Checkin_3/raw_sql_check.py`, `raw_sql_check_output.txt` | Raw SQL check without the ORM, and its output |
| `Checkin_3/sqlite_typing_check.py` | Shows which invalid values SQLite accepts without front-end validation |
| `Checkin_3/phone_smart_pantry.db`, `phone_db_query_output.txt` | Database copied from the emulator after the demo, and the query result |
| `Checkin_3/Smart_Pantry_ERD.png` | ER diagram |

## 10. Limitations and Future Work

- The app uses one fixed user (UserID 1). A login screen and multi-user access are not implemented yet.
- Items can be added and marked as consumed or discarded, but editing and deleting items from the Check-in 1 scope are not implemented yet.
- Dates are entered as text in `YYYY-MM-DD` format instead of with a date picker.
- Expiration notifications remain out of scope, as decided in Check-in 1.
- The app was tested on the Android emulator only, not on a physical phone or iOS.

## 11. AI Assistance

For Check-in 3, I used Claude and ChatGPT as AI-assisted tools during the development process. Claude assisted with selecting the Python, BeeWare, and Peewee technologies, developing application components, preparing automated tests and SQL verification scripts, creating the ER diagram, and troubleshooting development issues. ChatGPT provided a second opinion on the development approach and reviewed the report.

I ran the commands and tests on my PC and Android emulator, examined their outputs, recorded the demonstration video, and reviewed the application and report.

---

## Project Progression

Check-in 1 established the initial project scope, two-table database design, and example SQL queries and relational algebra operations.

During Check-in 2, I reviewed functional dependencies and normalization, introduced the `Categories` table, implemented the revised SQLite schema, inserted sample data, and tested the relationships using a JOIN query.

During Check-in 3, I connected the Check-in 2 database to the Android application through the Peewee ORM, added front-end validation, completed 15 manual test cases and 11 automated tests (10 validation tests and 1 Briefcase starter test), recorded the demo video, and investigated and fixed an N+1 query problem at the SQL level.
