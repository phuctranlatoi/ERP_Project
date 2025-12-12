"""
Partner (Customer/Supplier) Data Generator
Owner: M2 - Thuỳ Trâm
"""
import pandas as pd
import random
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))
from config.settings import NUM_PARTNERS

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script tạo dữ liệu Partners (Đại lý) cho Odoo
Sử dụng thư viện Faker để tạo dữ liệu thực tế với đầy đủ thông tin
"""

import csv
from faker import Faker

# Khởi tạo Faker với locale Việt Nam
fake = Faker('vi_VN')

def generate_partners(num_partners=10):
    """Tạo danh sách Partners với thông tin đầy đủ"""
    
    partners = []
    
    # Danh sách các loại hình kinh doanh phổ biến
    business_types = [
        "Cửa hàng thời trang",
        "Showroom quần áo", 
        "Cửa hàng bán lẻ",
        "Đại lý phân phối",
        "Cửa hàng thời trang nam",
        "Cửa hàng thời trang nữ",
        "Shop online",
        "Cửa hàng thời trang trẻ em",
        "Boutique",
        "Cửa hàng đồ công sở"
    ]
    
    # Mapping thành phố và tỉnh/thành phố (để trống state_id để tránh lỗi)
    city_state_mapping = {
        "Hồ Chí Minh": ("Hồ Chí Minh", ""),
        "Hà Nội": ("Hà Nội", ""), 
        "Đà Nẵng": ("Đà Nẵng", ""),
        "Hải Phòng": ("Hải Phòng", ""),
        "Cần Thơ": ("Cần Thơ", ""),
        "Biên Hòa": ("Biên Hòa", ""),
        "Nha Trang": ("Nha Trang", ""),
        "Huế": ("Huế", ""),
        "Vũng Tàu": ("Vũng Tàu", ""),
        "Buôn Ma Thuột": ("Buôn Ma Thuột", "")
    }
    
    # Danh sách ngân hàng Việt Nam với External ID
    # Format: (Tên hiển thị, External ID trong Odoo)
    banks = [
        ("Ngân hàng TMCP Ngoại thương Việt Nam", "base.bank_vietcombank"),
        ("Ngân hàng Đầu tư và Phát triển Việt Nam", "base.bank_bidv"),
        ("Ngân hàng Công thương Việt Nam", "base.bank_vietinbank"),
        ("Ngân hàng Nông nghiệp và Phát triển Nông thôn", "base.bank_agribank"),
        ("Ngân hàng TMCP Kỹ thương Việt Nam", "base.bank_techcombank"),
        ("Ngân hàng TMCP Quân đội", "base.bank_mb"),
        ("Ngân hàng TMCP Á Châu", "base.bank_acb"),
        ("Ngân hàng TMCP Việt Nam Thịnh vượng", "base.bank_vpbank"),
        ("Ngân hàng TMCP Sài Gòn Thương tín", "base.bank_sacombank"),
        ("Ngân hàng TMCP Phát triển Thành phố Hồ Chí Minh", "base.bank_hdbank"),
        ("Ngân hàng TMCP Phương Đông", "base.bank_ocb"),
        ("Ngân hàng TMCP Tiên Phong", "base.bank_tpbank")
    ]
    
    for i in range(1, num_partners + 1):
        # Tạo tên công ty/cửa hàng
        business_type = random.choice(business_types)
        company_name = f"{business_type} {fake.company()}"
        
        # Tạo thông tin liên hệ
        contact_name = fake.name()
        phone = fake.phone_number()
        mobile = fake.phone_number()
        email = fake.email()
        
        # Tạo địa chỉ thực tế
        city_key = random.choice(list(city_state_mapping.keys()))
        city, state_id = city_state_mapping[city_key]
        street = fake.street_address()
        street2 = f"Phường {random.randint(1, 20)}, Quận {random.randint(1, 12)}"
        zip_code = f"{random.randint(10000, 99999)}"
        
        # Tạo mã thuế (MST) giả lập
        tax_id = f"{random.randint(1000000000, 9999999999)}"
        
        # Tạo thông tin ngân hàng
        bank_display_name, bank_external_id = random.choice(banks)
        account_number = f"{random.randint(1000000000, 9999999999999)}"
        
        partner = {
            'name': contact_name,
            'is_company': 'TRUE',
            'company_name': company_name,
            'country_id': 'VN',
            'state_id': state_id,
            'zip': zip_code,
            'city': city,
            'street': street,
            'street2': street2,
            'phone': phone,
            'mobile': mobile,
            'email': email,
            'vat': tax_id,
            'bank_ids/bank': bank_external_id,
            'bank_ids/acc_number': account_number
        }
        
        partners.append(partner)
    
    return partners

def save_to_csv(partners, filename='partners_full_info.csv'):
    """Lưu danh sách partners vào file CSV với đầy đủ thông tin"""
    
    fieldnames = [
        'name', 'is_company', 'company_name', 'country_id', 'state_id', 
        'zip', 'city', 'street', 'street2', 'phone', 'mobile', 
        'email', 'vat', 'bank_ids/bank', 'bank_ids/acc_number'
    ]
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(partners)
    
    print(f"Đã tạo {len(partners)} partners và lưu vào file {filename}")

def main():
    """Hàm chính"""
    print("Đang tạo dữ liệu Partners cho xưởng quần áo...")
    
    # Tạo 10 partners
    partners = generate_partners(10)
    
    # Lưu vào file CSV
    save_to_csv(partners)
    
    # In thông tin một vài partners mẫu
    print("\n=== THÔNG TIN MỘT SỐ PARTNERS MẪU ===")
    for i, partner in enumerate(partners[:3], 1):
        print(f"\nPartner {i}:")
        print(f"  Tên liên hệ: {partner['name']}")
        print(f"  Công ty: {partner['company_name']}")
        print(f"  Địa chỉ: {partner['street']}, {partner['street2']}")
        print(f"  Thành phố: {partner['city']}, Mã bưu điện: {partner['zip']}")
        print(f"  Điện thoại: {partner['phone']} | Di động: {partner['mobile']}")
        print(f"  Email: {partner['email']}")
        print(f"  MST: {partner['vat']}")
        print(f"  Ngân hàng: {partner['bank_ids/bank']} - STK: {partner['bank_ids/acc_number']}")

if __name__ == "__main__":
    main()
