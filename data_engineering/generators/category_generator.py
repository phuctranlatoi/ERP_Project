"""
Category Data Generator
Owner: M2 - Thuỳ Trâm
"""
import pandas as pd
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))
from config.settings import CATEGORIES

#!/usr/bin/env python3
# -*- coding: utf-8 -*-


import csv

def generate_clothing_categories():
    """
    Tạo danh sách danh mục sản phẩm quần áo với cấu trúc phân cấp
    """
    
    categories = [
        # Root category
        {'id': 'cat_root', 'name': 'Quần Áo', 'parent_id': ''},
        
        # Main categories - Level 1
        {'id': 'cat_ao', 'name': 'Áo', 'parent_id': 'cat_root'},
        {'id': 'cat_quan', 'name': 'Quần', 'parent_id': 'cat_root'},
        {'id': 'cat_vay', 'name': 'Váy', 'parent_id': 'cat_root'},
        {'id': 'cat_dam', 'name': 'Đầm', 'parent_id': 'cat_root'},
        {'id': 'cat_chan_vay', 'name': 'Chân Váy', 'parent_id': 'cat_root'},
        {'id': 'cat_jumpsuit', 'name': 'Jumpsuit', 'parent_id': 'cat_root'},
        {'id': 'cat_phu_kien', 'name': 'Phụ Kiện', 'parent_id': 'cat_root'},
        {'id': 'cat_nguyen_lieu', 'name': 'Nguyên Liệu May Mặc', 'parent_id': 'cat_root'},
        
        # Áo subcategories - Level 2
        {'id': 'cat_ao_so_mi', 'name': 'Áo Sơ Mi', 'parent_id': 'cat_ao'},
        {'id': 'cat_ao_thun', 'name': 'Áo Thun', 'parent_id': 'cat_ao'},
        {'id': 'cat_ao_polo', 'name': 'Áo Polo', 'parent_id': 'cat_ao'},
        {'id': 'cat_ao_khoac', 'name': 'Áo Khoác', 'parent_id': 'cat_ao'},
        {'id': 'cat_ao_hoodie', 'name': 'Áo Hoodie', 'parent_id': 'cat_ao'},
        {'id': 'cat_ao_len', 'name': 'Áo Len', 'parent_id': 'cat_ao'},
        
        # Quần subcategories - Level 2
        {'id': 'cat_quan_jean', 'name': 'Quần Jean', 'parent_id': 'cat_quan'},
        {'id': 'cat_quan_tay', 'name': 'Quần Tây', 'parent_id': 'cat_quan'},
        {'id': 'cat_quan_short', 'name': 'Quần Short', 'parent_id': 'cat_quan'},
        {'id': 'cat_quan_jogger', 'name': 'Quần Jogger', 'parent_id': 'cat_quan'},
        {'id': 'cat_quan_kaki', 'name': 'Quần Kaki', 'parent_id': 'cat_quan'},
        
        # Phụ kiện subcategories - Level 2
        {'id': 'cat_mu_non', 'name': 'Mũ Nón', 'parent_id': 'cat_phu_kien'},
        {'id': 'cat_tui_xach', 'name': 'Túi Xách', 'parent_id': 'cat_phu_kien'},
        {'id': 'cat_that_lung', 'name': 'Thắt Lưng', 'parent_id': 'cat_phu_kien'},
        {'id': 'cat_tat_vo', 'name': 'Tất/Vớ', 'parent_id': 'cat_phu_kien'},
    ]
    
    return categories

def save_categories_to_csv(categories, filename='product_categories_clothing.csv'):
    """
    Lưu danh sách danh mục vào file CSV
    """
    
    fieldnames = ['id', 'name', 'parent_id/id']
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for category in categories:
            writer.writerow({
                'id': category['id'],
                'name': category['name'],
                'parent_id/id': category['parent_id']
            })
    
    print(f" Đã tạo {len(categories)} danh mục và lưu vào file {filename}")

def print_category_tree(categories):
    """
    In cây danh mục để xem cấu trúc phân cấp
    """
    
    print("\n CẤU TRÚC CÂY DANH MỤC:")
    
    # Tìm root category
    root_cats = [cat for cat in categories if cat['parent_id'] == '']
    
    def print_level(parent_id, level=0):
        indent = "  " * level
        children = [cat for cat in categories if cat['parent_id'] == parent_id]
        
        for child in children:
            print(f"{indent}├── {child['name']} ({child['id']})")
            print_level(child['id'], level + 1)
    
    for root in root_cats:
        print(f" {root['name']} ({root['id']})")
        print_level(root['id'], 1)

def analyze_categories(categories):
    """
    Phân tích thống kê danh mục
    """
    
    print("\n THỐNG KÊ DANH MỤC:")
    
    # Đếm theo level
    root_count = len([cat for cat in categories if cat['parent_id'] == ''])
    level1_count = len([cat for cat in categories if cat['parent_id'] == 'cat_root'])
    level2_count = len([cat for cat in categories if cat['parent_id'] != '' and cat['parent_id'] != 'cat_root'])
    
    print(f"   Root categories: {root_count}")
    print(f"   Level 1 categories: {level1_count}")
    print(f"   Level 2 categories: {level2_count}")
    print(f"   Tổng cộng: {len(categories)} danh mục")
    
    # Phân tích theo nhóm chính
    main_groups = {}
    for cat in categories:
        if cat['parent_id'] == 'cat_root':
            children = [c for c in categories if c['parent_id'] == cat['id']]
            main_groups[cat['name']] = len(children)
    
    print(f"\n SỐ LƯỢNG DANH MỤC CON:")
    for group, count in main_groups.items():
        print(f"  {group}: {count} danh mục con")

def main():
    """
    Hàm chính
    """
    print(" Đang tạo danh mục sản phẩm quần áo...")
    
    # Tạo danh mục
    categories = generate_clothing_categories()
    
    # Lưu vào file CSV
    save_categories_to_csv(categories)
    
    # In cấu trúc cây
    print_category_tree(categories)
    
    # Phân tích thống kê
    analyze_categories(categories)
    
    

if __name__ == "__main__":
    main()