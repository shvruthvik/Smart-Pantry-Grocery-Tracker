
# Smart Pantry: Grocery Expiration & Waste Tracker
## Check-in 2 — Normalization Notes

**Student:** Chiranjeevi Venkata Shiva Ruthvik Savaram  
**Student ID:** Y247K345  
**Course:** Database Systems

## 1. Purpose

The purpose of this document is to explain the functional dependencies and normalization decisions for the Smart Pantry database. The design was reviewed using First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF).

## 2. Functional Dependencies

### Users

The Users table contains the following attributes:

`Users(UserID, Name, Email)`

Functional dependencies:

- `UserID → Name, Email`
- `Email → UserID, Name`, because Email is defined as `UNIQUE` and `NOT NULL`.

UserID is the primary key, while Email acts as an alternate candidate key under these constraints.

### Original GroceryItem Table

The original GroceryItem table contains:

`GroceryItem(ItemID, UserID, ItemName, Category, Quantity, PurchaseDate, ExpirationDate, Status)`

Functional dependency:

- `ItemID → UserID, ItemName, Category, Quantity, PurchaseDate, ExpirationDate, Status`

ItemID uniquely identifies each grocery record.

## 3. Normalization Analysis

### First Normal Form (1NF)

A table satisfies 1NF when each field contains a single, atomic value and there are no repeating groups.

The Users and GroceryItem tables use individual fields for their attributes. For example, each grocery record stores one item name, one category, one quantity, and one expiration date.

Therefore, the original tables satisfy 1NF, assuming each field contains a single value.

### Second Normal Form (2NF)

A table satisfies 2NF when it is in 1NF and every non-key attribute depends on the whole candidate key, rather than only part of a composite candidate key.

The Users table has a single-column primary key, UserID. The original GroceryItem table also has a single-column primary key, ItemID. There are no partial dependencies on a composite primary key in these tables.

Therefore, both tables satisfy 2NF under the identified functional dependencies.

### Third Normal Form (3NF)

A table satisfies 3NF when it is in 2NF and has no inappropriate transitive dependencies of non-key attributes on a candidate key.

Based on the functional dependencies identified for the original Users and GroceryItem tables, there is no demonstrated transitive dependency that violates 3NF. The original tables therefore satisfy 3NF under the stated assumptions.

## 4. Potential Data Anomalies

If user details and grocery details were stored together in a single flattened table, the same user name and email could be repeated across multiple grocery records.

This could lead to the following anomalies:

- **Update anomaly:** A user's email would need to be changed in multiple rows.
- **Insertion anomaly:** User information could be difficult to store before a grocery record exists.
- **Deletion anomaly:** Deleting a user's final grocery record could also remove the only copy of that user's information.

Separating user information into the Users table avoids these forms of unnecessary duplication.

## 5. Category Design Improvement

The original GroceryItem table stored the category as text in each grocery record. The revised design introduces a separate Categories table:

`Categories(CategoryID, CategoryName)`

The revised GroceryItem table stores CategoryID as a foreign key instead of repeating the category name.

This design improvement:

- Standardizes category names.
- Reduces repeated category text.
- Helps prevent inconsistent category spelling.
- Allows category names to be maintained in one place.
- Establishes a foreign-key relationship between grocery items and categories.

This change is a design improvement; it is not presented as a correction of a proven 3NF violation in the original tables.

## 6. Final Proposed Schema

The final proposed database consists of three tables:

- **Users:** Stores user information.
- **Categories:** Stores the available grocery categories.
- **GroceryItem:** Stores grocery details and references Users and Categories through foreign keys.

Additional constraints include:

- Unique user email addresses.
- Unique category names.
- Positive quantities.
- Permitted item statuses: `Active`, `Consumed`, and `Discarded`.
- An expiration date that cannot precede the purchase date.

Expired and Expiring Soon are derived from ExpirationDate and the current date rather than stored as permanent status values.

## 7. Database Testing

The proposed schema and sample data were tested using SQLite.

The database contains:

| Table | Number of Records |
|---|---:|
| Users | 2 |
| Categories | 4 |
| GroceryItem | 6 |

A JOIN query was executed across Users, Categories, and GroceryItem. All six grocery records were returned with the expected user names and category names.

The results confirmed that the sample records reference the expected users and categories.

## 8. Conclusion

The normalization review found that the original Users and GroceryItem tables satisfy 1NF, 2NF, and 3NF under the identified functional dependencies and assumptions. The final proposed schema separates category names into a Categories table to improve consistency and maintainability.

The revised database was tested using sample records and a JOIN query to verify that grocery items correctly reference their users and categories.
