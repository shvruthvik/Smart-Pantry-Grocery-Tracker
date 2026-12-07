# Smart Pantry – Demo Video Script (Check-in 3)

Dates assume recording on **Dec 6, 2026**:
today `2026-12-06` · yesterday `2026-12-05` · today+3 `2026-12-09` · today+5 `2026-12-11` · today+10 `2026-12-16`

Screen: emulator on the left, VS Code Terminal 2 (SQL log) on the right.

---

## Intro
**Do:** Nothing yet. App is open on the main screen.

**Say:**
> "Hi, I'm Ruthvik. This is Check-in 3 for my Smart Pantry grocery expiration tracker. The app runs on the Android emulator. It's written in Python using BeeWare, and it uses the Peewee ORM to talk to a SQLite database with the same 3NF schema from Check-in 2: Users, Categories, and GroceryItem. On the right is the app's SQL log, so every query the ORM sends to the database shows up there."

---

## TC01 – App start and list
**Do:**
1. In the SQL log, scroll up to the `CREATE TABLE` lines.
2. Scroll down through the `INSERT` lines to the last `SELECT ... INNER JOIN` line.

**Point at:** `CREATE TABLE`, the `INSERT` lines, then the `INNER JOIN` SELECT. Then the 4 items on the phone.

**Say:**
> "When the app opened for the first time, the ORM created my three tables, with the same keys and CHECK constraints as Check-in 2, and loaded my sample data with these INSERT statements. Then it ran one SELECT with an INNER JOIN between GroceryItem and Categories to load Ruthvik's active groceries: Bananas, Milk, Spinach, and Apples, sorted by expiration date. The Status says Expired. That isn't stored in the database; the app calculates it from the expiration date."

---

## TC02 – Expired filter
**Do:**
1. Tap the first dropdown (**Active items**).
2. Choose **Expired**.

**Point at:** the new SELECT line with `ExpirationDate < ?`.

**Say:**
> "When I choose Expired, the ORM sends a new SELECT where the expiration date is before today. All four items show, because they expired in October."

---

## TC03 – Expiring in 7 days
**Do:**
1. Tap the first dropdown.
2. Choose **Expiring in 7 days**.

**Point at:** the empty list and the SELECT with `>=` and `<=` on ExpirationDate.

**Say:**
> "Expiring in 7 days looks for items between today and seven days from now. The list is empty because nothing is expiring soon yet. I'll come back here after adding an item."

---

## TC04 – Category filter
**Do:**
1. First dropdown → **Active items**.
2. Second dropdown → **Fruits**.
3. After talking, second dropdown → **All categories**.

**Point at:** `"t2"."CategoryName" = ?` in the SELECT, and Bananas and Apples on the phone.

**Say:**
> "The category filter adds a condition on CategoryName from the joined Categories table, so only Fruits show: Bananas and Apples. I'll set it back to All categories."

---

## TC05 – Empty fields
**Do:**
1. Tap **ADD ITEM**.
2. Don't type anything. Tap **SAVE**.

**Point at:** the red errors on the phone, then the SQL log: no new INSERT line.

**Say:**
> "Now front-end validation. If I press Save with empty fields, the app shows four errors: the name is required, I need to choose a category, quantity must be a whole number, and the expiration date must be in year-month-day format. The SQL log shows no INSERT. The invalid data was stopped before it reached the database."

---

## TC06 – Quantity not a number
**Do:**
1. Name: `Yogurt`
2. Category: **Dairy**
3. Quantity: `abc`
4. Purchase date: leave `2026-12-06`
5. Expiration date: `2026-12-11`
6. Tap **SAVE**.

**Point at:** "Quantity must be a whole number." No INSERT in the log.

**Say:**
> "If I type letters for the quantity, the app says the quantity must be a whole number. Still no INSERT."

---

## TC07 – Quantity zero
**Do:**
1. Change Quantity to `0`.
2. Tap **SAVE**.

**Point at:** "Quantity must be between 1 and 999."

**Say:**
> "Zero isn't allowed either. My database already has a CHECK constraint that Quantity must be greater than zero, but the app catches it first and shows a clear message instead of a database error."

---

## TC08 – Wrong date format
**Do:**
1. Change Quantity to `2`.
2. Change Purchase date to `12/01/2026`.
3. Tap **SAVE**.

**Point at:** "Purchase date must be in YYYY-MM-DD format."

**Say:**
> "A date in the wrong format is rejected."

---

## TC09 – Purchase date in the future
**Do:**
1. Purchase date: `2026-12-09`
2. Expiration date: `2026-12-16`
3. Tap **SAVE**.

**Point at:** "Purchase date cannot be in the future."

**Say:**
> "A purchase date in the future doesn't make sense, so it's rejected. This one is an app-level rule; it's not a database constraint."

---

## TC10 – Expiration before purchase
**Do:**
1. Purchase date: `2026-12-06`
2. Expiration date: `2026-12-05`
3. Tap **SAVE**.

**Point at:** "Expiration date cannot be before the purchase date."

**Say:**
> "An expiration date before the purchase date is rejected. This matches the ExpirationDate greater-than-or-equal-to PurchaseDate check in my schema."

---

## TC11 – Valid item
**Do:**
1. Expiration date: `2026-12-11` (Purchase stays `2026-12-06`).
2. Tap **SAVE**.
3. First dropdown → **Expiring in 7 days**.

**Point at:** the `INSERT INTO "GroceryItem" ... VALUES (?, ?, ...)` line, the message "Added Yogurt.", then Yogurt in the list with "Expires soon".

**Say:**
> "Now all the input is valid, so this time the log shows an INSERT. The values are sent separately from the SQL as parameters, these question marks, which protects the database from SQL injection. The app returns to the list with 'Added Yogurt', and under Expiring in 7 days, Yogurt now shows with the status 'Expires soon'."

---

## TC12 – No item selected
**Do:**
1. First dropdown → **Active items**.
2. Don't tap any row. Tap **CONSUMED**.

**Point at:** "Select an item in the list first." No UPDATE in the log.

**Say:**
> "If I press Consumed without selecting an item, the app asks me to select one first, and nothing is sent to the database."

---

## TC13 – Mark consumed
**Do:**
1. Tap the **Yogurt** row.
2. Tap **CONSUMED**.

**Point at:** the `UPDATE "GroceryItem" SET "Status" = ?` line, and Yogurt disappearing from the list.

**Say:**
> "When I select Yogurt and press Consumed, the ORM sends an UPDATE that sets its Status to Consumed, only for this item and this user. It disappears from the Active list."

---

## TC14 – Mark discarded
**Do:**
1. Tap the **Bananas** row.
2. Tap **DISCARDED**.
3. First dropdown → **All items**.

**Point at:** the second UPDATE line, then Yogurt = Consumed and Bananas = Discarded on the phone.

**Say:**
> "Same for Discarded. Under All items, Yogurt shows Consumed and Bananas shows Discarded. These are the three stored statuses in my design: Active, Consumed, and Discarded."

---

## TC15 – Data persists
**Do:**
1. Tap the **square** button at the bottom of the emulator (recent apps).
2. Swipe the Smart Pantry card **up** to close it.
3. Swipe up on the home screen and tap the **Smart Pantry** icon.
4. First dropdown → **All items**.

**Point at:** the new startup lines: `CREATE TABLE IF NOT EXISTS`, but **no INSERT** this time. Then Yogurt and Bananas still showing their statuses.

**Say:**
> "Finally, I close the app completely and open it again. The log shows the tables are only created if they don't exist, and no sample data is inserted again, because the data is already there. Yogurt is still Consumed and Bananas is still Discarded, because everything is stored in the SQLite database on the phone, not just in memory."

---

## Closing
**Do:** Nothing.

**Say:**
> "All 15 of my test cases passed, and my 11 automated tests for the validation rules also pass. During development, this SQL log also helped me find a problem that the ORM was hiding: it was sending a separate query for every item's category. I explain how I found it, checked it with raw SQL, and fixed it with a JOIN in my report. Thank you."
