# 📋 M5 - Hoàng Nhẩn (AI Developer - Forecasting & Slotting)

## 🎯 Mục tiêu
Xây dựng model Dự báo nhu cầu (Prophet) và Phân cụm sản phẩm ABC (K-Means).

---

## 📁 CẤU TRÚC FOLDER

```
ai_services/
├── features/
│   ├── __init__.py
│   │
│   ├── forecasting/                 # 👈 FOLDER CỦA BẠN
│   │   ├── __init__.py
│   │   ├── forecast_service.py      # Service chính
│   │   ├── data_processor.py        # Xử lý dữ liệu đầu vào
│   │   └── visualizer.py            # Vẽ biểu đồ
│   │
│   └── slotting/                    # 👈 FOLDER CỦA BẠN
│       ├── __init__.py
│       ├── slotting_service.py      # Service chính
│       └── abc_analyzer.py          # Phân tích ABC
│
├── api/routes/
│   ├── forecast.py                  # 👈 API endpoint của bạn
│   └── slotting.py                  # 👈 API endpoint của bạn
│
├── models/                          # Lưu trained models
│   ├── forecast_model.pkl
│   └── slotting_model.pkl
│
└── TASKS_M5_HOANG_NHAN.md
```

---

## 📊 FEATURE 1: DEMAND FORECASTING (Prophet)

### Input Data Format (từ M2)
```python
# DataFrame cần có 2 columns:
# - ds: datetime (ngày)
# - y: float (số lượng bán)

df = pd.DataFrame({
    'ds': ['2024-06-01', '2024-06-02', ...],
    'y': [150, 180, 120, ...]
})
```

### Output Format (trả về Odoo)
```python
{
    "success": True,
    "forecasts": [
        {
            "product_id": 1,
            "date": "2025-01-15",
            "predicted_qty": 125.5,
            "lower_bound": 100.2,
            "upper_bound": 150.8
        },
        ...
    ]
}
```

### File: features/forecasting/forecast_service.py
```python
from prophet import Prophet
import joblib

class ForecastService:
    def __init__(self):
        self.model = None
        
    def train(self, sales_data: pd.DataFrame):
        """
        Train Prophet model.
        
        Args:
            sales_data: DataFrame với columns ['ds', 'y']
        """
        self.model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False,
            seasonality_mode='multiplicative'
        )
        
        # Thêm holiday Việt Nam
        self.model.add_country_holidays(country_name='VN')
        
        self.model.fit(sales_data)
        
        # Save model
        joblib.dump(self.model, 'models/forecast_model.pkl')
        
    def predict(self, product_ids: List[int], periods: int = 30):
        """
        Dự báo cho N ngày tới.
        
        Args:
            product_ids: Danh sách product cần dự báo
            periods: Số ngày dự báo (default 30)
        """
        future = self.model.make_future_dataframe(periods=periods)
        forecast = self.model.predict(future)
        
        # Lấy kết quả
        results = []
        for _, row in forecast.tail(periods).iterrows():
            results.append({
                "date": row['ds'].date(),
                "predicted_qty": max(0, row['yhat']),  # Không âm
                "lower_bound": max(0, row['yhat_lower']),
                "upper_bound": row['yhat_upper']
            })
        return results
```

### File: features/forecasting/data_processor.py
```python
class DataProcessor:
    """Xử lý dữ liệu sales history cho Prophet."""
    
    def load_from_csv(self, filepath: str) -> pd.DataFrame:
        """Load từ CSV của M2."""
        df = pd.read_csv(filepath)
        return df
    
    def prepare_for_prophet(self, df: pd.DataFrame, product_id: int) -> pd.DataFrame:
        """
        Chuyển đổi format cho Prophet.
        
        Input: sales_history.csv từ M2
        Output: DataFrame với columns ['ds', 'y']
        """
        # Filter theo product
        product_df = df[df['product_id'] == f'product_{product_id}']
        
        # Group by date, sum quantity
        daily = product_df.groupby('date_order')['product_uom_qty'].sum().reset_index()
        
        # Rename columns cho Prophet
        daily.columns = ['ds', 'y']
        daily['ds'] = pd.to_datetime(daily['ds'])
        
        return daily
    
    def handle_missing_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Fill missing dates với 0."""
        date_range = pd.date_range(df['ds'].min(), df['ds'].max())
        df = df.set_index('ds').reindex(date_range, fill_value=0).reset_index()
        df.columns = ['ds', 'y']
        return df
```

### File: features/forecasting/visualizer.py
```python
import matplotlib.pyplot as plt

class ForecastVisualizer:
    """Vẽ biểu đồ kết quả dự báo."""
    
    def plot_forecast(self, model, forecast, output_path: str):
        """Vẽ biểu đồ forecast."""
        fig = model.plot(forecast)
        plt.title('Demand Forecast')
        plt.xlabel('Date')
        plt.ylabel('Quantity')
        plt.savefig(output_path)
        plt.close()
        
    def plot_components(self, model, forecast, output_path: str):
        """Vẽ các thành phần (trend, seasonality)."""
        fig = model.plot_components(forecast)
        plt.savefig(output_path)
        plt.close()
```

---

## 📊 FEATURE 2: PRODUCT SLOTTING (K-Means ABC)

### Input Data Format
```python
# DataFrame với các features:
df = pd.DataFrame({
    'product_id': [1, 2, 3, ...],
    'sales_frequency': [100, 50, 20, ...],    # Số lần bán
    'total_quantity': [5000, 2000, 500, ...], # Tổng SL bán
    'avg_order_size': [50, 40, 25, ...]       # TB mỗi đơn
})
```

### Output Format
```python
{
    "success": True,
    "clusters": [
        {
            "product_id": 1,
            "cluster": "A",
            "sales_frequency": 100,
            "recommended_zone": "Zone A - Near Dispatch"
        },
        {
            "product_id": 2,
            "cluster": "B",
            "sales_frequency": 50,
            "recommended_zone": "Zone B - Middle Area"
        },
        ...
    ]
}
```

### File: features/slotting/slotting_service.py
```python
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

class SlottingService:
    """Phân cụm sản phẩm ABC bằng K-Means."""
    
    ZONE_MAPPING = {
        0: {"cluster": "A", "zone": "Zone A - Near Dispatch"},
        1: {"cluster": "B", "zone": "Zone B - Middle Area"},
        2: {"cluster": "C", "zone": "Zone C - Back Storage"}
    }
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        
    def train(self, product_data: pd.DataFrame, n_clusters: int = 3):
        """
        Train K-Means model.
        
        Args:
            product_data: DataFrame với sales metrics
            n_clusters: Số cluster (3 cho ABC)
        """
        features = ['sales_frequency', 'total_quantity', 'avg_order_size']
        X = product_data[features].fillna(0)
        
        # Chuẩn hóa dữ liệu
        X_scaled = self.scaler.fit_transform(X)
        
        # Train K-Means
        self.model = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10
        )
        self.model.fit(X_scaled)
        
        # Save model
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler
        }, 'models/slotting_model.pkl')
        
    def cluster_products(self, n_clusters: int = 3) -> List[dict]:
        """Phân cụm và trả về kết quả."""
        product_data = self._load_product_data()
        
        if self.model is None:
            self.train(product_data, n_clusters)
        
        # Predict
        features = ['sales_frequency', 'total_quantity', 'avg_order_size']
        X = product_data[features].fillna(0)
        X_scaled = self.scaler.transform(X)
        labels = self.model.predict(X_scaled)
        
        # Build results
        results = []
        for idx, (_, row) in enumerate(product_data.iterrows()):
            cluster_info = self.ZONE_MAPPING[labels[idx]]
            results.append({
                "product_id": int(row['product_id']),
                "cluster": cluster_info["cluster"],
                "sales_frequency": float(row['sales_frequency']),
                "recommended_zone": cluster_info["zone"]
            })
        
        return results
```

### File: features/slotting/abc_analyzer.py
```python
class ABCAnalyzer:
    """Phân tích ABC truyền thống để so sánh."""
    
    def analyze(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Phân tích ABC dựa trên doanh thu.
        
        A: Top 20% sản phẩm, chiếm 80% doanh thu
        B: 30% tiếp theo, chiếm 15% doanh thu
        C: 50% còn lại, chiếm 5% doanh thu
        """
        # Tính doanh thu
        df['revenue'] = df['total_quantity'] * df['avg_price']
        df = df.sort_values('revenue', ascending=False)
        
        # Tính % tích lũy
        df['cumulative_pct'] = df['revenue'].cumsum() / df['revenue'].sum()
        
        # Phân loại
        def classify(pct):
            if pct <= 0.8:
                return 'A'
            elif pct <= 0.95:
                return 'B'
            else:
                return 'C'
        
        df['abc_class'] = df['cumulative_pct'].apply(classify)
        return df
```

---

## 🔧 COMMANDS

```bash
# Activate venv
source venv/bin/activate

# Cài dependencies
pip install prophet scikit-learn pandas numpy matplotlib joblib

# Run service
cd ai_services
python main.py

# Test Forecast API
curl -X POST http://localhost:8000/api/v1/forecast \
  -H "Content-Type: application/json" \
  -d '{"product_ids": [1,2,3], "periods": 30}'

# Test Slotting API
curl -X POST http://localhost:8000/api/v1/slotting \
  -H "Content-Type: application/json" \
  -d '{"n_clusters": 3}'

# Run tests
pytest tests/unit/test_forecast.py -v
pytest tests/unit/test_slotting.py -v
```

---

## ✅ CHECKLIST

### Tuần 1 (09-14/12)
- [ ] Setup môi trường Python
- [ ] Tạo data_processor.py
- [ ] Tạo forecast_service.py (train + predict)
- [ ] Tạo slotting_service.py (K-Means)
- [ ] Test với dữ liệu mẫu từ M2
- [ ] Đóng gói API endpoints

### Tuần 2 (15-21/12)
- [ ] Tạo visualizer.py
- [ ] Tối ưu tham số model
- [ ] Tích hợp với Odoo (coordinate với M4)
- [ ] Viết tài liệu thuật toán
- [ ] Export biểu đồ cho báo cáo
