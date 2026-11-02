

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

To recreate the database from scratch, first ensure the database file does not contain existing tables or records. Back up any data you want to preserve before resetting it.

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

Run this only when the tables are empty.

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

**Important:** These commands are intended for an empty database. They are not intended to be rerun against an existing database containing the tables or sample records. To repeat the setup, use a separate test database or back up the existing database before resetting it. Run `schema_3nf.sql` first, followed by `sample_data.sql`.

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

## Project Progression

Check-in 1 established the initial project scope, two-table database design, and example SQL queries and relational algebra operations.

During Check-in 2, I reviewed functional dependencies and normalization, introduced the `Categories` table, implemented the revised SQLite schema, inserted sample data, and tested the relationships using a JOIN query.

During Check-in 3, I plan to continue developing the Android application, integrate it with the database through the appropriate data-access layer, and test the application functionality.
