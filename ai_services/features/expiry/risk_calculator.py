"""
Expiry Risk Calculator
Owner: M6 - Hoàng Phúc

Tính Risk Score dựa trên ngày hết hạn.
"""
from datetime import date, datetime
from typing import Union


class RiskCalculator:
    """Tính Risk Score cho hàng tồn kho dựa trên expiry date."""
    
    # Ngưỡng risk (số ngày còn lại)
    THRESHOLDS = {
        "expired": 0,      # Đã hết hạn
        "critical": 7,     # <= 7 ngày
        "high": 14,        # <= 14 ngày
        "medium": 30,      # <= 30 ngày
        "low": 60          # <= 60 ngày
    }
    
    # Risk scores tương ứng
    RISK_SCORES = {
        "expired": 1.0,
        "critical": 0.9,
        "high": 0.7,
        "medium": 0.4,
        "low": 0.2,
        "safe": 0.1
    }
    
    # Hành động khuyến nghị
    ACTIONS = {
        "expired": "HẾT HẠN - Xử lý ngay, không được bán",
        "critical": "Khuyến mãi 50% hoặc chuyển kho outlet",
        "high": "Khuyến mãi 30%, ưu tiên xuất",
        "medium": "Ưu tiên xuất trước (FEFO)",
        "low": "Theo dõi định kỳ",
        "safe": "Bình thường"
    }
    
    def calculate_days_remaining(
        self, 
        expiry_date: Union[date, datetime, str]
    ) -> int:
        """
        Tính số ngày còn lại đến hết hạn.
        
        Args:
            expiry_date: Ngày hết hạn
            
        Returns:
            Số ngày còn lại (âm nếu đã hết hạn)
        """
        today = date.today()
        
        if isinstance(expiry_date, str):
            expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
        elif isinstance(expiry_date, datetime):
            expiry_date = expiry_date.date()
            
        return (expiry_date - today).days
    
    def get_risk_level(self, days_remaining: int) -> str:
        """
        Xác định mức độ risk.
        
        Args:
            days_remaining: Số ngày còn lại
            
        Returns:
            Risk level: expired, critical, high, medium, low, safe
        """
        if days_remaining <= self.THRESHOLDS["expired"]:
            return "expired"
        elif days_remaining <= self.THRESHOLDS["critical"]:
            return "critical"
        elif days_remaining <= self.THRESHOLDS["high"]:
            return "high"
        elif days_remaining <= self.THRESHOLDS["medium"]:
            return "medium"
        elif days_remaining <= self.THRESHOLDS["low"]:
            return "low"
        else:
            return "safe"
    
    def calculate_risk_score(
        self, 
        expiry_date: Union[date, datetime, str]
    ) -> float:
        """
        Tính risk score từ 0 đến 1.
        
        Args:
            expiry_date: Ngày hết hạn
            
        Returns:
            Risk score (1 = cao nhất, đã hết hạn)
        """
        days_remaining = self.calculate_days_remaining(expiry_date)
        risk_level = self.get_risk_level(days_remaining)
        return self.RISK_SCORES[risk_level]
    
    def get_recommended_action(self, days_remaining: int) -> str:
        """
        Lấy hành động khuyến nghị.
        
        Args:
            days_remaining: Số ngày còn lại
            
        Returns:
            Hành động khuyến nghị
        """
        risk_level = self.get_risk_level(days_remaining)
        return self.ACTIONS[risk_level]
    
    def analyze_item(
        self, 
        expiry_date: Union[date, datetime, str]
    ) -> dict:
        """
        Phân tích đầy đủ cho một item.
        
        Args:
            expiry_date: Ngày hết hạn
            
        Returns:
            Dict với tất cả thông tin risk
        """
        days_remaining = self.calculate_days_remaining(expiry_date)
        risk_level = self.get_risk_level(days_remaining)
        
        return {
            "days_remaining": days_remaining,
            "risk_level": risk_level,
            "risk_score": self.RISK_SCORES[risk_level],
            "recommended_action": self.ACTIONS[risk_level],
            "is_expired": days_remaining <= 0,
            "is_critical": risk_level in ["expired", "critical"]
        }
