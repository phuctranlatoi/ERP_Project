"""
Forecast Visualizer
Owner: M5 - Hoàng Nhẩn

Vẽ biểu đồ kết quả dự báo.
"""
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path
from typing import Optional
import pandas as pd


class ForecastVisualizer:
    """Vẽ biểu đồ kết quả forecast."""
    
    def __init__(self, output_dir: str = 'outputs/charts'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Style
        plt.style.use('seaborn-v0_8-whitegrid')
        
    def plot_forecast(
        self, 
        model, 
        forecast: pd.DataFrame,
        output_name: str = 'forecast.png',
        title: str = 'Demand Forecast'
    ) -> str:
        """
        Vẽ biểu đồ forecast từ Prophet.
        
        Args:
            model: Prophet model đã train
            forecast: DataFrame kết quả predict
            output_name: Tên file output
            title: Tiêu đề biểu đồ
            
        Returns:
            Path tới file đã lưu
        """
        fig = model.plot(forecast)
        plt.title(title, fontsize=14, fontweight='bold')
        plt.xlabel('Ngày', fontsize=12)
        plt.ylabel('Số lượng', fontsize=12)
        
        output_path = self.output_dir / output_name
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(output_path)
    
    def plot_components(
        self,
        model,
        forecast: pd.DataFrame,
        output_name: str = 'components.png'
    ) -> str:
        """
        Vẽ các thành phần (trend, seasonality).
        
        Args:
            model: Prophet model
            forecast: DataFrame kết quả
            output_name: Tên file output
            
        Returns:
            Path tới file đã lưu
        """
        fig = model.plot_components(forecast)
        
        output_path = self.output_dir / output_name
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(output_path)
    
    def plot_actual_vs_predicted(
        self,
        actual: pd.DataFrame,
        predicted: pd.DataFrame,
        output_name: str = 'actual_vs_predicted.png',
        title: str = 'Actual vs Predicted'
    ) -> str:
        """
        So sánh giá trị thực tế và dự báo.
        
        Args:
            actual: DataFrame với ['ds', 'y'] thực tế
            predicted: DataFrame với ['ds', 'yhat'] dự báo
            output_name: Tên file
            title: Tiêu đề
            
        Returns:
            Path tới file
        """
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.plot(actual['ds'], actual['y'], 
                label='Thực tế', color='blue', linewidth=2)
        ax.plot(predicted['ds'], predicted['yhat'], 
                label='Dự báo', color='red', linestyle='--', linewidth=2)
        
        # Fill confidence interval
        if 'yhat_lower' in predicted.columns:
            ax.fill_between(
                predicted['ds'],
                predicted['yhat_lower'],
                predicted['yhat_upper'],
                alpha=0.2, color='red',
                label='Khoảng tin cậy'
            )
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('Ngày', fontsize=12)
        ax.set_ylabel('Số lượng', fontsize=12)
        ax.legend()
        
        # Format x-axis dates
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        plt.xticks(rotation=45)
        
        output_path = self.output_dir / output_name
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(output_path)
    
    def plot_seasonal_pattern(
        self,
        df: pd.DataFrame,
        output_name: str = 'seasonal_pattern.png'
    ) -> str:
        """
        Vẽ pattern theo tháng.
        
        Args:
            df: DataFrame với ['ds', 'y']
            output_name: Tên file
            
        Returns:
            Path tới file
        """
        df = df.copy()
        df['month'] = pd.to_datetime(df['ds']).dt.month
        
        monthly = df.groupby('month')['y'].mean()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        bars = ax.bar(monthly.index, monthly.values, color='steelblue')
        
        # Highlight peak months
        peak_months = monthly.nlargest(3).index
        for bar, month in zip(bars, monthly.index):
            if month in peak_months:
                bar.set_color('coral')
        
        ax.set_title('Seasonal Pattern - Trung bình theo tháng', 
                     fontsize=14, fontweight='bold')
        ax.set_xlabel('Tháng', fontsize=12)
        ax.set_ylabel('Số lượng trung bình', fontsize=12)
        ax.set_xticks(range(1, 13))
        
        output_path = self.output_dir / output_name
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(output_path)
