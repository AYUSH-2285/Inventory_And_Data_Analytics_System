-- ============================================
-- Inventory & Data Analytics System
-- Database Schema (MySQL)
-- ============================================

-- Create Database
CREATE DATABASE IF NOT EXISTS inventory_system;
USE inventory_system;

-- ============================================
-- 1. CATEGORIES TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_category_name (category_name)
) ENGINE=InnoDB;

-- ============================================
-- 2. SUPPLIERS TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_name VARCHAR(100) NOT NULL UNIQUE,
    contact_details VARCHAR(255),
    email VARCHAR(100),
    phone VARCHAR(20),
    city VARCHAR(50),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_supplier_name (supplier_name),
    INDEX idx_is_active (is_active)
) ENGINE=InnoDB;

-- ============================================
-- 3. ITEMS TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(150) NOT NULL,
    category_id INT NOT NULL,
    supplier_id INT NOT NULL,
    current_quantity INT NOT NULL DEFAULT 0,
    reorder_level INT NOT NULL DEFAULT 50,
    unit_price DECIMAL(10, 2) DEFAULT 0.00,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_items_category FOREIGN KEY (category_id) REFERENCES categories(category_id) ON DELETE RESTRICT,
    CONSTRAINT fk_items_supplier FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id) ON DELETE RESTRICT,
    CONSTRAINT chk_quantity_non_negative CHECK (current_quantity >= 0),
    CONSTRAINT chk_reorder_level_positive CHECK (reorder_level > 0),
    CONSTRAINT chk_unit_price_non_negative CHECK (unit_price >= 0),
    UNIQUE KEY unique_item_supplier (item_name, supplier_id),
    INDEX idx_item_name (item_name),
    INDEX idx_category_id (category_id),
    INDEX idx_supplier_id (supplier_id),
    INDEX idx_is_active (is_active)
) ENGINE=InnoDB;

-- ============================================
-- 4. STOCK TRANSACTIONS TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS stock_transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    item_id INT NOT NULL,
    transaction_type ENUM('IN', 'OUT') NOT NULL,
    quantity INT NOT NULL,
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    remarks VARCHAR(255),
    performed_by VARCHAR(50),
    CONSTRAINT fk_transaction_item FOREIGN KEY (item_id) REFERENCES items(item_id) ON DELETE CASCADE,
    CONSTRAINT chk_transaction_quantity_positive CHECK (quantity > 0),
    INDEX idx_item_id (item_id),
    INDEX idx_transaction_type (transaction_type),
    INDEX idx_transaction_date (transaction_date),
    INDEX idx_item_transaction_date (item_id, transaction_date)
) ENGINE=InnoDB;

-- ============================================
-- 5. USERS TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('ADMIN', 'OPERATOR') NOT NULL DEFAULT 'OPERATOR',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_role (role)
) ENGINE=InnoDB;

-- ============================================
-- VIEWS FOR ANALYTICS
-- ============================================

-- View 1: Low Stock Items
CREATE OR REPLACE VIEW vw_low_stock_items AS
SELECT 
    i.item_id,
    i.item_name,
    c.category_name,
    s.supplier_name,
    i.current_quantity,
    i.reorder_level,
    (i.reorder_level - i.current_quantity) AS stock_deficit,
    i.unit_price,
    (i.reorder_level - i.current_quantity) * i.unit_price AS estimated_cost_to_reorder
FROM items i
JOIN categories c ON i.category_id = c.category_id
JOIN suppliers s ON i.supplier_id = s.supplier_id
WHERE i.current_quantity <= i.reorder_level
    AND i.is_active = TRUE
ORDER BY i.current_quantity ASC;

-- View 2: Monthly Stock Usage
CREATE OR REPLACE VIEW vw_monthly_stock_usage AS
SELECT 
    DATE_FORMAT(st.transaction_date, '%Y-%m') AS month,
    i.item_name,
    c.category_name,
    SUM(CASE WHEN st.transaction_type = 'IN' THEN st.quantity ELSE 0 END) AS total_inflow,
    SUM(CASE WHEN st.transaction_type = 'OUT' THEN st.quantity ELSE 0 END) AS total_outflow,
    SUM(CASE WHEN st.transaction_type = 'OUT' THEN st.quantity ELSE 0 END) * i.unit_price AS usage_value
FROM stock_transactions st
JOIN items i ON st.item_id = i.item_id
JOIN categories c ON i.category_id = c.category_id
GROUP BY DATE_FORMAT(st.transaction_date, '%Y-%m'), i.item_id, i.item_name, c.category_name
ORDER BY month DESC, total_outflow DESC;

-- View 3: Category-wise Inventory
CREATE OR REPLACE VIEW vw_category_wise_inventory AS
SELECT 
    c.category_id,
    c.category_name,
    COUNT(i.item_id) AS total_items,
    SUM(i.current_quantity) AS total_quantity,
    SUM(i.current_quantity * i.unit_price) AS total_value,
    AVG(i.current_quantity) AS avg_quantity_per_item,
    MIN(i.current_quantity) AS min_quantity,
    MAX(i.current_quantity) AS max_quantity
FROM categories c
LEFT JOIN items i ON c.category_id = i.category_id AND i.is_active = TRUE
GROUP BY c.category_id, c.category_name
ORDER BY total_value DESC;

-- View 4: Supplier-wise Inventory
CREATE OR REPLACE VIEW vw_supplier_wise_inventory AS
SELECT 
    s.supplier_id,
    s.supplier_name,
    s.contact_details,
    s.phone,
    COUNT(i.item_id) AS total_items_supplied,
    SUM(i.current_quantity) AS total_quantity_in_stock,
    SUM(i.current_quantity * i.unit_price) AS total_stock_value,
    COUNT(CASE WHEN i.current_quantity <= i.reorder_level THEN 1 END) AS items_below_reorder_level
FROM suppliers s
LEFT JOIN items i ON s.supplier_id = i.supplier_id AND i.is_active = TRUE
WHERE s.is_active = TRUE
GROUP BY s.supplier_id, s.supplier_name, s.contact_details, s.phone
ORDER BY total_stock_value DESC;

-- View 5: Most Frequently Used Items
CREATE OR REPLACE VIEW vw_most_frequently_used_items AS
SELECT 
    i.item_id,
    i.item_name,
    c.category_name,
    s.supplier_name,
    COUNT(st.transaction_id) AS transaction_count,
    SUM(CASE WHEN st.transaction_type = 'OUT' THEN st.quantity ELSE 0 END) AS total_units_used,
    SUM(CASE WHEN st.transaction_type = 'OUT' THEN st.quantity ELSE 0 END) * i.unit_price AS usage_value,
    MAX(st.transaction_date) AS last_used_date
FROM items i
JOIN categories c ON i.category_id = c.category_id
JOIN suppliers s ON i.supplier_id = s.supplier_id
LEFT JOIN stock_transactions st ON i.item_id = st.item_id AND st.transaction_type = 'OUT'
WHERE i.is_active = TRUE
GROUP BY i.item_id, i.item_name, c.category_name, s.supplier_name
HAVING COUNT(st.transaction_id) > 0
ORDER BY total_units_used DESC;

-- ============================================
-- SUMMARY VIEW: Dashboard Overview
-- ============================================
CREATE OR REPLACE VIEW vw_inventory_dashboard AS
SELECT 
    (SELECT COUNT(*) FROM items WHERE is_active = TRUE) AS total_active_items,
    (SELECT SUM(current_quantity) FROM items WHERE is_active = TRUE) AS total_stock_quantity,
    (SELECT SUM(current_quantity * unit_price) FROM items WHERE is_active = TRUE) AS total_inventory_value,
    (SELECT COUNT(*) FROM items WHERE current_quantity <= reorder_level AND is_active = TRUE) AS items_below_reorder_level,
    (SELECT COUNT(*) FROM suppliers WHERE is_active = TRUE) AS active_suppliers,
    (SELECT COUNT(*) FROM categories) AS total_categories;

-- ============================================
-- CREATE INDEXES FOR PERFORMANCE
-- ============================================
-- Already created inline with tables for optimization

-- ============================================
-- SAMPLE DATA INSERT (Optional)
-- ============================================
-- Insert Categories
INSERT INTO categories (category_name, description) VALUES
('Office Supplies', 'Pens, papers, folders, etc.'),
('Furniture', 'Chairs, desks, cabinets'),
('Electronics', 'Computers, printers, monitors'),
('Cleaning Materials', 'Brooms, detergents, mops'),
('Safety Equipment', 'Helmets, gloves, vests');

-- Insert Suppliers
INSERT INTO suppliers (supplier_name, contact_details, email, phone, city) VALUES
('Global Supplies Ltd', 'Warehouse, Sector 5', 'contact@globalsupplies.com', '9876543210', 'Gurgaon'),
('Tech Solutions Inc', 'IT Building, MG Road', 'info@techsol.com', '9876543211', 'Bangalore'),
('Clean Care Services', 'Industrial Area', 'sales@cleancare.com', '9876543212', 'Delhi'),
('Furniture Plus', 'Furniture Mall', 'support@furnplus.com', '9876543213', 'Noida'),
('Safety First Corp', 'Factory Zone', 'enquiry@safetyfirst.com', '9876543214', 'Chennai');

-- Insert Items
INSERT INTO items (item_name, category_id, supplier_id, current_quantity, reorder_level, unit_price, is_active) VALUES
('Ballpoint Pen (Box of 50)', 1, 1, 150, 100, 250.00, TRUE),
('A4 Paper (500 sheets)', 1, 1, 200, 150, 300.00, TRUE),
('File Folder (Pack of 10)', 1, 1, 80, 50, 150.00, TRUE),
('Office Chair (Premium)', 2, 4, 25, 10, 5000.00, TRUE),
('Wooden Desk', 2, 4, 15, 5, 8000.00, TRUE),
('Dell Monitor 24"', 3, 2, 12, 5, 15000.00, TRUE),
('HP Printer LaserJet', 3, 2, 8, 3, 25000.00, TRUE),
('Broom (Industrial)', 4, 3, 45, 30, 200.00, TRUE),
('Cleaning Detergent (5L)', 4, 3, 120, 100, 500.00, TRUE),
('Safety Helmet', 5, 5, 60, 40, 800.00, TRUE),
('Work Gloves (Pair)', 5, 5, 200, 150, 150.00, TRUE);

-- Insert Users (Passwords hashed using standard hash)
-- Note: In production, use bcrypt or similar
INSERT INTO users (username, password_hash, role, is_active) VALUES
('admin01', 'admin123_hash', 'ADMIN', TRUE),
('operator01', 'operator123_hash', 'OPERATOR', TRUE),
('operator02', 'operator456_hash', 'OPERATOR', TRUE);

-- ============================================
-- FINAL VERIFICATION
-- ============================================
-- Verify table creation
SHOW TABLES;

-- Verify schema
DESCRIBE items;
DESCRIBE stock_transactions;
DESCRIBE users;

-- Verify views
SELECT * FROM vw_inventory_dashboard;
SELECT * FROM vw_low_stock_items;

COMMIT;
