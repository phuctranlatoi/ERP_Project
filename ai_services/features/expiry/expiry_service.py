"""
Expiry Risk Analysis Service (FEFO Algorithm)
Owner: M6 - Hoàng Phúc
"""
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Optional


class ExpiryService:
    """Service for expiry risk analysis and FEFO recommendations."""
    
    RISK_THRESHOLDS = {
        "critical": 7,    # <= 7 days
        "high": 14,       # <= 14 days
        "medium": 30,     # <= 30 days
        "low": 60         # <= 60 days
    }
    
    ACTIONS = {
        "critical": "Khuyến mãi giảm giá 50% hoặc chuyển kho outlet",
        "high": "Khuyến mãi giảm giá 30%",
        "medium": "Ưu tiên xuất trước (FEFO)",
        "low": "Theo dõi định kỳ"
    }
    
    def __init__(self):
        pass
    
    def analyze_risk(
        self, 
        warehouse_id: Optional[int] = None,
        days_threshold: int = 30
    ) -> List[dict]:
        """
        Analyze expiry risk for inventory items.
        
        Args:
            warehouse_id: Filter by warehouse (optional)
            days_threshold: Days to consider as at-risk
            
        Returns:
            List of at-risk items with recommendations
        """
        # Load inventory with lot/expiry data
        inventory = self._load_inventory_data(warehouse_id)
        
        today = datetime.now().date()
        results = []
        
        for _, item in inventory.iterrows():
            expiry_date = item['expiry_date']
            if isinstance(expiry_date, str):
                expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
            
            days_remaining = (expiry_date - today).days
            
            if days_remaining <= days_threshold:
                risk_score = self._calculate_risk_score(days_remaining)
                action = self._get_recommended_action(days_remaining)
                
                results.append({
                    "product_id": int(item['product_id']),
                    "lot_id": item['lot_id'],
                    "expiry_date": expiry_date,
                    "days_remaining": days_remaining,
                    "risk_score": risk_score,
                    "recommended_action": action
                })
        
        # Sort by risk score (highest first)
        results.sort(key=lambda x: x['risk_score'], reverse=True)
        return results
    
    def _calculate_risk_score(self, days_remaining: int) -> float:
        """Calculate risk score (0-1) based on days remaining."""
        if days_remaining <= 0:
            return 1.0
        elif days_remaining <= self.RISK_THRESHOLDS["critical"]:
            return 0.9
        elif days_remaining <= self.RISK_THRESHOLDS["high"]:
            return 0.7
        elif days_remaining <= self.RISK_THRESHOLDS["medium"]:
            return 0.4
        else:
            return 0.2
    
    def _get_recommended_action(self, days_remaining: int) -> str:
        """Get recommended action based on days remaining."""
        if days_remaining <= self.RISK_THRESHOLDS["critical"]:
            return self.ACTIONS["critical"]
        elif days_remaining <= self.RISK_THRESHOLDS["high"]:
            return self.ACTIONS["high"]
        elif days_remaining <= self.RISK_THRESHOLDS["medium"]:
            return self.ACTIONS["medium"]
        else:
            return self.ACTIONS["low"]
    
    def get_fefo_order(self) -> dict:
        """
        Get FEFO (First Expiry First Out) picking order.
        
        Returns:
            Ordered list of lots to pick first
        """
        inventory = self._load_inventory_data()
        
        # Sort by expiry date (earliest first)
        inventory_sorted = inventory.sort_values('expiry_date')
        
        fefo_order = []
        for _, item in inventory_sorted.iterrows():
            fefo_order.append({
                "product_id": int(item['product_id']),
                "lot_id": item['lot_id'],
                "expiry_date": str(item['expiry_date']),
                "quantity": int(item['quantity'])
            })
        
        return {
            "success": True,
            "fefo_order": fefo_order,
            "total_lots": len(fefo_order)
        }
    
    def _load_inventory_data(self, warehouse_id: Optional[int] = None) -> pd.DataFrame:
        """Load inventory data with lot/expiry info."""
        # TODO: Load from Odoo via integration
        # Placeholder data
        today = datetime.now().date()
        return pd.DataFrame({
            'product_id': [1, 2, 3, 4, 5],
            'lot_id': ['LOT001', 'LOT002', 'LOT003', 'LOT004', 'LOT005'],
            'expiry_date': [
                today + timedelta(days=5),
                today + timedelta(days=10),
                today + timedelta(days=25),
                today + timedelta(days=45),
                today + timedelta(days=60)
            ],
            'quantity': [100, 200, 150, 300, 250]
        })
