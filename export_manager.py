"""
Export & CSV Module
Handles exporting reports to CSV files with timestamps
"""

import csv
import os
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ExportManager:
    """Manages exporting data to CSV files"""
    
    def __init__(self):
        self.export_dir = 'exports'
        if not os.path.exists(self.export_dir):
            os.makedirs(self.export_dir)
            logger.info(f"Created export directory: {self.export_dir}")
    
    def _generate_filename(self, report_name):
        """Generate timestamped filename"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"{self.export_dir}/{report_name}_{timestamp}.csv"
    
    def export_items_report(self, items_data):
        """Export all items report"""
        try:
            filename = self._generate_filename("items_report")
            
            if not items_data:
                return False, "No data to export"
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = items_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # Write header with timestamp
                csvfile.write(f"# Items Report - Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                csvfile.write("#\n")
                
                writer.writeheader()
                writer.writerows(items_data)
            
            logger.info(f"Items report exported: {filename}")
            return True, f"Report exported: {filename}"
        
        except Exception as e:
            logger.error(f"Error exporting items report: {e}")
            return False, f"Export error: {str(e)}"
    
    def export_low_stock_report(self, low_stock_data):
        """Export low stock items report"""
        try:
            filename = self._generate_filename("low_stock_report")
            
            if not low_stock_data:
                return False, "No low stock items found"
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = low_stock_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                csvfile.write(f"# Low Stock Items Report - Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                csvfile.write("#\n")
                
                writer.writeheader()
                writer.writerows(low_stock_data)
            
            logger.info(f"Low stock report exported: {filename}")
            return True, f"Report exported: {filename}"
        
        except Exception as e:
            logger.error(f"Error exporting low stock report: {e}")
            return False, f"Export error: {str(e)}"
    
    def export_category_wise_report(self, category_data):
        """Export category-wise inventory report"""
        try:
            filename = self._generate_filename("category_wise_report")
            
            if not category_data:
                return False, "No category data found"
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = category_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                csvfile.write(f"# Category-wise Inventory Report - Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                csvfile.write("#\n")
                
                writer.writeheader()
                writer.writerows(category_data)
            
            logger.info(f"Category-wise report exported: {filename}")
            return True, f"Report exported: {filename}"
        
        except Exception as e:
            logger.error(f"Error exporting category-wise report: {e}")
            return False, f"Export error: {str(e)}"
    
    def export_supplier_wise_report(self, supplier_data):
        """Export supplier-wise inventory report"""
        try:
            filename = self._generate_filename("supplier_wise_report")
            
            if not supplier_data:
                return False, "No supplier data found"
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = supplier_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                csvfile.write(f"# Supplier-wise Inventory Report - Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                csvfile.write("#\n")
                
                writer.writeheader()
                writer.writerows(supplier_data)
            
            logger.info(f"Supplier-wise report exported: {filename}")
            return True, f"Report exported: {filename}"
        
        except Exception as e:
            logger.error(f"Error exporting supplier-wise report: {e}")
            return False, f"Export error: {str(e)}"
    
    def export_most_used_items_report(self, most_used_data):
        """Export most frequently used items report"""
        try:
            filename = self._generate_filename("most_used_items_report")
            
            if not most_used_data:
                return False, "No usage data found"
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = most_used_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                csvfile.write(f"# Most Frequently Used Items Report - Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                csvfile.write("#\n")
                
                writer.writeheader()
                writer.writerows(most_used_data)
            
            logger.info(f"Most used items report exported: {filename}")
            return True, f"Report exported: {filename}"
        
        except Exception as e:
            logger.error(f"Error exporting most used items report: {e}")
            return False, f"Export error: {str(e)}"
    
    def export_monthly_usage_report(self, monthly_data):
        """Export monthly stock usage report"""
        try:
            filename = self._generate_filename("monthly_usage_report")
            
            if not monthly_data:
                return False, "No monthly data found"
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = monthly_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                csvfile.write(f"# Monthly Stock Usage Report - Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                csvfile.write("#\n")
                
                writer.writeheader()
                writer.writerows(monthly_data)
            
            logger.info(f"Monthly usage report exported: {filename}")
            return True, f"Report exported: {filename}"
        
        except Exception as e:
            logger.error(f"Error exporting monthly usage report: {e}")
            return False, f"Export error: {str(e)}"
    
    def export_transaction_history(self, transaction_data):
        """Export stock transaction history"""
        try:
            filename = self._generate_filename("transaction_history")
            
            if not transaction_data:
                return False, "No transaction data found"
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = transaction_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                csvfile.write(f"# Stock Transaction History - Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                csvfile.write("#\n")
                
                writer.writeheader()
                writer.writerows(transaction_data)
            
            logger.info(f"Transaction history exported: {filename}")
            return True, f"Report exported: {filename}"
        
        except Exception as e:
            logger.error(f"Error exporting transaction history: {e}")
            return False, f"Export error: {str(e)}"
    
    def get_export_directory_files(self):
        """List all exported files"""
        try:
            if not os.path.exists(self.export_dir):
                return []
            
            files = []
            for filename in os.listdir(self.export_dir):
                filepath = os.path.join(self.export_dir, filename)
                if os.path.isfile(filepath):
                    size = os.path.getsize(filepath)
                    mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                    files.append({
                        'filename': filename,
                        'path': filepath,
                        'size': size,
                        'modified': mtime.strftime('%Y-%m-%d %H:%M:%S')
                    })
            
            return sorted(files, key=lambda x: x['modified'], reverse=True)
        
        except Exception as e:
            logger.error(f"Error listing export files: {e}")
            return []
