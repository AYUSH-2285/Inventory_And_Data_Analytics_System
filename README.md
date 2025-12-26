# Inventory & Data Analytics System

A production-ready government-style inventory management system built with Python and MySQL. Designed for BCA students and entry-level government/private IT roles.

## 📋 Project Overview

This system manages:
- ✅ **Inventory Records** - Items, categories, suppliers
- ✅ **Stock Transactions** - IN/OUT history tracking
- ✅ **Analytical Reports** - SQL-driven insights
- ✅ **Role-Based Access** - ADMIN & OPERATOR roles
- ✅ **CSV Exports** - Reports with timestamps

## 🏗️ Architecture

```
User (CLI)
   ↓
Python Application (main.py)
   ↓
Module Layer (auth.py, inventory_manager.py, etc.)
   ↓
Database Manager (database.py)
   ↓
MySQL Database
```

## 📦 Project Structure

```
inventory_system/
├── main.py                    # CLI Application
├── database.py               # Database connection manager
├── auth.py                   # Authentication & roles
├── inventory_manager.py      # CRUD operations
├── stock_transaction.py      # Transaction handling
├── reporting.py              # Analytics & reports
├── export_manager.py         # CSV export
├── setup_database.sql        # Database schema
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── logs/                     # Application logs
└── exports/                  # CSV exports
```

## 🛠️ Technology Stack

| Layer | Technology |
|-------|------------|
| **Language** | Python 3.8+ |
| **Database** | MySQL 8.0+ |
| **Interface** | Command-line (CLI) |
| **Drivers** | mysql-connector-python |
| **Concepts** | OOP, DBMS, SQL, Transactions |

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- MySQL Server 8.0 or higher
- pip (Python package manager)

### 2. Clone/Download Project
```bash
cd inventory_system
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Database
```bash
# Open MySQL terminal
mysql -u root -p

# Run setup script
source setup_database.sql;
```

Or if using command line directly:
```bash
mysql -u root -p inventory_system < setup_database.sql
```

### 5. Configure Database Credentials
Edit `main.py` and update:
```python
self.db_manager = DatabaseManager(
    host='localhost',
    user='root',
    password='YOUR_PASSWORD',  # Change this
    database='inventory_system'
)
```

### 6. Run Application
```bash
python main.py
```

## 📝 Default Users

| Username | Password | Role |
|----------|----------|------|
| admin01 | admin123_hash | ADMIN |
| operator01 | operator123_hash | OPERATOR |
| operator02 | operator456_hash | OPERATOR |

## 🎯 Core Features

### Module 1: Authentication & Roles
- **ADMIN**: Full access (add/edit/delete everything)
- **OPERATOR**: Limited access (record transactions only)

### Module 2: Inventory Management
- Add/Edit/Delete categories
- Add/Edit/Delete suppliers
- Add/Edit/Delete items
- View all items with details

### Module 3: Stock Transactions
- Record stock IN (purchases)
- Record stock OUT (consumption)
- Automatic quantity updates
- Transaction history

### Module 4: Analytics & Reporting
- **Low Stock Items** - Items below reorder level
- **Category-wise Inventory** - Summary by category
- **Supplier-wise Inventory** - Summary by supplier
- **Most Frequently Used Items** - Usage patterns
- **Monthly Stock Usage** - Trend analysis
- **Dashboard Overview** - KPIs at a glance
- **Stock Movement Summary** - 30-day tracking

### Module 5: Export Reports
- Export all reports to CSV
- Timestamped filenames
- Formatted headers with metadata

## 📊 Database Schema

### Tables (5)
1. **categories** - Product categories
2. **suppliers** - Supplier information
3. **items** - Inventory items
4. **stock_transactions** - IN/OUT history
5. **users** - System users

### Views (6)
1. `vw_low_stock_items` - Items needing reorder
2. `vw_monthly_stock_usage` - Monthly trends
3. `vw_category_wise_inventory` - Category summary
4. `vw_supplier_wise_inventory` - Supplier summary
5. `vw_most_frequently_used_items` - Usage patterns
6. `vw_inventory_dashboard` - KPI overview

## 🔐 Security Features

- Role-based access control
- Password hashing (SHA256)
- Session management
- Input validation
- Transaction consistency
- Audit logging (file + console)

## 📈 SQL Concepts Used

✅ Primary & Foreign Keys
✅ Normalization (3NF)
✅ Constraints (NOT NULL, CHECK, UNIQUE)
✅ Indexes (performance optimization)
✅ Views (complex queries)
✅ JOINs (INNER, LEFT)
✅ GROUP BY & HAVING
✅ Aggregate Functions (SUM, COUNT, AVG)
✅ Subqueries
✅ Transactions & Rollback

## 🧪 Testing

### Manual Test Cases

**Add Item Flow:**
1. Login as ADMIN
2. Add category "Office Supplies"
3. Add supplier "Global Supplies"
4. Add item "Ballpoint Pen" with reorder level 50
5. Check item appears in inventory

**Stock Transaction Flow:**
1. Login as OPERATOR
2. Record Stock IN: +100 units
3. View item quantity (should be 100)
4. Record Stock OUT: -20 units
5. View transaction history

**Report Generation:**
1. View all reports
2. Export each report to CSV
3. Check `exports/` folder for files

## 📋 Error Handling

The system handles:
- ✅ Negative stock prevention
- ✅ Duplicate entry prevention
- ✅ Invalid user input
- ✅ Missing referenced items
- ✅ Database connection failures
- ✅ File system errors

## 📝 Logging

Logs are stored in:
- **File**: `logs/inventory_system_YYYYMMDD.log`
- **Console**: Real-time output

## 🚀 Future Extensions (Optional)

- [ ] Web interface (Flask)
- [ ] User activity audit trail
- [ ] PDF report export
- [ ] Email notifications for low stock
- [ ] Barcode scanning
- [ ] Multi-warehouse support

## 💼 Resume & Interview Value

This project demonstrates:
- **DBMS Proficiency**: Schema design, normalization, indexing
- **SQL Mastery**: Complex queries, views, transactions
- **Python Skills**: OOP, modules, error handling
- **Software Engineering**: MVC pattern, modularity, logging
- **Real-world thinking**: Error handling, validation, permissions

**Suitable for:**
- Government IT roles (SSC, NIC, Bank SO)
- Data Analyst internships
- MIS Executive positions
- Backend developer trainee roles
- BCA final-year capstone projects

## 📚 Key Learning Outcomes

After completing this project, you'll understand:
1. How real inventory systems work
2. Proper database design for business needs
3. Transaction consistency and ACID properties
4. Role-based access control implementation
5. Reporting and analytics SQL patterns
6. Python application architecture
7. Production-ready error handling
8. Audit logging and compliance

## 🐛 Troubleshooting

### "Database connection failed"
- Check MySQL is running: `mysql -u root -p`
- Verify credentials in main.py
- Ensure database `inventory_system` exists

### "Table doesn't exist"
- Run `setup_database.sql` again
- Check for errors during schema creation

### "Permission denied"
- Ensure your user has required role
- ADMIN-only operations: categories, suppliers, items
- OPERATOR-only: stock transactions

## 📞 Support

For issues, check:
1. `logs/` folder for detailed error messages
2. MySQL query logs for database issues
3. Terminal output for permission errors

## 📄 License

This project is for educational purposes. Suitable for college assignments and portfolio building.

## 👨‍💻 Author Notes

Built as a production-ready system for:
- Government office inventory management
- Warehouse stock tracking
- PSU/Enterprise inventory needs
- Educational project for final-year students

---

**Version**: 1.0
**Last Updated**: December 2025
**Status**: Production Ready
