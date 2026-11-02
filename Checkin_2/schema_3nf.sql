-- Smart Pantry: Grocery Expiration & Waste Tracker
-- Check-in 2: Final Proposed Database Schema
-- Database tables: Users, Categories, GroceryItem
--
-- Design notes:
-- 1. Users stores user information.
-- 2. Categories stores standardized grocery category names.
-- 3. GroceryItem stores grocery records and references Users and Categories.
-- 4. Expired and Expiring Soon are calculated from ExpirationDate
--    and the current date, not stored as permanent statuses.

-- --------------------------------------------------
-- 1. Create Users table
-- --------------------------------------------------

DROP TABLE IF EXISTS GroceryItem;
DROP TABLE IF EXISTS Categories;
DROP TABLE IF EXISTS Users;
CREATE TABLE Users (
    UserID INTEGER PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(150) NOT NULL UNIQUE
);

-- --------------------------------------------------
-- 2. Create Categories table
-- --------------------------------------------------

DROP TABLE IF EXISTS GroceryItem;
DROP TABLE IF EXISTS Categories;
DROP TABLE IF EXISTS Users;
CREATE TABLE Categories (
    CategoryID INTEGER PRIMARY KEY,
    CategoryName VARCHAR(50) NOT NULL UNIQUE
);

-- --------------------------------------------------
-- 3. Create GroceryItem table
-- --------------------------------------------------

DROP TABLE IF EXISTS GroceryItem;
DROP TABLE IF EXISTS Categories;
DROP TABLE IF EXISTS Users;
CREATE TABLE GroceryItem (
    ItemID INTEGER PRIMARY KEY,
    UserID INTEGER NOT NULL,
    CategoryID INTEGER NOT NULL,
    ItemName VARCHAR(100) NOT NULL,
    Quantity INTEGER NOT NULL CHECK (Quantity > 0),
    PurchaseDate DATE NOT NULL,
    ExpirationDate DATE NOT NULL,
    Status VARCHAR(20) NOT NULL
        CHECK (Status IN ('Active', 'Consumed', 'Discarded')),

    FOREIGN KEY (UserID)
        REFERENCES Users(UserID),

    FOREIGN KEY (CategoryID)
        REFERENCES Categories(CategoryID),

    CHECK (ExpirationDate >= PurchaseDate)
);