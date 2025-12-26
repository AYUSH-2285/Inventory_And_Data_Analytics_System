"""
Inventory & Data Analytics System
Main CLI Application
"""

import sys
import logging
from database import DatabaseManager
from auth import AuthManager
from inventory_manager import InventoryManager
from stock_transaction import StockTransactionManager
from reporting import ReportingManager
from export_manager import ExportManager

# Get logger
logger = logging.getLogger(__name__)


class InventorySystem:
    """Main application controller"""
    
    def __init__(self):
        # Initialize components
        self.db_manager = DatabaseManager(
            host='localhost',
            user='root',
            password='',  # Update with your MySQL password
            database='inventory_system'
        )
        
        if not self.db_manager.connect():
            print("✗ Failed to connect to database. Exiting.")
            sys.exit(1)
        
        self.auth_manager = AuthManager(self.db_manager)
        self.inventory_manager = InventoryManager(self.db_manager, self.auth_manager)
        self.transaction_manager = StockTransactionManager(self.db_manager, self.auth_manager)
        self.reporting_manager = ReportingManager(self.db_manager)
        self.export_manager = ExportManager()
        
        logger.info("="*60)
        logger.info("INVENTORY & DATA ANALYTICS SYSTEM - STARTED")
        logger.info("="*60)
    
    def print_header(self, title):
        """Print section header"""
        print("\n" + "="*60)
        print(f"  {title}".center(60))
        print("="*60 + "\n")
    
    def print_table(self, data, title=""):
        """Print data in table format"""
        if not data:
            print("No data available.")
            return
        
        if title:
            print(f"\n{title}")
            print("-" * 120)
        
        # Get column widths
        if isinstance(data, list) and len(data) > 0:
            if isinstance(data[0], dict):
                headers = list(data[0].keys())
                
                # Print headers
                header_str = " | ".join(f"{h:<20}" for h in headers)
                print(header_str)
                print("-" * len(header_str))
                
                # Print rows
                for row in data:
                    row_str = " | ".join(f"{str(row.get(h, '')):<20}" for h in headers)
                    print(row_str)
    
    # ========== AUTHENTICATION MENU ==========
    
    def auth_menu(self):
        """Handle authentication"""
        while not self.auth_manager.is_logged_in():
            self.print_header("INVENTORY SYSTEM - LOGIN")
            print("1. Login")
            print("2. Exit")
            
            choice = input("Enter choice: ").strip()
            
            if choice == '1':
                username = input("Username: ").strip()
                password = input("Password: ").strip()
                success, message = self.auth_manager.login(username, password)
                print(f"\n{'✓' if success else '✗'} {message}")
            elif choice == '2':
                print("Exiting...")
                self.db_manager.close()
                sys.exit(0)
            else:
                print("Invalid choice. Please try again.")
    
    # ========== INVENTORY MANAGEMENT MENU ==========
    
    def inventory_menu(self):
        """Inventory management submenu"""
        while True:
            self.print_header("INVENTORY MANAGEMENT")
            print("1. Add Category")
            print("2. View All Categories")
            print("3. Delete Category")
            print("4. Add Supplier")
            print("5. View All Suppliers")
            print("6. Delete Supplier")
            print("7. Add Item")
            print("8. View All Items")
            print("9. Update Item")
            print("10. Delete Item")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ").strip()
            
            if choice == '1':
                if not self.auth_manager.is_admin():
                    print("✗ Only ADMIN can add categories")
                    continue
                name = input("Category Name: ").strip()
                desc = input("Description: ").strip()
                success, msg = self.inventory_manager.add_category(name, desc)
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '2':
                categories = self.inventory_manager.get_all_categories()
                self.print_table(categories, "ALL CATEGORIES")
            
            elif choice == '3':
                if not self.auth_manager.is_admin():
                    print("✗ Only ADMIN can delete categories")
                    continue
                cat_id = input("Category ID: ").strip()
                success, msg = self.inventory_manager.delete_category(int(cat_id))
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '4':
                if not self.auth_manager.is_admin():
                    print("✗ Only ADMIN can add suppliers")
                    continue
                name = input("Supplier Name: ").strip()
                contact = input("Contact Details: ").strip()
                email = input("Email: ").strip()
                phone = input("Phone: ").strip()
                city = input("City: ").strip()
                success, msg = self.inventory_manager.add_supplier(name, contact, email, phone, city)
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '5':
                suppliers = self.inventory_manager.get_all_suppliers()
                self.print_table(suppliers, "ALL SUPPLIERS")
            
            elif choice == '6':
                if not self.auth_manager.is_admin():
                    print("✗ Only ADMIN can delete suppliers")
                    continue
                sup_id = input("Supplier ID: ").strip()
                success, msg = self.inventory_manager.delete_supplier(int(sup_id))
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '7':
                if not self.auth_manager.is_admin():
                    print("✗ Only ADMIN can add items")
                    continue
                name = input("Item Name: ").strip()
                cat_id = int(input("Category ID: ").strip())
                sup_id = int(input("Supplier ID: ").strip())
                qty = int(input("Initial Quantity: ").strip())
                reorder = int(input("Reorder Level: ").strip())
                price = float(input("Unit Price: ").strip())
                success, msg = self.inventory_manager.add_item(name, cat_id, sup_id, qty, reorder, price)
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '8':
                items = self.inventory_manager.get_all_items()
                self.print_table(items, "ALL ITEMS")
            
            elif choice == '9':
                if not self.auth_manager.is_admin():
                    print("✗ Only ADMIN can update items")
                    continue
                item_id = int(input("Item ID: ").strip())
                name = input("New Item Name (press Enter to skip): ").strip()
                reorder = input("New Reorder Level (press Enter to skip): ").strip()
                price = input("New Unit Price (press Enter to skip): ").strip()
                
                success, msg = self.inventory_manager.update_item(
                    item_id,
                    item_name=name if name else None,
                    reorder_level=int(reorder) if reorder else None,
                    unit_price=float(price) if price else None
                )
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '10':
                if not self.auth_manager.is_admin():
                    print("✗ Only ADMIN can delete items")
                    continue
                item_id = int(input("Item ID: ").strip())
                success, msg = self.inventory_manager.delete_item(item_id)
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '0':
                break
            
            else:
                print("Invalid choice. Please try again.")
    
    # ========== STOCK TRANSACTION MENU ==========
    
    def transaction_menu(self):
        """Stock transaction submenu"""
        while True:
            self.print_header("STOCK TRANSACTIONS")
            print("1. Record Stock IN")
            print("2. Record Stock OUT")
            print("3. View Transaction History")
            print("4. View Monthly Summary")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ").strip()
            
            if choice == '1':
                item_id = int(input("Item ID: ").strip())
                qty = int(input("Quantity: ").strip())
                remarks = input("Remarks (optional): ").strip()
                success, msg = self.transaction_manager.record_stock_in(item_id, qty, remarks)
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '2':
                item_id = int(input("Item ID: ").strip())
                qty = int(input("Quantity: ").strip())
                remarks = input("Remarks (optional): ").strip()
                success, msg = self.transaction_manager.record_stock_out(item_id, qty, remarks)
                print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '3':
                history = self.transaction_manager.get_transaction_history()
                self.print_table(history, "TRANSACTION HISTORY (Last 50)")
            
            elif choice == '4':
                summary = self.transaction_manager.get_monthly_summary()
                self.print_table(summary, "MONTHLY SUMMARY")
            
            elif choice == '0':
                break
            
            else:
                print("Invalid choice. Please try again.")
    
    # ========== REPORTING MENU ==========
    
    def reporting_menu(self):
        """Analytics and reporting submenu"""
        while True:
            self.print_header("REPORTS & ANALYTICS")
            
            dashboard = self.reporting_manager.get_dashboard_overview()
            if dashboard:
                print("\n📊 DASHBOARD OVERVIEW")
                print(f"   Total Active Items: {dashboard['total_active_items']}")
                print(f"   Total Stock Quantity: {dashboard['total_stock_quantity']}")
                print(f"   Total Inventory Value: ${dashboard['total_inventory_value']:,.2f}")
                print(f"   Items Below Reorder Level: {dashboard['items_below_reorder_level']}")
                print(f"   Active Suppliers: {dashboard['active_suppliers']}")
                print(f"   Total Categories: {dashboard['total_categories']}")
            
            print("\n\nSelect Report to View:")
            print("1. Low Stock Items")
            print("2. Category-wise Inventory")
            print("3. Supplier-wise Inventory")
            print("4. Most Frequently Used Items")
            print("5. Monthly Stock Usage")
            print("6. Inventory Value by Category")
            print("7. Stock Movement Summary (Last 30 days)")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ").strip()
            
            if choice == '1':
                report = self.reporting_manager.get_low_stock_items()
                self.print_table(report, "LOW STOCK ITEMS REPORT")
                if report:
                    success, msg = self.export_manager.export_low_stock_report(report)
                    print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '2':
                report = self.reporting_manager.get_category_wise_inventory()
                self.print_table(report, "CATEGORY-WISE INVENTORY REPORT")
                if report:
                    success, msg = self.export_manager.export_category_wise_report(report)
                    print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '3':
                report = self.reporting_manager.get_supplier_wise_inventory()
                self.print_table(report, "SUPPLIER-WISE INVENTORY REPORT")
                if report:
                    success, msg = self.export_manager.export_supplier_wise_report(report)
                    print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '4':
                report = self.reporting_manager.get_most_frequently_used_items()
                self.print_table(report, "MOST FREQUENTLY USED ITEMS")
                if report:
                    success, msg = self.export_manager.export_most_used_items_report(report)
                    print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '5':
                report = self.reporting_manager.get_monthly_stock_usage()
                self.print_table(report, "MONTHLY STOCK USAGE REPORT")
                if report:
                    success, msg = self.export_manager.export_monthly_usage_report(report)
                    print(f"\n{'✓' if success else '✗'} {msg}")
            
            elif choice == '6':
                report = self.reporting_manager.get_inventory_value_by_category()
                self.print_table(report, "INVENTORY VALUE BY CATEGORY")
            
            elif choice == '7':
                report = self.reporting_manager.get_stock_movement_summary(30)
                self.print_table(report, "STOCK MOVEMENT SUMMARY (Last 30 Days)")
            
            elif choice == '0':
                break
            
            else:
                print("Invalid choice. Please try again.")
    
    # ========== MAIN MENU ==========
    
    def main_menu(self):
        """Main application menu"""
        while True:
            user_info = self.auth_manager.get_current_user_info()
            self.print_header(f"MAIN MENU - User: {user_info['username']} ({user_info['role']})")
            
            print("1. Inventory Management")
            print("2. Stock Transactions")
            print("3. Reports & Analytics")
            print("4. Logout")
            print("5. Exit System")
            
            choice = input("Enter choice: ").strip()
            
            if choice == '1':
                self.inventory_menu()
            elif choice == '2':
                self.transaction_menu()
            elif choice == '3':
                self.reporting_menu()
            elif choice == '4':
                success, msg = self.auth_manager.logout()
                print(f"\n{'✓' if success else '✗'} {msg}")
                return  # Go back to login
            elif choice == '5':
                print("Exiting system...")
                self.db_manager.close()
                logger.info("INVENTORY SYSTEM - STOPPED")
                sys.exit(0)
            else:
                print("Invalid choice. Please try again.")
    
    def run(self):
        """Start the application"""
        try:
            while True:
                self.auth_menu()
                self.main_menu()
        except KeyboardInterrupt:
            print("\n\nSystem interrupted by user.")
            self.db_manager.close()
            logger.info("INVENTORY SYSTEM - INTERRUPTED BY USER")
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            print(f"An error occurred: {e}")
            self.db_manager.close()
            sys.exit(1)


if __name__ == "__main__":
    app = InventorySystem()
    app.run()
