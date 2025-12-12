"""
Sales History Data Generator with Seasonal Patterns
Owner: M2 - Thuỳ Trâm
"""
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))
from config.settings import NUM_PRODUCTS, NUM_PARTNERS, HISTORY_MONTHS

import csv
from faker import Faker
import math

# Khởi tạo Faker
fake = Faker('vi_VN')

def get_seasonal_multiplier(month, product_category):
    """
    Tạo hệ số mùa vụ cho xưởng may trung gian P2P
    Đặc điểm: Sản xuất trước mùa 2-3 tháng, đơn hàng lớn, ít biến động
    """
    seasonal_patterns = {
        # Áo thun: Sản xuất trước mùa hè 2-3 tháng (Feb-May)
        'cat_ao_thun': {
            1: 0.8, 2: 1.4, 3: 1.6, 4: 1.5, 5: 1.3, 6: 0.9,
            7: 0.7, 8: 0.6, 9: 0.8, 10: 1.0, 11: 1.1, 12: 1.2
        },
        # Áo polo: Sản xuất trước mùa 2-3 tháng
        'cat_ao_polo': {
            1: 1.0, 2: 1.3, 3: 1.4, 4: 1.2, 5: 1.0, 6: 0.8,
            7: 0.7, 8: 0.8, 9: 1.0, 10: 1.1, 11: 1.2, 12: 1.1
        },
        # Áo sơ mi: Sản xuất trước mùa thu-đông (Jul-Oct)
        'cat_ao_so_mi': {
            1: 0.8, 2: 0.7, 3: 0.8, 4: 0.9, 5: 1.0, 6: 1.1,
            7: 1.4, 8: 1.5, 9: 1.3, 10: 1.2, 11: 0.9, 12: 0.8
        },
        # Quần jean: Sản xuất trước mùa thu-đông (Aug-Nov)
        'cat_quan_jean': {
            1: 0.9, 2: 0.8, 3: 0.9, 4: 1.0, 5: 1.1, 6: 1.2,
            7: 1.3, 8: 1.5, 9: 1.4, 10: 1.3, 11: 1.1, 12: 0.9
        },
        # Quần jogger: Sản xuất trước mùa đông (Sep-Dec)
        'cat_quan_jogger': {
            1: 0.8, 2: 0.7, 3: 0.8, 4: 0.9, 5: 1.0, 6: 1.1,
            7: 1.2, 8: 1.3, 9: 1.5, 10: 1.4, 11: 1.2, 12: 1.0
        },
        # Váy: Sản xuất trước mùa xuân-hè (Jan-Apr)
        'cat_vay': {
            1: 1.5, 2: 1.6, 3: 1.4, 4: 1.3, 5: 1.0, 6: 0.8,
            7: 0.7, 8: 0.8, 9: 1.0, 10: 1.1, 11: 1.2, 12: 1.3
        },
        # Đầm: Sản xuất trước mùa xuân-hè và cuối năm
        'cat_dam': {
            1: 1.4, 2: 1.5, 3: 1.3, 4: 1.2, 5: 1.0, 6: 0.9,
            7: 0.8, 8: 0.9, 9: 1.1, 10: 1.3, 11: 1.4, 12: 1.2
        },
        # Chân váy: Tương tự váy
        'cat_chan_vay': {
            1: 1.4, 2: 1.5, 3: 1.3, 4: 1.2, 5: 1.0, 6: 0.9,
            7: 0.8, 8: 0.9, 9: 1.0, 10: 1.1, 11: 1.2, 12: 1.3
        },
        # Áo hoodie: Sản xuất trước mùa đông (Aug-Nov)
        'cat_ao_hoodie': {
            1: 0.7, 2: 0.6, 3: 0.7, 4: 0.8, 5: 0.9, 6: 1.0,
            7: 1.2, 8: 1.5, 9: 1.6, 10: 1.4, 11: 1.2, 12: 0.9
        },
        # Áo khoác: Sản xuất trước mùa đông (Jul-Oct)
        'cat_ao_khoac': {
            1: 0.6, 2: 0.5, 3: 0.6, 4: 0.7, 5: 0.8, 6: 1.0,
            7: 1.3, 8: 1.6, 9: 1.7, 10: 1.5, 11: 1.2, 12: 0.8
        },
        # Quần tây: Ổn định quanh năm (ít biến động)
        'cat_quan_tay': {
            1: 1.0, 2: 1.0, 3: 1.1, 4: 1.1, 5: 1.0, 6: 1.0,
            7: 1.0, 8: 1.1, 9: 1.1, 10: 1.0, 11: 1.0, 12: 1.0
        },
        # Quần short: Sản xuất trước mùa hè (Feb-May)
        'cat_quan_short': {
            1: 1.2, 2: 1.6, 3: 1.7, 4: 1.5, 5: 1.3, 6: 0.9,
            7: 0.7, 8: 0.6, 9: 0.8, 10: 1.0, 11: 1.1, 12: 1.2
        },
        # Mũ nón: Sản xuất trước mùa hè (Feb-May)
        'cat_mu_non': {
            1: 1.1, 2: 1.4, 3: 1.5, 4: 1.3, 5: 1.2, 6: 0.9,
            7: 0.8, 8: 0.7, 9: 0.9, 10: 1.0, 11: 1.1, 12: 1.2
        },
        # Túi xách: Ổn định, tăng nhẹ cuối năm
        'cat_tui_xach': {
            1: 1.0, 2: 1.0, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0,
            7: 1.0, 8: 1.0, 9: 1.1, 10: 1.2, 11: 1.3, 12: 1.1
        },
        # Thắt lưng: Rất ổn định
        'cat_that_lung': {
            1: 1.0, 2: 1.0, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0,
            7: 1.0, 8: 1.0, 9: 1.0, 10: 1.0, 11: 1.0, 12: 1.0
        },
        # Tất/vớ: Sản xuất trước mùa đông (Aug-Nov)
        'cat_tat_vo': {
            1: 0.8, 2: 0.7, 3: 0.8, 4: 0.9, 5: 1.0, 6: 1.1,
            7: 1.2, 8: 1.4, 9: 1.5, 10: 1.3, 11: 1.1, 12: 0.9
        },
        # Áo len: Sản xuất trước mùa đông (Jul-Oct)
        'cat_ao_len': {
            1: 0.5, 2: 0.4, 3: 0.5, 4: 0.6, 5: 0.7, 6: 0.9,
            7: 1.2, 8: 1.6, 9: 1.8, 10: 1.7, 11: 1.3, 12: 0.8
        },
        # Quần kaki: Ổn định quanh năm
        'cat_quan_kaki': {
            1: 1.0, 2: 1.0, 3: 1.1, 4: 1.1, 5: 1.0, 6: 1.0,
            7: 1.0, 8: 1.1, 9: 1.1, 10: 1.0, 11: 1.0, 12: 1.0
        },
        # Jumpsuit: Sản xuất trước mùa xuân-hè (Jan-Apr)
        'cat_jumpsuit': {
            1: 1.4, 2: 1.5, 3: 1.3, 4: 1.2, 5: 1.0, 6: 0.9,
            7: 0.8, 8: 0.9, 9: 1.0, 10: 1.1, 11: 1.2, 12: 1.3
        }
    }
    
    return seasonal_patterns.get(product_category, {}).get(month, 1.0)

def get_weekly_multiplier(weekday):
    """
    Hệ số theo ngày trong tuần cho xưởng may P2P
    Đặc điểm: Làm việc chủ yếu trong tuần, ít biến động cuối tuần
    """
    # Xưởng may: Ổn định trong tuần, giảm cuối tuần
    weekly_pattern = {
        0: 1.1,  # Thứ 2 - Bắt đầu tuần mới
        1: 1.2,  # Thứ 3 - Cao điểm
        2: 1.2,  # Thứ 4 - Cao điểm  
        3: 1.1,  # Thứ 5 - Ổn định
        4: 1.0,  # Thứ 6 - Chuẩn bị cuối tuần
        5: 0.7,  # Thứ 7 - Giảm
        6: 0.5   # Chủ nhật - Nghỉ
    }
    return weekly_pattern.get(weekday, 1.0)

def generate_sales_history(months=6):
    """
    Tạo lịch sử bán hàng cho 6 tháng gần đây
    """
    
    # Danh sách sản phẩm và category
    products = []
    with open('product_clothing.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append({
                'external_id': row['external_id'],
                'name': row['name'],
                'category': row['categ_id/id'],
                'list_price': float(row['list_price'])
            })
    
    # Danh sách partners
    partners = []
    with open('partners_full_info.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, 1):
            partners.append({
                'external_id': f'partner_{i:03d}',
                'name': row['name'],
                'company_name': row['company_name']
            })
    
    sales_data = []
    order_id = 1
    
    # Tạo dữ liệu cho 6 tháng gần đây
    end_date = datetime.now()
    start_date = end_date - timedelta(days=180)  # 6 tháng
    
    current_date = start_date
    
    while current_date <= end_date:
        # Số đơn hàng trong ngày cho xưởng may (1-4 đơn lớn)
        daily_orders = random.randint(1, 4)
        
        for _ in range(daily_orders):
            # Chọn partner ngẫu nhiên
            partner = random.choice(partners)
            
            # Số sản phẩm trong đơn hàng xưởng may (1-3 loại, số lượng lớn)
            items_count = random.randint(1, 3)
            
            order_total = 0
            order_items = []
            
            for _ in range(items_count):
                product = random.choice(products)
                
                # Áp dụng hệ số mùa vụ
                seasonal_mult = get_seasonal_multiplier(current_date.month, product['category'])
                
                # Áp dụng hệ số ngày trong tuần
                weekly_mult = get_weekly_multiplier(current_date.weekday())
                
                # Số lượng lớn cho xưởng may (50-500 cái/đơn)
                base_qty = random.randint(50, 500)
                adjusted_qty = max(50, int(base_qty * seasonal_mult * weekly_mult))
                
                # Giá sỉ cho xưởng may (giảm 30-50% so với giá lẻ)
                wholesale_discount = random.uniform(0.3, 0.5)
                unit_price = product['list_price'] * (1 - wholesale_discount)
                
                line_total = adjusted_qty * unit_price
                order_total += line_total
                
                # Tạo dòng đơn hàng
                order_items.append({
                    'order_id': f'SO{order_id:06d}',
                    'date_order': current_date.strftime('%Y-%m-%d'),
                    'partner_id': partner['external_id'],
                    'partner_name': partner['name'],
                    'company_name': partner['company_name'],
                    'product_id': product['external_id'],
                    'product_name': product['name'],
                    'product_category': product['category'],
                    'quantity': adjusted_qty,
                    'unit_price': round(unit_price, 0),
                    'line_total': round(line_total, 0),
                    'order_total': round(order_total, 0),
                    'month': current_date.month,
                    'weekday': current_date.weekday(),
                    'seasonal_multiplier': round(seasonal_mult, 2),
                    'weekly_multiplier': round(weekly_mult, 2)
                })
            
            # Cập nhật order_total cho tất cả items trong đơn
            for item in order_items:
                item['order_total'] = round(order_total, 0)
                sales_data.append(item)
            
            order_id += 1
        
        # Chuyển sang ngày tiếp theo
        current_date += timedelta(days=1)
    
    return sales_data

def save_sales_history(sales_data, filename='sales_history_6months.csv'):
    """
    Lưu lịch sử bán hàng vào file CSV
    """
    
    fieldnames = [
        'order_id', 'date_order', 'partner_id', 'partner_name', 'company_name',
        'product_id', 'product_name', 'product_category', 'quantity', 
        'unit_price', 'line_total', 'order_total', 'month', 'weekday',
        'seasonal_multiplier', 'weekly_multiplier'
    ]
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sales_data)
    
    print(f"Đã tạo {len(sales_data)} dòng dữ liệu bán hàng và lưu vào {filename}")

def analyze_patterns(sales_data):
    """
    Phân tích patterns trong dữ liệu
    """
    print("\n=== PHÂN TÍCH PATTERNS BÁN HÀNG ===")
    
    # Phân tích theo tháng
    monthly_sales = {}
    for item in sales_data:
        month = item['month']
        if month not in monthly_sales:
            monthly_sales[month] = 0
        monthly_sales[month] += item['line_total']
    
    print("\n Doanh thu theo tháng:")
    for month in sorted(monthly_sales.keys()):
        print(f"  Tháng {month}: {monthly_sales[month]:,.0f} VND")
    
    # Phân tích theo category
    category_sales = {}
    for item in sales_data:
        cat = item['product_category']
        if cat not in category_sales:
            category_sales[cat] = 0
        category_sales[cat] += item['line_total']
    
    print("\n Top 5 danh mục bán chạy:")
    sorted_cats = sorted(category_sales.items(), key=lambda x: x[1], reverse=True)
    for cat, total in sorted_cats[:5]:
        print(f"  {cat}: {total:,.0f} VND")
    
    # Phân tích theo ngày trong tuần
    weekday_sales = {}
    weekday_names = ['Thứ 2', 'Thứ 3', 'Thứ 4', 'Thứ 5', 'Thứ 6', 'Thứ 7', 'Chủ nhật']
    for item in sales_data:
        wd = item['weekday']
        if wd not in weekday_sales:
            weekday_sales[wd] = 0
        weekday_sales[wd] += item['line_total']
    
    print("\n Doanh thu theo ngày trong tuần:")
    for wd in sorted(weekday_sales.keys()):
        print(f"  {weekday_names[wd]}: {weekday_sales[wd]:,.0f} VND")

def main():
    """
    Hàm chính
    """
    print(" Đang tạo dữ liệu lịch sử bán hàng cho XƯỞNG TRUNG GIAN P2P...")
    print(" Đặc điểm: Đơn hàng lớn, sản xuất trước mùa 2-3 tháng, ít biến động cuối tuần")
    
    # Tạo dữ liệu bán hàng
    sales_data = generate_sales_history(6)
    
    # Lưu vào file CSV
    save_sales_history(sales_data, 'sales_history_factory_p2p.csv')
    
    # Phân tích patterns
    analyze_patterns(sales_data)
    
    print(f"\n Hoàn thành! Đã tạo {len(sales_data)} dòng dữ liệu cho xưởng may P2P.")
    print(" File: sales_history_factory_p2p.csv")
    print(" Patterns: Sản xuất trước mùa, đơn hàng lớn (50-500 cái), giá sỉ")
    print(" Dữ liệu này phù hợp để train AI dự đoán cho xưởng may trung gian.")

if __name__ == "__main__":
    main()