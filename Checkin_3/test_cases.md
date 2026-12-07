# Smart Pantry – Check-in 3 Test Cases

**Summary:** 15 of 15 manual test cases passed on the Android emulator; 11 of 11 automated tests passed.

- Device: Android emulator (Briefcase-created AVD)
- Logged-in user: UserID 1 (Ruthvik)
- "Today" = the emulator's current date. Dates below are written relative to today.

## A. Viewing data (ORM → SQLite → screen)

| ID | Feature | Steps | Expected result | Result |
|---|---|---|---|---|
| TC01 | App start / list | Open the app | Main screen loads Ruthvik's active items from the database (Bananas, Milk, Spinach, Apples from the sample data), sorted by expiration date | Passed |
| TC02 | Expired filter | Choose **Expired** in the first dropdown | Only active items whose expiration date is before today are shown, with Status "Expired" | Passed |
| TC03 | Expiring-soon filter | Choose **Expiring in 7 days** | Only active items expiring between today and today + 7 days are shown, with Status "Expires soon" | Passed |
| TC04 | Category filter | Choose **Active items**, then **Fruits** in the second dropdown | Only Fruits items are shown (Bananas, Apples) | Passed |

## B. Adding an item (front-end validation)

For each case: press **Add item**, enter the values, press **Save**.
Unless stated, use: Name `Yogurt`, Category `Dairy`, Quantity `2`, Purchase date = today, Expiration date = today + 5 days.

| ID | Input being tested | Value entered | Expected result | Result |
|---|---|---|---|---|
| TC05 | All fields empty | Leave Name, Category, Quantity, Expiration empty | Red errors: "Item name is required.", "Please choose a category.", "Quantity must be a whole number.", "Expiration date must be in YYYY-MM-DD format." Nothing is saved | Passed |
| TC06 | Quantity not a number | Quantity `abc` | "Quantity must be a whole number." Nothing is saved | Passed |
| TC07 | Quantity zero | Quantity `0` | "Quantity must be between 1 and 999." Nothing is saved | Passed |
| TC08 | Wrong date format | Purchase date `12/01/2026` | "Purchase date must be in YYYY-MM-DD format." Nothing is saved | Passed |
| TC09 | Purchase date in the future | Purchase date = today + 3 days, Expiration = today + 10 days | "Purchase date cannot be in the future." Nothing is saved | Passed |
| TC10 | Expiration before purchase | Purchase = today, Expiration = yesterday | "Expiration date cannot be before the purchase date." Nothing is saved | Passed |
| TC11 | Valid item | Default values above | Returns to main screen, message "Added Yogurt.", Yogurt appears under **Expiring in 7 days** with Status "Expires soon" | Passed |

## C. Updating status

| ID | Feature | Steps | Expected result | Result |
|---|---|---|---|---|
| TC12 | No item selected | Press **Consumed** without selecting a row | Message "Select an item in the list first." Nothing changes | Passed |
| TC13 | Mark consumed | Select Yogurt, press **Consumed** | Message "Yogurt marked as Consumed."; Yogurt disappears from Active items; under **All items** it shows Status "Consumed" | Passed |
| TC14 | Mark discarded | Select Bananas (Active items), press **Discarded** | Message "Bananas marked as Discarded."; under **All items** it shows Status "Discarded" | Passed |
| TC15 | Data persists | Close the app completely and reopen it | Yogurt and Bananas keep their Consumed / Discarded status (data is stored in SQLite, not memory) | Passed |

## D. Automated tests (run on PC)

Command: `python -m briefcase dev --test` (in the `smartpantry` folder)

The 10 tests in `tests/test_validation.py` check the same validation rules as TC05–TC11 directly against `validation.py`.

| Result | Passed |
|---|---|
| Tests passed / total | 11 / 11 |
