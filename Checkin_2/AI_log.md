
# AI Log

## Entry 1

**Date and Time:** October 23, 7:00 PM

**AI Tool:** ChatGPT

**Prompt:** I need to complete Check-in 2 for my Smart Pantry: Grocery Expiration & Waste Tracker database project. Can you help me understand the requirements for functional dependencies and normalization?

**Response Synopsis:** Received explanations of functional dependencies, candidate keys, and the requirements of First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF).

**Changes Made:** Reviewed the existing Users and GroceryItem tables and documented their functional dependencies and normalization analysis.

---

## Entry 2

**Date and Time:** October 23, 8:10 PM

**AI Tool:** ChatGPT

**Prompt:** How can I improve my existing database schema to make category management more consistent while maintaining appropriate primary-key and foreign-key relationships?

**Response Synopsis:** Received suggestions for separating category information into a dedicated Categories table and referencing it from GroceryItem using a foreign key.

**Changes Made:** Prepared the revised schema containing Users, Categories, and GroceryItem tables, with appropriate keys and constraints.

---

## Entry 3

**Date and Time:** October 23, 9:45 PM

**AI Tool:** ChatGPT

**Prompt:** Can you help me create SQL INSERT statements for my proposed database schema using my existing sample users and grocery records?

**Response Synopsis:** Received assistance mapping the existing grocery records to category IDs and organizing the SQL statements in the correct insertion order.

**Changes Made:** Created the sample_data.sql file containing sample records for Users, Categories, and GroceryItem.

---

## Entry 4

**Date and Time:** October 24, 8:00 PM

**AI Tool:** ChatGPT

**Prompt:** I have created my SQL files in Visual Studio Code. How can I execute the schema and sample data using SQLite and verify that the database works correctly?

**Response Synopsis:** Received guidance on creating an SQLite database file, executing SQL scripts through Python's sqlite3 module, and checking whether the tables and records were created successfully.

**Changes Made:** Created the local SQLite database, executed the schema and sample data scripts, and verified that the database contained 2 users, 4 categories, and 6 grocery records.

---

## Entry 5

**Date and Time:** October 24, 8:50 PM

**AI Tool:** ChatGPT

**Prompt:** How can I verify that the grocery records correctly reference their associated users and categories?

**Response Synopsis:** Received a SQL JOIN query to retrieve grocery records together with their associated user names and category names.

**Changes Made:** Executed the JOIN query and confirmed that all six grocery records returned the expected user and category information.

---

## Entry 6

**Date and Time:** October 24, 9:30 PM

**AI Tool:** ChatGPT

**Prompt:** Can you help me organize my normalization analysis and database documentation into Markdown files for my project submission?

**Response Synopsis:** Received assistance organizing the normalization notes, documenting the database design decisions, and structuring the project documentation.

**Changes Made:** Prepared normalization_notes.md and this AI_Log.md file for the Check-in 2 deliverables.

---

## Reflection

AI assistance was used as a support tool for understanding database concepts, organizing SQL scripts, and troubleshooting SQLite execution. I created and saved the project files, executed the SQL commands locally, and reviewed the database output to verify the tables, sample records, and relationships.

This process helped me understand the proposed schema, functional dependencies, normalization concepts, and the use of primary keys and foreign keys. Further practice with SQL and normalization will help me complete similar database design tasks more independently.
