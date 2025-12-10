# -*- coding: utf-8 -*-
"""
AI Service Configuration Model
Owner: M4 - Trọng Khôi
"""
from odoo import models, fields, api
import requests
import logging

_logger = logging.getLogger(__name__)


class AIConfig(models.Model):
    _name = 'ai.warehouse.config'
    _description = 'AI Warehouse Configuration'
    
    name = fields.Char(string='Name', default='AI Service Config')
    api_url = fields.Char(
        string='AI Service URL',
        default='http://localhost:8000',
        required=True
    )
    api_timeout = fields.Integer(
        string='API Timeout (seconds)',
        default=30
    )
    auto_sync = fields.Boolean(
        string='Auto Sync',
        default=True,
        help='Automatically sync AI results to products'
    )
    last_sync_date = fields.Datetime(string='Last Sync Date')
    
    def action_test_connection(self):
        """Test connection to AI service."""
        self.ensure_one()
        try:
            response = requests.get(
                f"{self.api_url}/health",
                timeout=self.api_timeout
            )
            if response.status_code == 200:
                return {
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': 'Connection Test',
                        'message': 'Successfully connected to AI Service!',
                        'type': 'success',
                    }
                }
        except Exception as e:
            _logger.error(f"AI Service connection error: {e}")
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Connection Test',
                'message': 'Failed to connect to AI Service!',
                'type': 'danger',
            }
        }
    
    def action_run_forecast(self):
        """Call AI forecast API and update products."""
        self.ensure_one()
        try:
            # Get all products
            products = self.env['product.product'].search([
                ('type', '=', 'product'),
                ('sale_ok', '=', True)
            ])
            
            product_ids = products.ids
            
            response = requests.post(
                f"{self.api_url}/api/v1/forecast",
                json={"product_ids": product_ids, "periods": 30},
                timeout=self.api_timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                # Update products with forecast
                for forecast in data.get('forecasts', []):
                    product = self.env['product.product'].browse(forecast['product_id'])
                    if product.exists():
                        product.write({
                            'x_forecast_qty': forecast['predicted_qty'],
                            'x_forecast_date': fields.Date.today()
                        })
                
                self.last_sync_date = fields.Datetime.now()
                return {'type': 'ir.actions.client', 'tag': 'reload'}
                
        except Exception as e:
            _logger.error(f"Forecast API error: {e}")
            raise
    
    def action_run_slotting(self):
        """Call AI slotting API and update products."""
        self.ensure_one()
        try:
            response = requests.post(
                f"{self.api_url}/api/v1/slotting",
                json={"n_clusters": 3},
                timeout=self.api_timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                for cluster in data.get('clusters', []):
                    product = self.env['product.product'].browse(cluster['product_id'])
                    if product.exists():
                        product.write({
                            'x_ai_cluster': cluster['cluster'],
                            'x_recommended_zone': cluster['recommended_zone']
                        })
                
                self.last_sync_date = fields.Datetime.now()
                return {'type': 'ir.actions.client', 'tag': 'reload'}
                
        except Exception as e:
            _logger.error(f"Slotting API error: {e}")
            raise
