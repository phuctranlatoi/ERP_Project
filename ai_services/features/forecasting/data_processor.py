"""
Data Processor for Forecasting
Owner: M5 - Hoàng Nhẩn

Xử lý dữ liệu sales history cho Prophet model.
"""
import pandas as pd
from pathlib import Path
from typing import Optional


class DataProcessor:
    """Xử lý dữ liệu sales history cho Prophet."""
    
    def load_from_csv(self, filepath: str) -> pd.DataFrame:
        """
        Load dữ liệu từ CSV file.
        
        Args:
            filepath: Đường dẫn tới file CSV
            
        Returns:
            DataFrame với dữ liệu sales
        """
        return pd.read_csv(filepath)
    
    def prepare_for_prophet(
        self, 
        df: pd.DataFrame, 
        product_id: int,
        date_col: str = 'date_order',
        qty_col: str = 'product_uom_qty',
        product_col: str = 'product_id'
    ) -> pd.DataFrame:
        """
        Chuyển đổi format cho Prophet.
        
        Prophet yêu cầu DataFrame với 2 columns:
        - ds: datetime (ngày)
        - y: float (giá trị cần dự báo)
        
        Args:
            df: DataFrame gốc từ sales_history.csv
            product_id: ID sản phẩm cần filter
            date_col: Tên column ngày
            qty_col: Tên column số lượng
            product_col: Tên column product ID
            
        Returns:
            DataFrame với columns ['ds', 'y']
        """
        # Filter theo product
        product_df = df[df[product_col] == f'product_{product_id}'].copy()
        
        if product_df.empty:
            # Trả về empty DataFrame với đúng format
            return pd.DataFrame(columns=['ds', 'y'])
        
        # Group by date, sum quantity
        daily = product_df.groupby(date_col)[qty_col].sum().reset_index()
        
        # Rename columns cho Prophet
        daily.columns = ['ds', 'y']
        daily['ds'] = pd.to_datetime(daily['ds'])
        
        return daily
    
    def prepare_aggregated(
        self,
        df: pd.DataFrame,
        date_col: str = 'date_order',
        qty_col: str = 'product_uom_qty'
    ) -> pd.DataFrame:
        """
        Chuẩn bị dữ liệu tổng hợp (tất cả products).
        
        Args:
            df: DataFrame gốc
            date_col: Tên column ngày
            qty_col: Tên column số lượng
            
        Returns:
            DataFrame với columns ['ds', 'y']
        """
        daily = df.groupby(date_col)[qty_col].sum().reset_index()
        daily.columns = ['ds', 'y']
        daily['ds'] = pd.to_datetime(daily['ds'])
        return daily
    
    def handle_missing_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Fill missing dates với 0.
        
        Prophet hoạt động tốt hơn khi có dữ liệu liên tục.
        
        Args:
            df: DataFrame với columns ['ds', 'y']
            
        Returns:
            DataFrame với tất cả ngày được fill
        """
        if df.empty:
            return df
            
        # Tạo date range đầy đủ
        date_range = pd.date_range(df['ds'].min(), df['ds'].max())
        
        # Reindex với fill_value=0
        df = df.set_index('ds').reindex(date_range, fill_value=0).reset_index()
        df.columns = ['ds', 'y']
        
        return df
    
    def remove_outliers(
        self, 
        df: pd.DataFrame, 
        column: str = 'y',
        method: str = 'iqr',
        threshold: float = 1.5
    ) -> pd.DataFrame:
        """
        Loại bỏ outliers.
        
        Args:
            df: DataFrame
            column: Column cần xử lý
            method: 'iqr' hoặc 'zscore'
            threshold: Ngưỡng (1.5 cho IQR, 3 cho zscore)
            
        Returns:
            DataFrame đã loại outliers
        """
        if method == 'iqr':
            Q1 = df[column].quantile(0.25)
            Q3 = df[column].quantile(0.75)
            IQR = Q3 - Q1
            lower = Q1 - threshold * IQR
            upper = Q3 + threshold * IQR
            return df[(df[column] >= lower) & (df[column] <= upper)]
        
        elif method == 'zscore':
            mean = df[column].mean()
            std = df[column].std()
            return df[abs((df[column] - mean) / std) < threshold]
        
        return df
    
    def calculate_sales_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Tính các metrics cho slotting.
        
        Args:
            df: DataFrame sales history
            
        Returns:
            DataFrame với metrics per product
        """
        metrics = df.groupby('product_id').agg({
            'order_id': 'nunique',           # Số đơn hàng
            'product_uom_qty': ['sum', 'mean']  # Tổng và TB số lượng
        }).reset_index()
        
        metrics.columns = [
            'product_id', 
            'sales_frequency',    # Số lần bán
            'total_quantity',     # Tổng số lượng
            'avg_order_size'      # TB mỗi đơn
        ]
        
        return metrics
