# 📋 M3 - Phát Vĩnh (Business Analyst & QA Lead)

## 🎯 Mục tiêu
Vẽ BPMN quy trình, viết Test Cases, đảm bảo hệ thống chạy đúng.

---

## 📁 CẤU TRÚC FOLDER

```
tests/
├── unit/                        # Unit tests
│   ├── __init__.py
│   ├── test_forecast.py         # Test ForecastService
│   ├── test_slotting.py         # Test SlottingService
│   ├── test_expiry.py           # Test ExpiryService
│   └── test_routing.py          # Test RoutingService
│
├── integration/                 # Integration tests
│   ├── __init__.py
│   ├── test_api.py              # Test API endpoints
│   └── test_odoo_integration.py # Test Odoo connection
│
├── e2e/                         # End-to-end tests
│   ├── __init__.py
│   └── test_full_workflow.py    # Test luồng hoàn chỉnh
│
├── fixtures/                    # Test data
│   ├── sample_products.csv
│   ├── sample_sales.csv
│   └── sample_inventory.csv
│
├── conftest.py                  # Pytest fixtures
├── pytest.ini                   # Pytest config
│
├── bpmn/                        # BPMN diagrams
│   ├── procurement_process.bpmn
│   ├── sales_process.bpmn
│   ├── inventory_process.bpmn
│   └── ai_process.bpmn
│
├── test_plan/                   # Test documentation
│   ├── test_plan.md
│   └── test_cases.xlsx
│
└── TASKS_M3_PHAT_VINH.md
```

---

## 📊 BPMN DIAGRAMS CẦN VẼ

### 1️⃣ Procurement Process (Quy trình Mua hàng)
```
[Start] → [Kiểm tra tồn kho] → [AI Forecast] → [Tạo PR] → [Duyệt PR] 
    → [Tạo PO] → [Gửi NCC] → [Nhận hàng] → [Nhập kho] → [End]
    
AI Touchpoints:
- AI Forecast gợi ý số lượng cần mua
- AI Slotting gợi ý vị trí lưu trữ
```

### 2️⃣ Sales Process (Quy trình Bán hàng)
```
[Start] → [Nhận đơn hàng] → [Kiểm tra tồn] → [AI FEFO] → [Picking] 
    → [AI Route Optimize] → [Đóng gói] → [Xuất kho] → [Giao hàng] → [End]
    
AI Touchpoints:
- AI FEFO chọn lot xuất trước
- AI Route tối ưu đường đi picking
```

### 3️⃣ Inventory Process (Quy trình Tồn kho)
```
[Start] → [Kiểm tra hàng tồn] → [AI Expiry Check] → {Risk > 0.7?}
    → Yes: [Cảnh báo] → [Khuyến mãi/Chuyển kho]
    → No: [Tiếp tục theo dõi] → [End]
```

### 4️⃣ AI Process (Quy trình AI)
```
[Cron Trigger] → [Lấy dữ liệu từ Odoo] → [Chạy AI Model] 
    → [Trả kết quả] → [Cập nhật Odoo] → [End]
```

---

## 📊 TEST CASES

### Unit Tests - Forecast (test_forecast.py)
| ID | Test Case | Input | Expected Output |
|----|-----------|-------|-----------------|
| TC-FC-001 | Train model | sales_data DataFrame | model not None |
| TC-FC-002 | Predict returns list | product_ids, periods | List of forecasts |
| TC-FC-003 | Forecast has required fields | - | product_id, date, predicted_qty, bounds |
| TC-FC-004 | Predicted qty non-negative | - | predicted_qty >= 0 |
| TC-FC-005 | Predict without train raises error | - | ValueError |

### Unit Tests - Slotting (test_slotting.py)
| ID | Test Case | Input | Expected Output |
|----|-----------|-------|-----------------|
| TC-SL-001 | Cluster returns list | n_clusters=3 | List of clusters |
| TC-SL-002 | Cluster has required fields | - | product_id, cluster, zone |
| TC-SL-003 | Cluster values valid | - | cluster in ['A', 'B', 'C'] |
| TC-SL-004 | Zone recommendations | - | zone_a/b/c_products counts |

### Unit Tests - Expiry (test_expiry.py)
| ID | Test Case | Input | Expected Output |
|----|-----------|-------|-----------------|
| TC-EX-001 | Analyze risk returns list | days_threshold | List of at_risk_items |
| TC-EX-002 | Risk score range | - | 0 <= risk_score <= 1 |
| TC-EX-003 | Critical items high risk | days <= 7 | risk_score >= 0.9 |
| TC-EX-004 | FEFO sorted by expiry | - | dates ascending |
| TC-EX-005 | Action not empty | - | recommended_action != '' |

### Unit Tests - Routing (test_routing.py)
| ID | Test Case | Input | Expected Output |
|----|-----------|-------|-----------------|
| TC-RT-001 | Optimize returns dict | picking_list | dict with route, time_saved |
| TC-RT-002 | Route length matches | picking_list | len(route) == len(picking_list) |
| TC-RT-003 | Route step has fields | - | sequence, location, product_id |
| TC-RT-004 | Time saved non-negative | - | time_saved >= 0 |
| TC-RT-005 | Single item simple route | [1] | time_saved == 0 |

### Integration Tests (test_api.py)
| ID | Test Case | Endpoint | Expected |
|----|-----------|----------|----------|
| TC-API-001 | Forecast endpoint | POST /api/v1/forecast | 200 OK |
| TC-API-002 | Slotting endpoint | POST /api/v1/slotting | 200 OK |
| TC-API-003 | Expiry endpoint | POST /api/v1/expiry | 200 OK |
| TC-API-004 | Routing endpoint | POST /api/v1/routing | 200 OK |
| TC-API-005 | Health check | GET /health | status: healthy |

### E2E Tests (test_full_workflow.py)
| ID | Test Case | Flow |
|----|-----------|------|
| TC-E2E-001 | Forecast → Odoo Update | AI forecast → Update product.x_forecast_qty |
| TC-E2E-002 | Slotting → Odoo Update | AI cluster → Update product.x_ai_cluster |
| TC-E2E-003 | Expiry Alert | Lot near expiry → Risk score calculated |
| TC-E2E-004 | Full Picking Flow | Order → FEFO → Route Optimize → Pick |

---

## 📊 FILE: conftest.py (Pytest Fixtures)
```python
import pytest
import pandas as pd
from datetime import datetime, timedelta

@pytest.fixture
def sample_products():
    """Sample product data."""
    return pd.DataFrame({
        'product_id': range(1, 11),
        'name': [f'Product {i}' for i in range(1, 11)],
        'sales_frequency': [100, 80, 60, 40, 20, 90, 70, 50, 30, 10],
        'total_quantity': [1000, 800, 600, 400, 200, 900, 700, 500, 300, 100],
        'avg_order_size': [10, 8, 6, 4, 2, 9, 7, 5, 3, 1]
    })

@pytest.fixture
def sample_sales_history():
    """Sample sales data for Prophet."""
    dates = pd.date_range(start='2024-06-01', end='2024-12-01', freq='D')
    return pd.DataFrame({
        'ds': dates,
        'y': [100 + i % 50 for i in range(len(dates))]
    })

@pytest.fixture
def sample_inventory():
    """Sample inventory with expiry."""
    today = datetime.now().date()
    return pd.DataFrame({
        'product_id': [1, 2, 3, 4, 5],
        'lot_id': ['LOT001', 'LOT002', 'LOT003', 'LOT004', 'LOT005'],
        'expiry_date': [
            today + timedelta(days=5),   # Critical
            today + timedelta(days=10),  # High
            today + timedelta(days=25),  # Medium
            today + timedelta(days=45),  # Low
            today + timedelta(days=60)   # Safe
        ],
        'quantity': [100, 200, 150, 300, 250]
    })

@pytest.fixture
def ai_service_url():
    """AI service URL."""
    return "http://localhost:8000"
```

---

## 🔧 COMMANDS

```bash
# Chạy tất cả tests
pytest tests/ -v

# Chạy unit tests
pytest tests/unit/ -v

# Chạy integration tests (cần AI service running)
pytest tests/integration/ -v

# Chạy với coverage report
pytest tests/ --cov=ai_services --cov-report=html

# Chạy specific test
pytest tests/unit/test_forecast.py::TestForecastService::test_train_creates_model -v
```

---

## ✅ CHECKLIST

### Tuần 1 (09-14/12)
- [ ] Vẽ BPMN Procurement Process
- [ ] Vẽ BPMN Sales Process
- [ ] Vẽ BPMN Inventory Process
- [ ] Vẽ BPMN AI Process
- [ ] Viết test_forecast.py
- [ ] Viết test_slotting.py
- [ ] Viết test_expiry.py
- [ ] Viết test_routing.py
- [ ] Test thủ công trên Odoo

### Tuần 2 (15-21/12)
- [ ] Viết test_api.py
- [ ] Viết test_odoo_integration.py
- [ ] Viết test_full_workflow.py
- [ ] Stress test (500 products)
- [ ] Quay video Demo
- [ ] Viết kịch bản Demo
