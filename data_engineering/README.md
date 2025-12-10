# Data Engineering Module (M2 - Thuỳ Trâm)

## Responsibilities
- Generate master data (Products, Partners, Categories)
- Create sales history with seasonal patterns
- Export CSV/Excel files for Odoo import

## Structure
```
├── generators/          # Data generation scripts
├── samples/             # Sample CSV files
├── exports/             # Generated data for import
└── config/              # Data generation configs
```

## Usage
```bash
python generators/generate_all.py
```
