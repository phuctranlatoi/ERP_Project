"""
Inventory Data Generator with Lot/Expiry
Owner: M2 - Thuỳ Trâm
"""
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))
from config.settings import NUM_PRODUCTS


# Locations trong kho
LOCATIONS = [
    "Zone A/A1", "Zone A/A2", "Zone A/A3", "Zone A/A4",
    "Zone B/B1", "Zone B/B2", "Zone B/B3", "Zone B/B4",
    "Zone C/C1", "Zone C/C2", "Zone C/C3", "Zone C/C4",
]


def generate_inventory() -> pd.DataFrame:
    """Generate inventory with Lot/Expiry for Odoo import."""
    data = []
    today = datetime.now().date()
    lot_counter = 1
    
    # Tạo 2-5 lots cho mỗi product
    for product_idx in range(1, min(NUM_PRODUCTS + 1, 101)):  # Giới hạn 100 SP có lot
        num_lots = random.randint(2, 5)
        
        for _ in range(num_lots):
            # Ngày nhập kho (trong 3 tháng qua)
            receipt_date = today - timedelta(days=random.randint(1, 90))
            
            # Ngày hết hạn (30-180 ngày từ ngày nhập)
            shelf_life = random.randint(30, 180)
            expiry_date = receipt_date + timedelta(days=shelf_life)
            
            # Tạo một số lots sắp hết hạn để test
            if random.random() < 0.2:  # 20% lots sắp hết hạn
                expiry_date = today + timedelta(days=random.randint(1, 30))
            
            data.append({
                "product_id": f"product_{product_idx}",
                "lot_name": f"LOT{receipt_date.strftime('%y%m%d')}-{lot_counter:04d}",
                "quantity": random.randint(50, 500),
                "expiration_date": expiry_date.strftime("%Y-%m-%d"),
                "location_id": random.choice(LOCATIONS),
                "receipt_date": receipt_date.strftime("%Y-%m-%d")
            })
            lot_counter += 1
    
    return pd.DataFrame(data)


def export_inventory(output_path: str = None):
    """Export inventory to CSV."""
    if output_path is None:
        output_path = Path(__file__).parent.parent / "exports" / "inventory.csv"
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df = generate_inventory()
    df.to_csv(output_path, index=False)
    print(f"Exported {len(df)} inventory records to {output_path}")
    return df


if __name__ == "__main__":
    export_inventory()
