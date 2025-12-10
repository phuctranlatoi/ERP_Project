# -*- coding: utf-8 -*-
"""
Product Model Extension for AI Fields
Owner: M4 - Trọng Khôi
"""
from odoo import models, fields, api


class ProductProduct(models.Model):
    _inherit = 'product.product'
    
    # AI Clustering Fields
    x_ai_cluster = fields.Selection([
        ('A', 'Cluster A - High Frequency'),
        ('B', 'Cluster B - Medium Frequency'),
        ('C', 'Cluster C - Low Frequency'),
    ], string='AI Cluster', help='Product cluster based on sales frequency')
    
    x_recommended_zone = fields.Char(
        string='Recommended Zone',
        help='AI recommended warehouse zone'
    )
    
    # Forecasting Fields
    x_forecast_qty = fields.Float(
        string='Forecast Quantity',
        digits=(12, 2),
        help='AI predicted demand for next period'
    )
    
    x_forecast_date = fields.Date(
        string='Forecast Date',
        help='Date when forecast was generated'
    )
    
    # Sales Frequency
    x_sales_frequency = fields.Selection([
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ], string='Sales Frequency', compute='_compute_sales_frequency', store=True)
    
    x_total_sales_qty = fields.Float(
        string='Total Sales (6 months)',
        compute='_compute_sales_stats',
        store=True
    )
    
    @api.depends('sale_ok')
    def _compute_sales_frequency(self):
        """Compute sales frequency based on historical data."""
        for product in self:
            # Will be updated by AI service
            product.x_sales_frequency = 'medium'
    
    @api.depends('sale_ok')
    def _compute_sales_stats(self):
        """Compute sales statistics."""
        for product in self:
            # Placeholder - will be computed from sale.order.line
            product.x_total_sales_qty = 0.0
    
    def action_run_ai_clustering(self):
        """Trigger AI clustering for selected products."""
        # Call AI service
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'AI Clustering',
                'message': 'Clustering job started. Results will be updated shortly.',
                'type': 'info',
            }
        }
    
    def action_run_ai_forecast(self):
        """Trigger AI forecasting for selected products."""
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'AI Forecasting',
                'message': 'Forecast job started. Results will be updated shortly.',
                'type': 'info',
            }
        }
