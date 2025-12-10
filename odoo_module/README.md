# Odoo Custom Module (M4 - Trọng Khôi)

## Responsibilities
- Configure Odoo Warehouse, Locations, Routes
- Create custom fields for AI integration
- Build Server Actions to call AI APIs
- Create Dashboard views

## Structure
```
├── custom_addons/
│   └── ai_warehouse/        # Main custom module
│       ├── models/          # Python models
│       ├── views/           # XML views
│       ├── data/            # Default data
│       ├── security/        # Access rights
│       └── wizards/         # Transient models
└── config/                  # Odoo configuration
```

## Installation
1. Copy `custom_addons/ai_warehouse` to Odoo addons path
2. Update Apps List in Odoo
3. Install "AI Warehouse Optimization" module
