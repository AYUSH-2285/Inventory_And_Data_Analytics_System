"""
Inventory Management Module
Handles CRUD operations for items, categories, and suppliers
"""

import logging
from database import DatabaseManager

logger = logging.getLogger(__name__)


class InventoryManager:
    """Manages inventory items, categories, and suppliers"""
    
    def __init__(self, db_manager, auth_manager):
        self.db_manager = db_manager
        self.auth_manager = auth_manager
    
    # ========== CATEGORY OPERATIONS ==========
    
    def add_category(self, category_name, description=""):
        """Add a new category"""
        if not self.auth_manager.is_admin():
            return False, "Only ADMIN can add categories"
        
        try:
            query = """
            INSERT INTO categories (category_name, description)
            VALUES (%s, %s)
            """
            result = self.db_manager.execute_update(query, (category_name, description))
            if result > 0:
                logger.info(f"Category '{category_name}' added successfully")
                return True, f"Category '{category_name}' added successfully"
            else:
                return False, "Failed to add category"
        except Exception as e:
            logger.error(f"Error adding category: {e}")
            return False, f"Error: {str(e)}"
    
    def get_all_categories(self):
        """Retrieve all categories"""
        try:
            query = "SELECT category_id, category_name, description FROM categories ORDER BY category_name"
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching categories: {e}")
            return []
    
    def delete_category(self, category_id):
        """Soft delete a category (set inactive)"""
        if not self.auth_manager.is_admin():
            return False, "Only ADMIN can delete categories"
        
        try:
            # Check if category is in use
            check_query = "SELECT COUNT(*) as count FROM items WHERE category_id = %s AND is_active = TRUE"
            result = self.db_manager.execute_query(check_query, (category_id,))
            
            if result[0]['count'] > 0:
                return False, f"Category has {result[0]['count']} active items. Cannot delete."
            
            query = "DELETE FROM categories WHERE category_id = %s"
            result = self.db_manager.execute_update(query, (category_id,))
            
            if result > 0:
                logger.info(f"Category {category_id} deleted")
                return True, "Category deleted successfully"
            return False, "Category not found"
        except Exception as e:
            logger.error(f"Error deleting category: {e}")
            return False, f"Error: {str(e)}"
    
    # ========== SUPPLIER OPERATIONS ==========
    
    def add_supplier(self, supplier_name, contact_details, email="", phone="", city=""):
        """Add a new supplier"""
        if not self.auth_manager.is_admin():
            return False, "Only ADMIN can add suppliers"
        
        try:
            query = """
            INSERT INTO suppliers (supplier_name, contact_details, email, phone, city, is_active)
            VALUES (%s, %s, %s, %s, %s, TRUE)
            """
            result = self.db_manager.execute_update(
                query,
                (supplier_name, contact_details, email, phone, city)
            )
            if result > 0:
                logger.info(f"Supplier '{supplier_name}' added successfully")
                return True, f"Supplier '{supplier_name}' added successfully"
            else:
                return False, "Failed to add supplier"
        except Exception as e:
            logger.error(f"Error adding supplier: {e}")
            return False, f"Error: {str(e)}"
    
    def get_all_suppliers(self):
        """Retrieve all active suppliers"""
        try:
            query = """
            SELECT supplier_id, supplier_name, contact_details, email, phone, city
            FROM suppliers
            WHERE is_active = TRUE
            ORDER BY supplier_name
            """
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching suppliers: {e}")
            return []
    
    def delete_supplier(self, supplier_id):
        """Soft delete a supplier (mark inactive)"""
        if not self.auth_manager.is_admin():
            return False, "Only ADMIN can delete suppliers"
        
        try:
            check_query = "SELECT COUNT(*) as count FROM items WHERE supplier_id = %s AND is_active = TRUE"
            result = self.db_manager.execute_query(check_query, (supplier_id,))
            
            if result[0]['count'] > 0:
                return False, f"Supplier has {result[0]['count']} active items. Cannot delete."
            
            query = "UPDATE suppliers SET is_active = FALSE WHERE supplier_id = %s"
            result = self.db_manager.execute_update(query, (supplier_id,))
            
            if result > 0:
                logger.info(f"Supplier {supplier_id} marked inactive")
                return True, "Supplier deleted successfully"
            return False, "Supplier not found"
        except Exception as e:
            logger.error(f"Error deleting supplier: {e}")
            return False, f"Error: {str(e)}"
    
    # ========== ITEM OPERATIONS ==========
    
    def add_item(self, item_name, category_id, supplier_id, current_quantity, reorder_level, unit_price):
        """Add a new inventory item"""
        if not self.auth_manager.is_admin():
            return False, "Only ADMIN can add items"
        
        try:
            # Validate inputs
            if current_quantity < 0 or reorder_level <= 0 or unit_price < 0:
                return False, "Invalid quantity/price values"
            
            query = """
            INSERT INTO items (item_name, category_id, supplier_id, current_quantity, reorder_level, unit_price, is_active)
            VALUES (%s, %s, %s, %s, %s, %s, TRUE)
            """
            result = self.db_manager.execute_update(
                query,
                (item_name, category_id, supplier_id, current_quantity, reorder_level, unit_price)
            )
            
            if result > 0:
                logger.info(f"Item '{item_name}' added successfully")
                return True, f"Item '{item_name}' added with quantity {current_quantity}"
            else:
                return False, "Failed to add item"
        except Exception as e:
            logger.error(f"Error adding item: {e}")
            return False, f"Error: {str(e)}"
    
    def get_all_items(self):
        """Retrieve all active items with category and supplier details"""
        try:
            query = """
            SELECT 
                i.item_id,
                i.item_name,
                c.category_name,
                s.supplier_name,
                i.current_quantity,
                i.reorder_level,
                i.unit_price,
                (i.current_quantity * i.unit_price) as total_value
            FROM items i
            JOIN categories c ON i.category_id = c.category_id
            JOIN suppliers s ON i.supplier_id = s.supplier_id
            WHERE i.is_active = TRUE
            ORDER BY i.item_name
            """
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching items: {e}")
            return []
    
    def get_item_by_id(self, item_id):
        """Get item details by ID"""
        try:
            query = """
            SELECT 
                i.item_id,
                i.item_name,
                i.category_id,
                i.supplier_id,
                c.category_name,
                s.supplier_name,
                i.current_quantity,
                i.reorder_level,
                i.unit_price,
                i.is_active
            FROM items i
            JOIN categories c ON i.category_id = c.category_id
            JOIN suppliers s ON i.supplier_id = s.supplier_id
            WHERE i.item_id = %s AND i.is_active = TRUE
            """
            result = self.db_manager.execute_query(query, (item_id,))
            return result[0] if result else None
        except Exception as e:
            logger.error(f"Error fetching item: {e}")
            return None
    
    def update_item(self, item_id, item_name=None, category_id=None, supplier_id=None, 
                   reorder_level=None, unit_price=None):
        """Update item details (ADMIN only)"""
        if not self.auth_manager.is_admin():
            return False, "Only ADMIN can update items"
        
        try:
            # Build dynamic update query
            updates = []
            params = []
            
            if item_name is not None:
                updates.append("item_name = %s")
                params.append(item_name)
            if category_id is not None:
                updates.append("category_id = %s")
                params.append(category_id)
            if supplier_id is not None:
                updates.append("supplier_id = %s")
                params.append(supplier_id)
            if reorder_level is not None:
                updates.append("reorder_level = %s")
                params.append(reorder_level)
            if unit_price is not None:
                updates.append("unit_price = %s")
                params.append(unit_price)
            
            if not updates:
                return False, "No updates specified"
            
            params.append(item_id)
            query = f"UPDATE items SET {', '.join(updates)} WHERE item_id = %s"
            result = self.db_manager.execute_update(query, tuple(params))
            
            if result > 0:
                logger.info(f"Item {item_id} updated successfully")
                return True, "Item updated successfully"
            return False, "Item not found"
        except Exception as e:
            logger.error(f"Error updating item: {e}")
            return False, f"Error: {str(e)}"
    
    def delete_item(self, item_id):
        """Soft delete an item (mark inactive)"""
        if not self.auth_manager.is_admin():
            return False, "Only ADMIN can delete items"
        
        try:
            query = "UPDATE items SET is_active = FALSE WHERE item_id = %s"
            result = self.db_manager.execute_update(query, (item_id,))
            
            if result > 0:
                logger.info(f"Item {item_id} marked inactive")
                return True, "Item deleted successfully"
            return False, "Item not found"
        except Exception as e:
            logger.error(f"Error deleting item: {e}")
            return False, f"Error: {str(e)}"
