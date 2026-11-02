-- Smart Pantry: Grocery Expiration & Waste Tracker
-- Check-in 2: Sample Data
--
-- Run schema_3nf.sql before running this file.
-- Insert order:
-- 1. Users
-- 2. Categories
-- 3. GroceryItem

-- --------------------------------------------------
-- 1. Insert Users
-- --------------------------------------------------

INSERT INTO Users (UserID, Name, Email)
VALUES
    (1, 'Ruthvik', 'ruthvik@mail.com'),
    (2, 'John', 'john@mail.com');


-- --------------------------------------------------
-- 2. Insert Categories
-- --------------------------------------------------

INSERT INTO Categories (CategoryID, CategoryName)
VALUES
    (1, 'Vegetables'),
    (2, 'Dairy'),
    (3, 'Fruits'),
    (4, 'Bakery');


-- --------------------------------------------------
-- 3. Insert Grocery Items
-- --------------------------------------------------

INSERT INTO GroceryItem
    (ItemID, UserID, CategoryID, ItemName, Quantity,
     PurchaseDate, ExpirationDate, Status)
VALUES
    (101, 1, 1, 'Spinach', 1, '2026-10-01', '2026-10-06', 'Active'),
    (102, 1, 2, 'Milk', 1, '2026-10-02', '2026-10-05', 'Active'),
    (103, 1, 3, 'Apples', 5, '2026-10-01', '2026-10-15', 'Active'),
    (104, 2, 2, 'Yogurt', 2, '2026-10-01', '2026-10-03', 'Active'),
    (105, 2, 4, 'Bread', 1, '2026-10-03', '2026-10-08', 'Active'),
    (106, 1, 3, 'Bananas', 3, '2026-09-28', '2026-10-02', 'Active');
    