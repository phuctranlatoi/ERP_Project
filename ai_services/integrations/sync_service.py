"""
Sync Service - AI to Odoo
Owner: M6 - Hoàng Phúc

Đồng bộ kết quả AI vào Odoo.
"""
from typing import List, Dict
import logging

from .odoo_client import OdooClient

logger = logging.getLogger(__name__)


class SyncService:
    """Đồng bộ kết quả AI vào Odoo."""
    
    def __init__(self):
        self.odoo = OdooClient()
        
    def sync_forecast_results(self, forecasts: List[Dict]) -> Dict:
        """
        Đồng bộ kết quả forecast vào Odoo.
        
        Args:
            forecasts: List of forecast results
            
        Returns:
            Sync status
        """
        success = 0
        failed = 0
        
        for forecast in forecasts:
            try:
                self.odoo.update_forecast_qty(
                    forecast['product_id'],
                    forecast['predicted_qty']
                )
                success += 1
            except Exception as e:
                logger.error(f"Failed to sync forecast for product {forecast['product_id']}: {e}")
                failed += 1
        
        return {"success": success, "failed": failed}
    
    def sync_slotting_results(self, clusters: List[Dict]) -> Dict:
        """
        Đồng bộ kết quả slotting vào Odoo.
        
        Args:
            clusters: List of cluster results
            
        Returns:
            Sync status
        """
        success = 0
        failed = 0
        
        for cluster in clusters:
            try:
                self.odoo.update_product_cluster(
                    cluster['product_id'],
                    cluster['cluster'],
                    cluster['recommended_zone']
                )
                success += 1
            except Exception as e:
                logger.error(f"Failed to sync cluster for product {cluster['product_id']}: {e}")
                failed += 1
        
        return {"success": success, "failed": failed}
