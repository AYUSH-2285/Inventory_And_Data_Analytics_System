"""
Analytics & Reporting Module
Generates SQL-based analytical reports using database views
"""

import logging
from database import DatabaseManager

logger = logging.getLogger(__name__)


class ReportingManager:
    """Generates analytical reports from database views"""
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
    
    def get_dashboard_overview(self):
        """Get inventory dashboard overview (KPIs)"""
        try:
            query = "SELECT * FROM vw_inventory_dashboard"
            result = self.db_manager.execute_query(query)
            return result[0] if result else None
        except Exception as e:
            logger.error(f"Error fetching dashboard: {e}")
            return None
    
    def get_low_stock_items(self):
        """Get items below reorder level"""
        try:
            query = "SELECT * FROM vw_low_stock_items"
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching low stock items: {e}")
            return []
    
    def get_monthly_stock_usage(self):
        """Get monthly stock usage by item and category"""
        try:
            query = "SELECT * FROM vw_monthly_stock_usage"
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching monthly usage: {e}")
            return []
    
    def get_category_wise_inventory(self):
        """Get inventory summary by category"""
        try:
            query = "SELECT * FROM vw_category_wise_inventory"
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching category inventory: {e}")
            return []
    
    def get_supplier_wise_inventory(self):
        """Get inventory summary by supplier"""
        try:
            query = "SELECT * FROM vw_supplier_wise_inventory"
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching supplier inventory: {e}")
            return []
    
    def get_most_frequently_used_items(self):
        """Get most frequently used items by transaction count"""
        try:
            query = "SELECT * FROM vw_most_frequently_used_items"
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching most used items: {e}")
            return []
    
    def get_custom_category_summary(self, category_id):
        """Get detailed summary for a specific category"""
        try:
            query = """
            SELECT 
                c.category_name,
                COUNT(i.item_id) as total_items,
                SUM(i.current_quantity) as total_quantity,
                SUM(i.current_quantity * i.unit_price) as total_value,
                COUNT(CASE WHEN i.current_quantity <= i.reorder_level THEN 1 END) as items_low_stock
            FROM categories c
            LEFT JOIN items i ON c.category_id = i.category_id AND i.is_active = TRUE
            WHERE c.category_id = %s
            GROUP BY c.category_id, c.category_name
            """
            result = self.db_manager.execute_query(query, (category_id,))
            return result[0] if result else None
        except Exception as e:
            logger.error(f"Error fetching category summary: {e}")
            return None
    
    def get_custom_supplier_summary(self, supplier_id):
        """Get detailed summary for a specific supplier"""
        try:
            query = """
            SELECT 
                s.supplier_name,
                s.contact_details,
                s.phone,
                COUNT(i.item_id) as total_items_supplied,
                SUM(i.current_quantity) as total_quantity,
                SUM(i.current_quantity * i.unit_price) as total_stock_value
            FROM suppliers s
            LEFT JOIN items i ON s.supplier_id = i.supplier_id AND i.is_active = TRUE
            WHERE s.supplier_id = %s
            GROUP BY s.supplier_id, s.supplier_name, s.contact_details, s.phone
            """
            result = self.db_manager.execute_query(query, (supplier_id,))
            return result[0] if result else None
        except Exception as e:
            logger.error(f"Error fetching supplier summary: {e}")
            return None
    
    def get_inventory_value_by_category(self):
        """Get total inventory value grouped by category"""
        try:
            query = """
            SELECT 
                c.category_name,
                COUNT(i.item_id) as item_count,
                SUM(i.current_quantity) as total_units,
                SUM(i.current_quantity * i.unit_price) as category_value,
                ROUND(SUM(i.current_quantity * i.unit_price) / 
                    (SELECT SUM(current_quantity * unit_price) FROM items WHERE is_active = TRUE) * 100, 2) as percentage_of_total
            FROM categories c
            LEFT JOIN items i ON c.category_id = i.category_id AND i.is_active = TRUE
            GROUP BY c.category_id, c.category_name
            ORDER BY category_value DESC
            """
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching inventory value by category: {e}")
            return []
    
    def get_stock_movement_summary(self, days=30):
        """Get stock movement summary for last N days"""
        try:
            query = """
            SELECT 
                DATE(st.transaction_date) as transaction_day,
                st.transaction_type,
                COUNT(st.transaction_id) as transaction_count,
                SUM(st.quantity) as total_quantity
            FROM stock_transactions st
            WHERE st.transaction_date >= DATE_SUB(NOW(), INTERVAL %s DAY)
            GROUP BY DATE(st.transaction_date), st.transaction_type
            ORDER BY transaction_day DESC, st.transaction_type
            """
            result = self.db_manager.execute_query(query, (days,))
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching stock movement summary: {e}")
            return []
