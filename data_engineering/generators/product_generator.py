"""
Product Data Generator
Owner: M2 - Thuỳ Trâm
"""
import pandas as pd
import random
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))
from config.settings import NUM_PRODUCTS, BRANDS, CATEGORIES

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv


def generate_clothing_products():
    """
    Tạo danh sách 100 sản phẩm quần áo với thông tin chi tiết
    """
    
    products = []
    
    # Định nghĩa các nhóm sản phẩm với thông tin cơ bản
    product_groups = {
        # Áo Thun (10 sản phẩm)
        'cat_ao_thun': {
            'prefix': 'AT',
            'base_name': 'Áo Thun',
            'colors': ['Trắng Cổ Tròn', 'Đen Cổ Tròn', 'Xám Tiêu', 'Xanh Navy', 'Đỏ Đô', 
                      'Hồng Pastel', 'Vàng Cam', 'Be Nhạt', 'Xanh Lá', 'Tím Nhạt'],
            'list_price': 159000,
            'standard_price': 85000,
            'volume': 0.004,
            'weight': 0.25,
            'count': 10
        },
        
        # Áo Polo (5 sản phẩm)
        'cat_ao_polo': {
            'prefix': 'POLO',
            'base_name': 'Áo Polo',
            'colors': ['Trắng', 'Đen', 'Xanh Navy', 'Xám', 'Đỏ Rượu'],
            'list_price': 229000,
            'standard_price': 135000,
            'volume': 0.005,
            'weight': 0.32,
            'count': 5
        },
        
        # Áo Sơ Mi (5 sản phẩm)
        'cat_ao_so_mi': {
            'prefix': 'SM',
            'base_name': 'Áo Sơ Mi',
            'colors': ['Trắng Oxford', 'Xanh Nhạt', 'Kẻ Sọc', 'Đen Nữ', 'Hồng Nhạt'],
            'list_price': 379000,
            'standard_price': 220000,
            'volume': 0.008,
            'weight': 0.45,
            'count': 5
        },
        
        # Quần Jean (5 sản phẩm)
        'cat_quan_jean': {
            'prefix': 'JEAN',
            'base_name': 'Quần Jean',
            'colors': ['Slim Xanh 30', 'Slim Đen 32', 'Rách Gối 28', 'Bootcut 34', 'Nữ Skinny 26'],
            'list_price': 549000,
            'standard_price': 340000,
            'volume': 0.015,
            'weight': 0.85,
            'count': 5
        },
        
        # Quần Jogger (5 sản phẩm)
        'cat_quan_jogger': {
            'prefix': 'JOG',
            'base_name': 'Quần Jogger',
            'colors': ['Đen Nam', 'Xám Nữ', 'Be', 'Xanh Rêu', 'Hồng'],
            'list_price': 329000,
            'standard_price': 195000,
            'volume': 0.012,
            'weight': 0.65,
            'count': 5
        },
        
        # Váy (5 sản phẩm)
        'cat_vay': {
            'prefix': 'VAY',
            'base_name': 'Váy',
            'colors': ['Maxi Hoa Nhí', 'Chữ A Đen', 'Xòe Midi Xanh', 'Ôm Body Đỏ', 'Maxi Trắng'],
            'list_price': 429000,
            'standard_price': 265000,
            'volume': 0.018,
            'weight': 0.55,
            'count': 5
        },
        
        # Đầm (5 sản phẩm)
        'cat_dam': {
            'prefix': 'DAM',
            'base_name': 'Đầm',
            'colors': ['Suông Đen Dự Tiệc', 'Xòe Hoa Nhí', 'Ôm Đuôi Cá', 'Ngắn Trắng', 'Dài Tiệc Tối'],
            'list_price': 499000,
            'standard_price': 310000,
            'volume': 0.02,
            'weight': 0.65,
            'count': 5
        },
        
        # Chân Váy (5 sản phẩm)
        'cat_chan_vay': {
            'prefix': 'CV',
            'base_name': 'Chân Váy',
            'colors': ['Midi Xòe', 'Bút Chì Đen', 'Jean Ngắn', 'Hoa Nhí', 'Xếp Ly'],
            'list_price': 349000,
            'standard_price': 210000,
            'volume': 0.014,
            'weight': 0.48,
            'count': 5
        },
        
        # Áo Hoodie (5 sản phẩm)
        'cat_ao_hoodie': {
            'prefix': 'HOOD',
            'base_name': 'Áo Hoodie',
            'colors': ['Zip Xám', 'Đen Có Mũ', 'Xanh Navy', 'Nữ Hồng', 'Trẻ Em'],
            'list_price': 429000,
            'standard_price': 260000,
            'volume': 0.025,
            'weight': 0.95,
            'count': 5
        },
        
        # Áo Khoác (8 sản phẩm)
        'cat_ao_khoac': {
            'prefix': 'AK',
            'base_name': 'Áo Khoác',
            'colors': ['Jean Xanh', 'Da Đen', 'Nỉ Xám', 'Gió Đỏ', 'Dù Đen', 'Dạ Nâu', 'Phao Đen', 'Kaki Xanh'],
            'list_price': 599000,
            'standard_price': 360000,
            'volume': 0.03,
            'weight': 1.2,
            'count': 8
        },
        
        # Quần Tây (6 sản phẩm)
        'cat_quan_tay': {
            'prefix': 'QT',
            'base_name': 'Quần Tây',
            'colors': ['Nam Đen', 'Nữ Xám', 'Be Slim', 'Kẻ Sọc', 'Ngắn Hè', 'Ống Suông'],
            'list_price': 449000,
            'standard_price': 270000,
            'volume': 0.012,
            'weight': 0.7,
            'count': 6
        },
        
        # Quần Short (6 sản phẩm)
        'cat_quan_short': {
            'prefix': 'QS',
            'base_name': 'Quần Short',
            'colors': ['Jean Nam', 'Thể Thao Đen', 'Kaki Be', 'Nữ Hồng', 'Trẻ Em', 'Nữ Trắng'],
            'list_price': 199000,
            'standard_price': 120000,
            'volume': 0.008,
            'weight': 0.4,
            'count': 6
        },
        
        # Mũ Nón (6 sản phẩm)
        'cat_mu_non': {
            'prefix': 'MU',
            'base_name': 'Mũ',
            'colors': ['Lưỡi Trai Đen', 'Bucket Trắng', 'Beret Đỏ', 'Nón Cao Bồi', 'Len Xám', 'Nón Len Nữ'],
            'list_price': 129000,
            'standard_price': 70000,
            'volume': 0.005,
            'weight': 0.2,
            'count': 6
        },
        
        # Túi Xách (6 sản phẩm)
        'cat_tui_xach': {
            'prefix': 'TUI',
            'base_name': 'Túi',
            'colors': ['Tote Vải Trắng', 'Xách Da Đen Nữ', 'Đeo Chéo Nâu', 'Balo Thể Thao Đen', 'Ví Da Nam Đen', 'Đeo Hông Đen'],
            'list_price': 299000,
            'standard_price': 180000,
            'volume': 0.006,
            'weight': 0.3,
            'count': 6
        },
        
        # Thắt Lưng (3 sản phẩm)
        'cat_that_lung': {
            'prefix': 'TL',
            'base_name': 'Thắt Lưng',
            'colors': ['Da Đen Nam', 'Vải Xanh', 'Nữ Bạc'],
            'list_price': 149000,
            'standard_price': 90000,
            'volume': 0.002,
            'weight': 0.1,
            'count': 3
        },
        
        # Tất/Vớ (3 sản phẩm)
        'cat_tat_vo': {
            'prefix': 'TAT',
            'base_name': 'Tất',
            'colors': ['Nam Đen Cổ Cao', 'Nữ Màu Sắc', 'Thể Thao Cao Cổ'],
            'list_price': 39000,
            'standard_price': 22000,
            'volume': 0.001,
            'weight': 0.05,
            'count': 3
        },
        
        # Áo Len (6 sản phẩm)
        'cat_ao_len': {
            'prefix': 'AL',
            'base_name': 'Áo Len',
            'colors': ['Cổ Lọ Xám', 'Cardigan Đen', 'Dệt Kim Be', 'Nữ Hồng', 'Trẻ Em', 'Dài Tay Nữ'],
            'list_price': 399000,
            'standard_price': 240000,
            'volume': 0.01,
            'weight': 0.6,
            'count': 6
        },
        
        # Quần Kaki (3 sản phẩm)
        'cat_quan_kaki': {
            'prefix': 'QK',
            'base_name': 'Quần Kaki',
            'colors': ['Nam Xanh Navy', 'Nữ Be', 'Short'],
            'list_price': 399000,
            'standard_price': 240000,
            'volume': 0.012,
            'weight': 0.7,
            'count': 3
        },
        
        # Jumpsuit (3 sản phẩm)
        'cat_jumpsuit': {
            'prefix': 'JS',
            'base_name': 'Jumpsuit',
            'colors': ['Đen Nữ', 'Hoa Nhí', 'Jean'],
            'list_price': 499000,
            'standard_price': 300000,
            'volume': 0.02,
            'weight': 0.8,
            'count': 3
        }
    }
    
    # Tạo sản phẩm
    product_id = 1
    barcode_base = 8935000010000
    
    for category, info in product_groups.items():
        for i in range(info['count']):
            color = info['colors'][i] if i < len(info['colors']) else f"Màu {i+1}"
            
            # Tạo giá ngẫu nhiên với biến động ±20%
            price_variation = random.uniform(0.8, 1.2)
            list_price = int(info['list_price'] * price_variation)
            standard_price = int(info['standard_price'] * price_variation)
            
            # Tạo volume và weight với biến động nhỏ
            volume_variation = random.uniform(0.9, 1.1)
            weight_variation = random.uniform(0.9, 1.1)
            volume = round(info['volume'] * volume_variation, 3)
            weight = round(info['weight'] * weight_variation, 2)
            
            product = {
                'external_id': f"prod_{product_id:03d}",
                'name': f"{info['base_name']} {color}",
                'detailed_type': 'product',
                'default_code': f"{info['prefix']}{i+1:03d}",
                'barcode': str(barcode_base + product_id * 17),  # Tạo barcode unique
                'list_price': list_price,
                'standard_price': standard_price,
                'volume': volume,
                'weight': weight,
                'categ_id/id': category
            }
            
            products.append(product)
            product_id += 1
    
    return products

def save_products_to_csv(products, filename='product_clothing.csv'):
    """
    Lưu danh sách sản phẩm vào file CSV
    """
    
    fieldnames = [
        'external_id', 'name', 'detailed_type', 'default_code', 'barcode',
        'list_price', 'standard_price', 'volume', 'weight', 'categ_id/id'
    ]
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(products)
    
    print(f" Đã tạo {len(products)} sản phẩm và lưu vào file {filename}")

def analyze_products(products):
    """
    Phân tích thống kê sản phẩm
    """
    
    print("\n THỐNG KÊ SẢN PHẨM:")
    
    # Đếm theo danh mục
    category_count = {}
    total_value = 0
    
    for product in products:
        category = product['categ_id/id']
        if category not in category_count:
            category_count[category] = 0
        category_count[category] += 1
        total_value += product['list_price']
    
    print(f" Tổng số sản phẩm: {len(products)}")
    print(f" Tổng giá trị catalog: {total_value:,} VND")
    print(f" Giá trung bình: {total_value//len(products):,} VND")
    
    print(f"\n📈SỐ LƯỢNG THEO DANH MỤC:")
    for category, count in sorted(category_count.items()):
        category_name = category.replace('cat_', '').replace('_', ' ').title()
        print(f"  {category_name}: {count} sản phẩm")
    
    # Phân tích giá
    prices = [p['list_price'] for p in products]
    print(f"\n💲 PHÂN TÍCH GIÁ:")
    print(f"  Giá thấp nhất: {min(prices):,} VND")
    print(f"  Giá cao nhất: {max(prices):,} VND")
    print(f"  Giá trung bình: {sum(prices)//len(prices):,} VND")



def main():
    """
    Hàm chính
    """
    print(" Đang tạo danh sách sản phẩm quần áo...")
    
    # Tạo sản phẩm
    products = generate_clothing_products()
    
    # Lưu vào file CSV
    save_products_to_csv(products)
    
    # Phân tích thống kê
    analyze_products(products)
    


if __name__ == "__main__":
    main()