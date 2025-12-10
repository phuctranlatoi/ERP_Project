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


def generate_seasonal_pattern(base_qty: int, month: int) -> int:
    """Apply seasonal multiplier based on month."""
    # Tet holiday boost (Jan-Feb)
    if month in [1, 2]:
        multiplier = 1.5
    # Summer boost (Jun-Aug)
    elif month in [6, 7, 8]:
        multiplier = 1.3
    # Year-end boost (Nov-Dec)
    elif month in [11, 12]:
        multiplier = 1.4
    else:
        multiplier = 1.0
    
    # Add random noise
    noise = random.uniform(0.8, 1.2)
    return int(base_qty * multiplier * noise)


def generate_sales_history() -> pd.DataFrame:
    """Generate 6 months of sales history with patterns."""
    data = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=HISTORY_MONTHS * 30)
    
    order_id = 1
    current_date = start_date
    
    while current_date <= end_date:
        # Generate 10-30 orders per day
        num_orders = random.randint(10, 30)
        
        for _ in range(num_orders):
            partner_id = random.randint(1, NUM_PARTNERS)
            num_lines = random.randint(1, 10)
            
            for _ in range(num_lines):
                product_id = random.randint(1, NUM_PRODUCTS)
                base_qty = random.randint(5, 100)
                qty = generate_seasonal_pattern(base_qty, current_date.month)
                
                data.append({
                    "order_id": f"SO{order_id:06d}",
                    "date_order": current_date.strftime("%Y-%m-%d"),
                    "partner_id": f"partner_{partner_id}",
                    "product_id": f"product_{product_id}",
                    "product_uom_qty": qty,
                    "price_unit": round(random.uniform(10000, 500000), -3),
                    "state": "done"
                })
            
            order_id += 1
        
        current_date += timedelta(days=1)
    
    return pd.DataFrame(data)


def export_sales_history(output_path: str = None):
    """Export sales history to CSV."""
    if output_path is None:
        output_path = Path(__file__).parent.parent / "exports" / "sales_history.csv"
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df = generate_sales_history()
    df.to_csv(output_path, index=False)
    print(f"Exported {len(df)} sales records to {output_path}")
    return df


if __name__ == "__main__":
    export_sales_history()
