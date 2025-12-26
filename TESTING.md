# Testing & Validation Guide

## Test Execution Plan

### Phase 1: Database Setup Validation

**Test 1.1: Verify Database Creation**
```sql
-- Run in MySQL terminal
SHOW DATABASES;
USE inventory_system;
SHOW TABLES;
```
Expected: 5 tables + 6 views created successfully

**Test 1.2: Verify Sample Data**
```sql
SELECT COUNT(*) FROM categories;    -- Should show 5
SELECT COUNT(*) FROM suppliers;     -- Should show 5
SELECT COUNT(*) FROM items;         -- Should show 11
SELECT COUNT(*) FROM users;         -- Should show 3
```

**Test 1.3: Verify Views**
```sql
SELECT * FROM vw_inventory_dashboard;
SELECT * FROM vw_low_stock_items;
SELECT * FROM vw_category_wise_inventory;
```
Expected: All views return data without errors

---

### Phase 2: Authentication Testing

**Test 2.1: Valid ADMIN Login**
```
1. Run: python main.py
2. Username: admin01
3. Password: admin123_hash
Expected: Login successful, role shows ADMIN
```

**Test 2.2: Valid OPERATOR Login**
```
1. Run: python main.py
2. Username: operator01
3. Password: operator123_hash
Expected: Login successful, role shows OPERATOR
```

**Test 2.3: Invalid Username**
```
1. Username: invalid_user
2. Password: anything
Expected: "User not found" message
```

**Test 2.4: Invalid Password**
```
1. Username: admin01
2. Password: wrongpassword
Expected: Should handle gracefully (in production would reject)
```

**Test 2.5: Logout**
```
1. After login, choose Logout
Expected: Session ends, return to login screen
```

---

### Phase 3: Inventory Management Testing

**Test 3.1: Add Category (ADMIN Only)**
```
Menu: 1 → 1
Category Name: Test Category
Description: Test Description
Expected: Success message, category ID assigned
```

**Test 3.2: View Categories**
```
Menu: 1 → 2
Expected: Table shows all categories including newly added one
```

**Test 3.3: Add Category as OPERATOR (Should Fail)**
```
Login as: operator01
Menu: 1 → 1
Expected: "Only ADMIN can add categories"
```

**Test 3.4: Add Supplier (ADMIN Only)**
```
Menu: 1 → 4
Supplier Name: Test Supplier
Contact: Test Contact
Email: test@example.com
Phone: 1234567890
City: Test City
Expected: Success message
```

**Test 3.5: View Suppliers**
```
Menu: 1 → 5
Expected: Table shows all suppliers
```

**Test 3.6: Add Item**
```
Menu: 1 → 7
Item Name: Test Item
Category ID: 1
Supplier ID: 1
Initial Quantity: 100
Reorder Level: 50
Unit Price: 500.00
Expected: Item added successfully
```

**Test 3.7: View Items**
```
Menu: 1 → 8
Expected: Table shows all items with details (name, category, supplier, qty, price, value)
```

**Test 3.8: Update Item**
```
Menu: 1 → 9
Item ID: (ID of test item)
New Item Name: Updated Test Item
New Reorder Level: 75
New Unit Price: 600.00
Expected: Item updated successfully
```

**Test 3.9: Soft Delete Item**
```
Menu: 1 → 10
Item ID: (ID of test item)
Expected: Item deleted (marked inactive), no longer visible in listings
```

---

### Phase 4: Stock Transaction Testing

**Test 4.1: Record Stock IN**
```
Login as: operator01
Menu: 2 → 1
Item ID: 1 (Ballpoint Pen)
Quantity: 50
Remarks: Received from supplier
Expected: Success, message shows "+50 units"
```

**Test 4.2: Verify Quantity Updated**
```
Menu: 1 → 8
Check Item ID 1
Expected: current_quantity increased by 50
```

**Test 4.3: Record Stock OUT**
```
Menu: 2 → 2
Item ID: 1
Quantity: 20
Remarks: Issued to office
Expected: Success, message shows "-20 units", remaining quantity
```

**Test 4.4: Prevent Over-Issue (Insufficient Stock)**
```
Menu: 2 → 2
Item ID: 1 (if current qty is 30)
Quantity: 50
Expected: Error "Insufficient stock! Available: 30, Required: 50"
```

**Test 4.5: View Transaction History**
```
Menu: 2 → 3
Expected: Table shows all transactions with:
- Item name
- Type (IN/OUT)
- Quantity
- Date/Time
- Remarks
- Performed by (username)
```

**Test 4.6: View Monthly Summary**
```
Menu: 2 → 4
Expected: Table shows monthly inflow/outflow by item
```

---

### Phase 5: Reporting & Analytics Testing

**Test 5.1: Dashboard Overview**
```
Menu: 3
Expected: Shows KPIs:
- Total active items
- Total stock quantity
- Total inventory value
- Items below reorder level
- Active suppliers
- Total categories
```

**Test 5.2: Low Stock Items Report**
```
Menu: 3 → 1
Expected: Shows items where qty <= reorder_level
Should auto-export to CSV
Check: exports/low_stock_report_*.csv exists
```

**Test 5.3: Category-wise Report**
```
Menu: 3 → 2
Expected: Summary by category (count, qty, value)
Auto-exports to CSV
```

**Test 5.4: Supplier-wise Report**
```
Menu: 3 → 3
Expected: Summary by supplier
Shows items supplied, total qty, total value, items below reorder
Auto-exports to CSV
```

**Test 5.5: Most Frequently Used Items**
```
Menu: 3 → 4
Expected: Items sorted by usage (transaction count)
Shows last used date, total units used, usage value
```

**Test 5.6: Monthly Stock Usage**
```
Menu: 3 → 5
Expected: Month-wise inflow/outflow by item
Shows usage value calculations
```

**Test 5.7: Inventory Value by Category**
```
Menu: 3 → 6
Expected: Categories with their inventory values
Shows % of total value
```

**Test 5.8: Stock Movement Summary**
```
Menu: 3 → 7
Expected: Daily summary of last 30 days
Shows total IN/OUT quantities by day
```

---

### Phase 6: CSV Export Testing

**Test 6.1: Verify Export Directory**
```
Check folder: exports/
Expected: Directory exists and is accessible
```

**Test 6.2: Verify CSV Filename Format**
```
Expected format: report_name_YYYYMMDD_HHMMSS.csv
Example: low_stock_report_20251225_190000.csv
```

**Test 6.3: Verify CSV Content**
```
Open any exported CSV
Expected:
- Header comments with timestamp
- Column headers
- Data rows
- Proper formatting
```

**Test 6.4: Multiple Export Test**
```
Export same report 3 times
Check exports/ folder
Expected: 3 different files with different timestamps
```

---

### Phase 7: Edge Cases & Error Handling

**Test 7.1: Negative Quantity**
```
Menu: 2 → 1
Item ID: 1
Quantity: -10
Expected: Error "Quantity must be greater than 0"
```

**Test 7.2: Zero Quantity**
```
Menu: 2 → 2
Item ID: 1
Quantity: 0
Expected: Error "Quantity must be greater than 0"
```

**Test 7.3: Invalid Item ID**
```
Menu: 2 → 1
Item ID: 99999
Quantity: 10
Expected: Error "Item not found or inactive"
```

**Test 7.4: Duplicate Category Name**
```
Menu: 1 → 1
Category Name: (existing category)
Expected: MySQL constraint error caught, user-friendly message
```

**Test 7.5: Delete Category with Active Items**
```
Menu: 1 → 3
Category ID: (category with items)
Expected: Error "Category has X active items. Cannot delete."
```

**Test 7.6: Database Connection Failure**
```
Edit main.py with wrong password
Run: python main.py
Expected: "Failed to connect to database. Exiting."
Logs should show connection error
```

---

### Phase 8: Role-Based Access Control

**Test 8.1: ADMIN Can Add Items**
```
Login: admin01
Menu: 1 → 7
Expected: Can add items
```

**Test 8.2: OPERATOR Cannot Add Items**
```
Login: operator01
Menu: 1 → 7
Expected: "Only ADMIN can add items"
```

**Test 8.3: OPERATOR Can Record Transactions**
```
Login: operator01
Menu: 2 → 1
Expected: Can record stock IN
```

**Test 8.4: ADMIN Can Also Record Transactions**
```
Login: admin01
Menu: 2 → 1
Expected: Can record stock IN (ADMIN superset of OPERATOR)
```

---

### Phase 9: Performance Testing

**Test 9.1: Large Dataset Handling**
```
SQL: Insert 1000 items
Run: Menu: 1 → 8
Expected: Report loads within reasonable time
```

**Test 9.2: Complex Report Generation**
```
Menu: 3 → 5 (monthly usage with many items)
Expected: Generates within 5 seconds
```

**Test 9.3: Large CSV Export**
```
Generate report with 1000+ items
Export to CSV
Expected: File created, readable, no corruption
```

---

### Phase 10: Logging Verification

**Test 10.1: Check Log File**
```
Check: logs/inventory_system_YYYYMMDD.log
Expected:
- System startup message
- Database connection success
- User login attempts
- Database operations
- Error messages (if any)
- Timestamps on all entries
```

**Test 10.2: Verify Console Output**
```
Run application
Expected: Same messages appear in both console and log file
```

---

## Test Summary Template

```
Project: Inventory & Data Analytics System
Version: 1.0
Test Date: __________
Tested By: __________

Phase 1: Database Setup       ✓ PASS / ✗ FAIL
Phase 2: Authentication       ✓ PASS / ✗ FAIL
Phase 3: Inventory Mgmt       ✓ PASS / ✗ FAIL
Phase 4: Transactions         ✓ PASS / ✗ FAIL
Phase 5: Reporting            ✓ PASS / ✗ FAIL
Phase 6: CSV Export           ✓ PASS / ✗ FAIL
Phase 7: Error Handling       ✓ PASS / ✗ FAIL
Phase 8: RBAC                 ✓ PASS / ✗ FAIL
Phase 9: Performance          ✓ PASS / ✗ FAIL
Phase 10: Logging             ✓ PASS / ✗ FAIL

Overall Result: ✓ READY FOR DEPLOYMENT / ✗ ISSUES FOUND

Issues Found:
1. _________________
2. _________________

Sign-off: _______________  Date: __________
```

---

## Quick Test Checklist

- [ ] Database created and populated
- [ ] Can login as ADMIN
- [ ] Can login as OPERATOR  
- [ ] Can add item as ADMIN
- [ ] Cannot add item as OPERATOR
- [ ] Can record stock IN/OUT as OPERATOR
- [ ] All reports generate without errors
- [ ] CSV exports created successfully
- [ ] No crashes or unhandled exceptions
- [ ] Logs created and populated
