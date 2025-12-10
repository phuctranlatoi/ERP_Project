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


def generate_products() -> pd.DataFrame:
    """Generate FMCG products for Odoo import."""
    data = []
    
    for idx in range(1, NUM_PRODUCTS + 1):
        brand = random.choice(BRANDS)
        category = random.choice(CATEGORIES)
        
        data.append({
            "id": f"product_{idx}",
            "name": f"{brand} - Product {idx}",
            "default_code": f"SKU{idx:05d}",
            "categ_id": f"category_{CATEGORIES.index(category) + 1}",
            "list_price": round(random.uniform(10000, 500000), -3),
            "standard_price": round(random.uniform(8000, 400000), -3),
            "weight": round(random.uniform(0.1, 5.0), 2),
            "volume": round(random.uniform(0.001, 0.5), 3),
            "type": "product",
            "tracking": random.choice(["none", "lot"]),
            "sale_ok": True,
            "purchase_ok": True,
            # Custom AI fields
            "x_ai_cluster": "",
            "x_forecast_qty": 0,
            "x_sales_frequency": random.choice(["high", "medium", "low"])
        })
    
    return pd.DataFrame(data)


def export_products(output_path: str = None):
    """Export products to CSV."""
    if output_path is None:
        output_path = Path(__file__).parent.parent / "exports" / "products.csv"
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df = generate_products()
    df.to_csv(output_path, index=False)
    print(f"Exported {len(df)} products to {output_path}")
    return df


if __name__ == "__main__":
    export_products()
