# 📋 M2 - Thuỳ Trâm (Master Data Engineer)

## 🎯 Mục tiêu
Xây dựng bộ dữ liệu giả lập có logic để AI học được.

---

## 📁 CẤU TRÚC FOLDER

```
data_engineering/
├── config/
│   ├── __init__.py
│   └── settings.py          # Cấu hình số lượng, brands, categories
│
├── generators/
│   ├── __init__.py
│   ├── category_generator.py    # Sinh danh mục sản phẩm
│   ├── product_generator.py     # Sinh 500 sản phẩm FMCG
│   ├── partner_generator.py     # Sinh 1000 đại lý
│   ├── sales_history_generator.py  # Sinh lịch sử bán hàng 6 tháng
│   ├── inventory_generator.py   # Sinh tồn kho với Lot/Expiry
│   └── generate_all.py          # Script chạy tất cả
│
├── exports/                 # Output CSV files
│   ├── categories.csv
│   ├── products.csv
│   ├── partners.csv
│   ├── sales_history.csv
│   └── inventory.csv
│
└── TASKS_M2_THUY_TRAM.md
```

---

## 📊 CHI TIẾT CẤU TRÚC DỮ LIỆU

### 1️⃣ categories.csv
```csv
id,name,parent_id,complete_name
category_1,Sữa & Sản phẩm từ sữa,,Sữa & Sản phẩm từ sữa
category_2,Đồ uống,,Đồ uống
category_3,Bánh kẹo,,Bánh kẹo
...
```

| Field | Type | Mô tả |
|-------|------|-------|
| id | string | External ID cho Odoo import |
| name | string | Tên danh mục |
| parent_id | string | ID danh mục cha (để trống nếu root) |
| complete_name | string | Tên đầy đủ |

### 2️⃣ products.csv
```csv
id,name,default_code,categ_id,list_price,standard_price,weight,volume,type,tracking,sale_ok,purchase_ok,x_sales_frequency
product_1,Vinamilk - Sữa tươi 1L,SKU00001,category_1,32000,28000,1.05,0.001,product,lot,True,True,high
product_2,Unilever - Dầu gội 650ml,SKU00002,category_6,89000,75000,0.72,0.00065,product,none,True,True,medium
...
```

| Field | Type | Mô tả |
|-------|------|-------|
| id | string | External ID |
| name | string | Tên sản phẩm (Brand + Tên) |
| default_code | string | Mã SKU (SKU00001-SKU00500) |
| categ_id | string | Link tới category |
| list_price | float | Giá bán (10,000 - 500,000 VND) |
| standard_price | float | Giá vốn (80% giá bán) |
| weight | float | Trọng lượng (kg) |
| volume | float | Thể tích (m³) |
| type | string | Luôn = "product" |
| tracking | string | "lot" hoặc "none" |
| x_sales_frequency | string | "high", "medium", "low" |

### 3️⃣ partners.csv
```csv
id,name,ref,street,city,phone,email,is_company,customer_rank,supplier_rank,credit_limit
partner_1,Đại lý Hà Nội 1,DL00001,Số 123 Đường Láng,Hà Nội,0912345678,daily1@example.com,True,1,0,100000000
partner_2,Đại lý TP.HCM 2,DL00002,Số 456 Nguyễn Huệ,TP. Hồ Chí Minh,0987654321,daily2@example.com,True,1,1,200000000
...
```

| Field | Type | Mô tả |
|-------|------|-------|
| id | string | External ID |
| name | string | Tên đại lý |
| ref | string | Mã đại lý (DL00001-DL01000) |
| street | string | Địa chỉ |
| city | string | Tỉnh/Thành phố VN |
| phone | string | SĐT (09xxxxxxxx) |
| customer_rank | int | 1 = là khách hàng |
| supplier_rank | int | 1 = là nhà cung cấp |
| credit_limit | float | Hạn mức công nợ |

### 4️⃣ sales_history.csv ⭐ QUAN TRỌNG NHẤT
```csv
order_id,date_order,partner_id,product_id,product_uom_qty,price_unit,state
SO000001,2024-06-01,partner_15,product_42,25,32000,done
SO000001,2024-06-01,partner_15,product_88,10,89000,done
SO000002,2024-06-01,partner_203,product_5,50,45000,done
...
```

| Field | Type | Mô tả |
|-------|------|-------|
| order_id | string | Mã đơn hàng |
| date_order | date | Ngày đặt (YYYY-MM-DD) |
| partner_id | string | Link tới partner |
| product_id | string | Link tới product |
| product_uom_qty | int | Số lượng |
| price_unit | float | Đơn giá |
| state | string | "done" (đã hoàn thành) |

#### ⚠️ PATTERN MÙA VỤ (để AI học được):
```python
# Trong sales_history_generator.py
def get_seasonal_multiplier(month):
    if month in [1, 2]:      # Tết
        return 1.5
    elif month in [6, 7, 8]: # Hè
        return 1.3
    elif month in [11, 12]:  # Cuối năm
        return 1.4
    else:
        return 1.0
```

### 5️⃣ inventory.csv (Tồn kho với Lot/Expiry)
```csv
product_id,lot_name,quantity,expiration_date,location_id
product_1,LOT240601-001,100,2025-01-15,stock.stock_location_stock
product_1,LOT240615-002,150,2025-02-20,stock.stock_location_stock
product_5,LOT240701-001,200,2024-12-25,stock.stock_location_stock
...
```

| Field | Type | Mô tả |
|-------|------|-------|
| product_id | string | Link tới product |
| lot_name | string | Mã lô (LOTyymmdd-xxx) |
| quantity | int | Số lượng tồn |
| expiration_date | date | Ngày hết hạn |
| location_id | string | Vị trí kho |

---

## 🔧 COMMANDS

```bash
cd data_engineering

# Cài dependencies
pip install pandas numpy faker

# Chạy từng script
python generators/category_generator.py
python generators/product_generator.py
python generators/partner_generator.py
python generators/sales_history_generator.py

# Chạy tất cả
python generators/generate_all.py
```

---

## ✅ CHECKLIST

### Tuần 1 (09-14/12)
- [ ] Hoàn thành category_generator.py
- [ ] Hoàn thành product_generator.py (500 SP)
- [ ] Hoàn thành partner_generator.py (1000 đại lý)
- [ ] Hoàn thành sales_history_generator.py (6 tháng, có pattern)
- [ ] Import vào Odoo thành công

### Tuần 2 (15-21/12)
- [ ] Tạo inventory_generator.py (Lot/Expiry)
- [ ] Thêm dữ liệu nhiễu (returns, cancellations)
- [ ] Verify dữ liệu với M4, M5, M6
