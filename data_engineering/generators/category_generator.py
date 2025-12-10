"""
Category Data Generator
Owner: M2 - Thuỳ Trâm
"""
import pandas as pd
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))
from config.settings import CATEGORIES


def generate_categories() -> pd.DataFrame:
    """Generate product categories for Odoo import."""
    data = []
    for idx, cat_name in enumerate(CATEGORIES, start=1):
        data.append({
            "id": f"category_{idx}",
            "name": cat_name,
            "parent_id": "",
            "complete_name": cat_name
        })
    return pd.DataFrame(data)


def export_categories(output_path: str = None):
    """Export categories to CSV."""
    if output_path is None:
        output_path = Path(__file__).parent.parent / "exports" / "categories.csv"
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df = generate_categories()
    df.to_csv(output_path, index=False)
    print(f"Exported {len(df)} categories to {output_path}")
    return df


if __name__ == "__main__":
    export_categories()
