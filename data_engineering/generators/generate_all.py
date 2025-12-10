"""
Master Script to Generate All Data
Owner: M2 - Thuỳ Trâm
"""
from category_generator import export_categories
from product_generator import export_products
from partner_generator import export_partners
from sales_history_generator import export_sales_history
from inventory_generator import export_inventory


def main():
    print("=" * 50)
    print("Starting Data Generation...")
    print("=" * 50)
    
    print("\n[1/5] Generating Categories...")
    export_categories()
    
    print("\n[2/5] Generating Products...")
    export_products()
    
    print("\n[3/5] Generating Partners...")
    export_partners()
    
    print("\n[4/5] Generating Sales History...")
    export_sales_history()
    
    print("\n[5/5] Generating Inventory with Lot/Expiry...")
    export_inventory()
    
    print("\n" + "=" * 50)
    print("Data Generation Complete!")
    print("Check exports/ folder for CSV files")
    print("=" * 50)


if __name__ == "__main__":
    main()
