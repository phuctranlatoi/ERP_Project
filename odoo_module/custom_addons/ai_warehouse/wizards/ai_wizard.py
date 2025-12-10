# -*- coding: utf-8 -*-
"""
AI Wizard for Manual Operations
Owner: M4 - Trọng Khôi
"""
from odoo import models, fields, api


class AIForecastWizard(models.TransientModel):
    _name = 'ai.forecast.wizard'
    _description = 'AI Forecast Wizard'
    
    product_ids = fields.Many2many(
        'product.product',
        string='Products',
        domain=[('type', '=', 'product')]
    )
    forecast_days = fields.Integer(
        string='Forecast Days',
        default=30
    )
    
    def action_run_forecast(self):
        """Run forecast for selected products."""
        # Get AI config
        config = self.env['ai.warehouse.config'].search([], limit=1)
        if config:
            config.action_run_forecast()
        return {'type': 'ir.actions.act_window_close'}


class AISlottingWizard(models.TransientModel):
    _name = 'ai.slotting.wizard'
    _description = 'AI Slotting Wizard'
    
    n_clusters = fields.Integer(
        string='Number of Clusters',
        default=3,
        help='Number of clusters for ABC analysis'
    )
    
    def action_run_slotting(self):
        """Run slotting analysis."""
        config = self.env['ai.warehouse.config'].search([], limit=1)
        if config:
            config.action_run_slotting()
        return {'type': 'ir.actions.act_window_close'}
