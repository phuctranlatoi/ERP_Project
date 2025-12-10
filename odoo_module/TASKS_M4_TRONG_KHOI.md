# 📋 M4 - Trọng Khôi (Odoo Technical Lead)

## 🎯 Mục tiêu
Cấu hình Odoo, tạo custom module, mở API cho AI.

---

## 📁 CẤU TRÚC FOLDER

```
odoo_module/
├── custom_addons/
│   └── ai_warehouse/                # Module chính
│       ├── __init__.py
│       ├── __manifest__.py          # Khai báo module
│       │
│       ├── models/                  # Python models
│       │   ├── __init__.py
│       │   ├── product_product.py   # Extend Product với AI fields
│       │   ├── stock_quant.py       # Extend Stock với Expiry Risk
│       │   └── ai_config.py         # Cấu hình AI Service
│       │
│       ├── views/                   # XML views
│       │   ├── product_views.xml    # Form/Tree view cho Product
│       │   ├── stock_views.xml      # View cho Stock Quant
│       │   ├── dashboard_views.xml  # AI Config dashboard
│       │   └── menu_views.xml       # Menu items
│       │
│       ├── data/                    # Default data
│       │   ├── ir_cron_data.xml     # Scheduled jobs
│       │   └── server_actions.xml   # Server actions gọi AI
│       │
│       ├── security/
│       │   └── ir.model.access.csv  # Phân quyền
│       │
│       ├── wizards/                 # Transient models
│       │   ├── __init__.py
│       │   └── ai_wizard.py         # Wizard chạy AI thủ công
│       │
│       └── static/
│           └── description/
│               └── icon.png         # Icon module
│
├── config/
│   └── odoo.conf                    # Odoo config file
│
└── TASKS_M4_TRONG_KHOI.md
```

---

## 📊 CHI TIẾT CÁC FILE

### 1️⃣ __manifest__.py
```python
{
    'name': 'AI Warehouse Optimization',
    'version': '17.0.1.0.0',
    'depends': ['base', 'stock', 'sale_management', 'purchase', 'product_expiry'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_views.xml',
        'views/stock_views.xml',
        'views/dashboard_views.xml',
        'views/menu_views.xml',
        'data/ir_cron_data.xml',
        'data/server_actions.xml',
    ],
}
```

### 2️⃣ models/product_product.py - Custom Fields
```python
class ProductProduct(models.Model):
    _inherit = 'product.product'
    
    # AI Clustering
    x_ai_cluster = fields.Selection([
        ('A', 'Cluster A - High Frequency'),
        ('B', 'Cluster B - Medium Frequency'),
        ('C', 'Cluster C - Low Frequency'),
    ])
    x_recommended_zone = fields.Char()
    
    # Forecasting
    x_forecast_qty = fields.Float()
    x_forecast_date = fields.Date()
    
    # Sales stats
    x_sales_frequency = fields.Selection([
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ])
```

### 3️⃣ models/stock_quant.py - Expiry Risk
```python
class StockQuant(models.Model):
    _inherit = 'stock.quant'
    
    x_expiry_risk_score = fields.Float(compute='_compute_expiry_risk')
    x_days_to_expiry = fields.Integer(compute='_compute_expiry_risk')
    x_expiry_action = fields.Char(compute='_compute_expiry_risk')
```

### 4️⃣ models/ai_config.py - AI Service Config
```python
class AIConfig(models.Model):
    _name = 'ai.warehouse.config'
    
    api_url = fields.Char(default='http://localhost:8000')
    api_timeout = fields.Integer(default=30)
    auto_sync = fields.Boolean(default=True)
    
    def action_test_connection(self):
        # Test kết nối AI service
        
    def action_run_forecast(self):
        # Gọi API /api/v1/forecast
        
    def action_run_slotting(self):
        # Gọi API /api/v1/slotting
```

### 5️⃣ data/ir_cron_data.xml - Scheduled Jobs
```xml
<!-- Chạy Forecast hàng đêm -->
<record id="ir_cron_ai_forecast" model="ir.cron">
    <field name="name">AI: Daily Forecast</field>
    <field name="interval_number">1</field>
    <field name="interval_type">days</field>
</record>

<!-- Chạy Slotting hàng tuần -->
<record id="ir_cron_ai_slotting" model="ir.cron">
    <field name="name">AI: Weekly Slotting</field>
    <field name="interval_number">7</field>
    <field name="interval_type">days</field>
</record>
```

---

## 🗄️ WAREHOUSE LOCATIONS

Cần tạo trong Odoo:
```
Warehouse/
├── Stock/
│   ├── Zone A/          # Gần cửa xuất (High frequency)
│   │   ├── A1
│   │   ├── A2
│   │   ├── A3
│   │   └── A4
│   ├── Zone B/          # Giữa kho (Medium frequency)
│   │   ├── B1
│   │   ├── B2
│   │   ├── B3
│   │   └── B4
│   └── Zone C/          # Cuối kho (Low frequency)
│       ├── C1
│       ├── C2
│       ├── C3
│       └── C4
```

---

## 🔧 COMMANDS

```bash
# Start Docker
cd docker && docker-compose up -d

# Xem logs
docker-compose logs -f odoo

# Restart sau khi sửa code
docker-compose restart odoo

# Test XML-RPC connection
python -c "
import xmlrpc.client
common = xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/common')
uid = common.authenticate('odoo_warehouse', 'admin', 'admin', {})
print(f'Connected! UID: {uid}')
"
```

---

## ✅ CHECKLIST

### Tuần 1 (09-14/12)
- [ ] Cài Odoo 17 Docker
- [ ] Cài modules: Sales, Purchase, Stock, product_expiry
- [ ] Tạo Warehouse Locations (Zone A, B, C)
- [ ] Hoàn thành product_product.py
- [ ] Hoàn thành stock_quant.py
- [ ] Test XML-RPC connection

### Tuần 2 (15-21/12)
- [ ] Hoàn thành ai_config.py
- [ ] Tạo Server Actions gọi AI
- [ ] Tạo Cron Jobs
- [ ] Tạo Dashboard views
- [ ] Test tích hợp với AI service
