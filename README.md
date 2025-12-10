# AI Warehouse Optimization for ERP (Odoo)

## Project Structure

```
├── data_engineering/      # M2 - Thuỳ Trâm (Master Data)
├── odoo_module/           # M4 - Trọng Khôi (Odoo Technical)
├── ai_services/           # M5, M6 - Hoàng Nhẩn, Hoàng Phúc (AI)
├── tests/                 # M3 - Phát Vĩnh (QA/Testing)
├── docker/                # Shared infrastructure
└── scripts/               # Utility scripts
```

## Team Roles
- M1: Project Manager (Duy Tân)
- M2: Master Data Engineer (Thuỳ Trâm)
- M3: Business Analyst & QA Lead (Phát Vĩnh)
- M4: Odoo Technical Lead (Trọng Khôi)
- M5: AI Developer - Forecasting & Slotting (Hoàng Nhẩn)
- M6: AI Developer - Expiry & Integration (Hoàng Phúc)

## Quick Start

```bash
# 1. Start Odoo with Docker
cd docker && docker-compose up -d

# 2. Install AI dependencies
cd ai_services && pip install -r requirements.txt

# 3. Run AI service
python main.py
```
