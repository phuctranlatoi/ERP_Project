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

# Vietnamese provinces for realistic addresses
PROVINCES = [
    "Hà Nội", "TP. Hồ Chí Minh", "Đà Nẵng", "Hải Phòng", "Cần Thơ",
    "Bình Dương", "Đồng Nai", "Long An", "Bắc Ninh", "Quảng Ninh"
]

PARTNER_TYPES = ["customer", "supplier", "both"]


def generate_partners() -> pd.DataFrame:
    """Generate partners (dealers/suppliers) for Odoo import."""
    data = []
    
    for idx in range(1, NUM_PARTNERS + 1):
        partner_type = random.choice(PARTNER_TYPES)
        province = random.choice(PROVINCES)
        
        data.append({
            "id": f"partner_{idx}",
            "name": f"Đại lý {province} {idx}",
            "ref": f"DL{idx:05d}",
            "street": f"Số {random.randint(1, 500)}, Đường {random.randint(1, 50)}",
            "city": province,
            "phone": f"0{random.randint(3, 9)}{random.randint(10000000, 99999999)}",
            "email": f"daily{idx}@example.com",
            "is_company": True,
            "customer_rank": 1 if partner_type in ["customer", "both"] else 0,
            "supplier_rank": 1 if partner_type in ["supplier", "both"] else 0,
            "credit_limit": random.choice([50000000, 100000000, 200000000, 500000000])
        })
    
    return pd.DataFrame(data)


def export_partners(output_path: str = None):
    """Export partners to CSV."""
    if output_path is None:
        output_path = Path(__file__).parent.parent / "exports" / "partners.csv"
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df = generate_partners()
    df.to_csv(output_path, index=False)
    print(f"Exported {len(df)} partners to {output_path}")
    return df


if __name__ == "__main__":
    export_partners()
