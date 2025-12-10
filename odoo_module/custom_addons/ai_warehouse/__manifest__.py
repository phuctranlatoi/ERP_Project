# -*- coding: utf-8 -*-
{
    'name': 'AI Warehouse Optimization',
    'version': '17.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'AI-powered warehouse optimization for ERP',
    'description': """
        AI Warehouse Optimization Module
        ================================
        - Demand Forecasting (Prophet)
        - Product Slotting (K-Means ABC Analysis)
        - Expiry Risk Management (FEFO)
        - Route Optimization (Genetic Algorithm)
        
        Owner: M4 - Trọng Khôi
    """,
    'author': 'AI Warehouse Team',
    'depends': [
        'base',
        'stock',
        'sale_management',
        'purchase',
        'product_expiry',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/product_views.xml',
        'views/stock_views.xml',
        'views/dashboard_views.xml',
        'views/menu_views.xml',
        'data/ir_cron_data.xml',
        'data/server_actions.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
