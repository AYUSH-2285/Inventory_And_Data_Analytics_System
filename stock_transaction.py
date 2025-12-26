"""
Stock Transaction Module
Handles stock IN/OUT transactions with automatic quantity updates
"""

import logging
from datetime import datetime
from database import DatabaseManager

logger = logging.getLogger(__name__)


class StockTransactionManager:
    """Manages stock transactions and inventory updates"""
    
    def __init__(self, db_manager, auth_manager):
        self.db_manager = db_manager
        self.auth_manager = auth_manager
    
    def record_stock_in(self, item_id, quantity, remarks=""):
        """Record stock IN (purchase/receive)"""
        if not self.auth_manager.check_permission('OPERATOR'):
            return False, "Insufficient permissions"
        
        try:
            # Validate input
            if quantity <= 0:
                return False, "Quantity must be greater than 0"
            
            # Start transaction
            username = self.auth_manager.current_user
            
            # Record transaction
            trans_query = """
            INSERT INTO stock_transactions 
            (item_id, transaction_type, quantity, remarks, performed_by)
            VALUES (%s, 'IN', %s, %s, %s)
            """
            trans_result = self.db_manager.execute_update(
                trans_query,
                (item_id, quantity, remarks, username)
            )
            
            if trans_result <= 0:
                return False, "Failed to record transaction"
            
            # Update item quantity
            update_query = """
            UPDATE items 
            SET current_quantity = current_quantity + %s 
            WHERE item_id = %s AND is_active = TRUE
            """
            update_result = self.db_manager.execute_update(
                update_query,
                (quantity, item_id)
            )
            
            if update_result > 0:
                logger.info(f"Stock IN: Item {item_id} increased by {quantity} (performed by {username})")
                return True, f"Stock IN recorded: +{quantity} units"
            else:
                return False, "Item not found or inactive"
        
        except Exception as e:
            logger.error(f"Error recording stock IN: {e}")
            return False, f"Error: {str(e)}"
    
    def record_stock_out(self, item_id, quantity, remarks=""):
        """Record stock OUT (issue/consume)"""
        if not self.auth_manager.check_permission('OPERATOR'):
            return False, "Insufficient permissions"
        
        try:
            # Validate input
            if quantity <= 0:
                return False, "Quantity must be greater than 0"
            
            # Get current quantity
            check_query = """
            SELECT current_quantity 
            FROM items 
            WHERE item_id = %s AND is_active = TRUE
            """
            result = self.db_manager.execute_query(check_query, (item_id,))
            
            if not result:
                return False, "Item not found or inactive"
            
            current_qty = result[0]['current_quantity']
            
            if current_qty < quantity:
                return False, f"Insufficient stock! Available: {current_qty}, Required: {quantity}"
            
            username = self.auth_manager.current_user
            
            # Record transaction
            trans_query = """
            INSERT INTO stock_transactions 
            (item_id, transaction_type, quantity, remarks, performed_by)
            VALUES (%s, 'OUT', %s, %s, %s)
            """
            trans_result = self.db_manager.execute_update(
                trans_query,
                (item_id, quantity, remarks, username)
            )
            
            if trans_result <= 0:
                return False, "Failed to record transaction"
            
            # Update item quantity
            update_query = """
            UPDATE items 
            SET current_quantity = current_quantity - %s 
            WHERE item_id = %s
            """
            update_result = self.db_manager.execute_update(
                update_query,
                (quantity, item_id)
            )
            
            if update_result > 0:
                new_qty = current_qty - quantity
                logger.info(f"Stock OUT: Item {item_id} decreased by {quantity} (performed by {username}), new qty: {new_qty}")
                return True, f"Stock OUT recorded: -{quantity} units (Remaining: {new_qty})"
            else:
                return False, "Failed to update item quantity"
        
        except Exception as e:
            logger.error(f"Error recording stock OUT: {e}")
            return False, f"Error: {str(e)}"
    
    def get_transaction_history(self, item_id=None, limit=50):
        """Retrieve transaction history"""
        try:
            if item_id:
                query = """
                SELECT 
                    st.transaction_id,
                    i.item_name,
                    st.transaction_type,
                    st.quantity,
                    st.transaction_date,
                    st.remarks,
                    st.performed_by
                FROM stock_transactions st
                JOIN items i ON st.item_id = i.item_id
                WHERE st.item_id = %s
                ORDER BY st.transaction_date DESC
                LIMIT %s
                """
                result = self.db_manager.execute_query(query, (item_id, limit))
            else:
                query = """
                SELECT 
                    st.transaction_id,
                    i.item_name,
                    st.transaction_type,
                    st.quantity,
                    st.transaction_date,
                    st.remarks,
                    st.performed_by
                FROM stock_transactions st
                JOIN items i ON st.item_id = i.item_id
                ORDER BY st.transaction_date DESC
                LIMIT %s
                """
                result = self.db_manager.execute_query(query, (limit,))
            
            return result if result else []
        
        except Exception as e:
            logger.error(f"Error fetching transaction history: {e}")
            return []
    
    def get_monthly_summary(self):
        """Get monthly stock usage summary"""
        try:
            query = """
            SELECT * FROM vw_monthly_stock_usage
            """
            result = self.db_manager.execute_query(query)
            return result if result else []
        except Exception as e:
            logger.error(f"Error fetching monthly summary: {e}")
            return []
