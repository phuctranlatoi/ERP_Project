"""
ABC Analysis
Owner: M5 - Hoàng Nhẩn

Phân tích ABC truyền thống để so sánh với K-Means.
"""
import pandas as pd
from typing import Tuple


class ABCAnalyzer:
    """Phân tích ABC dựa trên doanh thu/số lượng."""
    
    # Ngưỡng ABC tiêu chuẩn
    THRESHOLDS = {
        'A': 0.80,  # Top 80% doanh thu
        'B': 0.95,  # 80-95% doanh thu
        'C': 1.00   # 95-100% doanh thu
    }
    
    def analyze_by_revenue(
        self, 
        df: pd.DataFrame,
        product_col: str = 'product_id',
        qty_col: str = 'total_quantity',
        price_col: str = 'avg_price'
    ) -> pd.DataFrame:
        """
        Phân tích ABC dựa trên doanh thu.
        
        Quy tắc Pareto:
        - A: ~20% sản phẩm, chiếm ~80% doanh thu
        - B: ~30% sản phẩm, chiếm ~15% doanh thu
        - C: ~50% sản phẩm, chiếm ~5% doanh thu
        
        Args:
            df: DataFrame với thông tin sản phẩm
            product_col: Tên column product ID
            qty_col: Tên column số lượng
            price_col: Tên column giá
            
        Returns:
            DataFrame với ABC classification
        """
        df = df.copy()
        
        # Tính doanh thu
        if price_col in df.columns:
            df['revenue'] = df[qty_col] * df[price_col]
        else:
            df['revenue'] = df[qty_col]  # Dùng quantity nếu không có giá
        
        # Sort giảm dần theo doanh thu
        df = df.sort_values('revenue', ascending=False)
        
        # Tính % tích lũy
        total_revenue = df['revenue'].sum()
        df['cumulative_revenue'] = df['revenue'].cumsum()
        df['cumulative_pct'] = df['cumulative_revenue'] / total_revenue
        
        # Phân loại ABC
        df['abc_class'] = df['cumulative_pct'].apply(self._classify)
        
        return df
    
    def analyze_by_frequency(
        self,
        df: pd.DataFrame,
        product_col: str = 'product_id',
        freq_col: str = 'sales_frequency'
    ) -> pd.DataFrame:
        """
        Phân tích ABC dựa trên tần suất bán.
        
        Args:
            df: DataFrame với thông tin sản phẩm
            product_col: Tên column product ID
            freq_col: Tên column tần suất
            
        Returns:
            DataFrame với ABC classification
        """
        df = df.copy()
        
        # Sort giảm dần theo frequency
        df = df.sort_values(freq_col, ascending=False)
        
        # Tính % tích lũy
        total_freq = df[freq_col].sum()
        df['cumulative_freq'] = df[freq_col].cumsum()
        df['cumulative_pct'] = df['cumulative_freq'] / total_freq
        
        # Phân loại ABC
        df['abc_class'] = df['cumulative_pct'].apply(self._classify)
        
        return df
    
    def _classify(self, cumulative_pct: float) -> str:
        """Phân loại dựa trên % tích lũy."""
        if cumulative_pct <= self.THRESHOLDS['A']:
            return 'A'
        elif cumulative_pct <= self.THRESHOLDS['B']:
            return 'B'
        else:
            return 'C'
    
    def get_summary(self, df: pd.DataFrame) -> dict:
        """
        Tổng hợp kết quả ABC.
        
        Args:
            df: DataFrame đã có abc_class
            
        Returns:
            Dict với thống kê
        """
        summary = {}
        
        for cls in ['A', 'B', 'C']:
            class_df = df[df['abc_class'] == cls]
            summary[cls] = {
                'count': len(class_df),
                'pct_products': len(class_df) / len(df) * 100,
                'total_revenue': class_df['revenue'].sum() if 'revenue' in df.columns else 0,
                'pct_revenue': class_df['revenue'].sum() / df['revenue'].sum() * 100 if 'revenue' in df.columns else 0
            }
        
        return summary
    
    def compare_with_kmeans(
        self,
        abc_df: pd.DataFrame,
        kmeans_df: pd.DataFrame,
        product_col: str = 'product_id'
    ) -> pd.DataFrame:
        """
        So sánh kết quả ABC truyền thống với K-Means.
        
        Args:
            abc_df: DataFrame với abc_class
            kmeans_df: DataFrame với cluster từ K-Means
            product_col: Column để join
            
        Returns:
            DataFrame so sánh
        """
        # Merge
        comparison = abc_df[[product_col, 'abc_class']].merge(
            kmeans_df[[product_col, 'cluster']],
            on=product_col,
            how='outer'
        )
        
        # Tính match rate
        comparison['match'] = comparison['abc_class'] == comparison['cluster']
        
        return comparison
