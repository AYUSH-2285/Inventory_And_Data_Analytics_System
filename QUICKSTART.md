# Quick Start Guide

## Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Create MySQL Database

### Option A: Using MySQL Command Line
```bash
mysql -u root -p < setup_database.sql
```
powershell
```bash
Get-Content setup_database.sql | mysql -u root -p
```

### Option B: Using MySQL Workbench
1. Open MySQL Workbench
2. Open File → setup_database.sql
3. Click Execute (⚡ button)

### Option C: Manual Setup
```bash
# Connect to MySQL
mysql -u root -p

# Run commands from setup_database.sql one by one
CREATE DATABASE IF NOT EXISTS inventory_system;
USE inventory_system;
-- ... (continue with other CREATE statements)
```

## Step 3: Configure Database Connection

Edit `main.py` line ~29:
```python
self.db_manager = DatabaseManager(
    host='localhost',
    user='root',
    password='YOUR_MYSQL_PASSWORD',  # ← Change this
    database='inventory_system'
)
```

## Step 4: Run the Application

```bash
python main.py
```

## Default Login Credentials

```
Username: admin01
Password: admin123_hash

OR

Username: operator01
Password: operator123_hash
```

## First Steps After Login

### As ADMIN (admin01):
1. Go to "Inventory Management"
2. View existing categories, suppliers, and items (already loaded)
3. Try adding a new category
4. Try adding a new supplier
5. Try adding a new item

### As OPERATOR (operator01):
1. Go to "Stock Transactions"
2. Record Stock IN for an existing item (e.g., Item ID 1, Quantity 50)
3. Record Stock OUT (e.g., Item ID 1, Quantity 10)
4. View transaction history
5. Go to "Reports & Analytics"
6. Generate reports

## Troubleshooting

### "Access denied for user 'root'@'localhost'"
- Your MySQL password is wrong
- Update it in main.py
- Try: `mysql -u root -p` to test your password first

### "Unknown database 'inventory_system'"
- The setup_database.sql wasn't run
- Run it manually: `mysql -u root -p < setup_database.sql`

### "ModuleNotFoundError: No module named 'mysql'"
- Dependencies not installed
- Run: `pip install -r requirements.txt`

### "No data available"
- The database is created but empty
- Check that setup_database.sql completed
- Login as ADMIN and add items manually

## Log Files

Check `logs/` folder to see:
- System startup messages
- User login attempts
- Database operations
- Error messages with timestamps

## Export Files

Generated reports are saved in:
```
exports/
├── low_stock_report_20251225_190000.csv
├── category_wise_report_20251225_190515.csv
└── ... (other exports)
```

## Sample Workflow

1. **Login as ADMIN**
   - Create categories (Office Supplies, Electronics)
   - Create suppliers (Global Supplies, Tech Corp)
   - Add items (Pens, Desks, Monitors)

2. **Logout & Login as OPERATOR**
   - Record Stock IN (received new inventory)
   - Record Stock OUT (used/issued items)
   - View transaction history

3. **Logout & Login as ADMIN again**
   - Generate reports
   - Export to CSV
   - Check exports/ folder

## Next Steps

- Read README.md for full documentation
- Check module-specific files for implementation details
- Review setup_database.sql for schema design
- Examine main.py to understand CLI flow
- Study SQL queries in reporting.py
