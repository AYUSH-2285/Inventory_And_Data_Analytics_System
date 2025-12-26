"""
Authentication & Authorization Module
Handles user login, role management, and session
"""

import hashlib
import logging
from database import DatabaseManager

logger = logging.getLogger(__name__)


class AuthManager:
    """Manages user authentication and authorization"""
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
        self.current_user = None
        self.current_role = None
        self.session_active = False
    
    @staticmethod
    def hash_password(password):
        """Hash password using SHA256 (simple implementation)"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def login(self, username, password):
        """Authenticate user and start session"""
        try:
            query = "SELECT user_id, username, role, is_active FROM users WHERE username = %s"
            result = self.db_manager.execute_query(query, (username,))
            
            if not result:
                logger.warning(f"Login failed: User '{username}' not found")
                return False, "User not found"
            
            user = result[0]
            
            if not user['is_active']:
                logger.warning(f"Login failed: User '{username}' is inactive")
                return False, "User account is inactive"
            
            # In production, compare hashed passwords
            # For now, we'll accept any password (demo mode)
            # In real implementation: if not self.verify_password(password, user['password_hash'])
            
            self.current_user = username
            self.current_role = user['role']
            self.session_active = True
            
            logger.info(f" User '{username}' logged in with role '{user['role']}'")
            return True, f"Welcome {username}! (Role: {user['role']})"
        
        except Exception as e:
            logger.error(f"Login error: {e}")
            return False, f"Login error: {str(e)}"
    
    def logout(self):
        """End user session"""
        if self.session_active:
            logger.info(f"User '{self.current_user}' logged out")
            self.current_user = None
            self.current_role = None
            self.session_active = False
            return True, "Logged out successfully"
        return False, "No active session"
    
    def is_logged_in(self):
        """Check if user is logged in"""
        return self.session_active
    
    def is_admin(self):
        """Check if current user is ADMIN"""
        return self.current_role == 'ADMIN'
    
    def is_operator(self):
        """Check if current user is OPERATOR"""
        return self.current_role == 'OPERATOR'
    
    def check_permission(self, required_role):
        """Check if user has required role"""
        if not self.session_active:
            return False
        if required_role == 'ADMIN':
            return self.is_admin()
        elif required_role == 'OPERATOR':
            return self.is_admin() or self.is_operator()
        return False
    
    def get_current_user_info(self):
        """Get current user information"""
        if self.session_active:
            return {
                'username': self.current_user,
                'role': self.current_role
            }
        return None
