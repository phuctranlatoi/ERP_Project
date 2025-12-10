# AI Services Module

## Owners
- M5 - Hoàng Nhẩn: Forecasting & Slotting (K-Means)
- M6 - Hoàng Phúc: Expiry Risk & Odoo Integration

## Structure
```
├── features/
│   ├── forecasting/     # M5 - Demand forecasting (Prophet)
│   ├── slotting/        # M5 - Product clustering (K-Means)
│   ├── expiry/          # M6 - Expiry risk scoring
│   └── routing/         # M6 - Warehouse route optimization (GA)
├── integrations/        # M6 - Odoo API integration
├── models/              # Trained model files (.pkl, .h5)
└── api/                 # FastAPI endpoints
```

## Run Service
```bash
pip install -r requirements.txt
python main.py
```

## API Endpoints
- POST /api/v1/forecast - Demand forecasting
- POST /api/v1/slotting - Product clustering
- POST /api/v1/expiry - Expiry risk analysis
- POST /api/v1/routing - Route optimization
