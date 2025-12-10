# -*- coding: utf-8 -*-
"""
Stock Quant Extension for Expiry Risk
Owner: M4 - Trọng Khôi
"""
from odoo import models, fields, api
from datetime import datetime, timedelta


class StockQuant(models.Model):
    _inherit = 'stock.quant'
    
    x_expiry_risk_score = fields.Float(
        string='Expiry Risk Score',
        compute='_compute_expiry_risk',
        store=True,
        help='Risk score from 0 to 1 (1 = highest risk)'
    )
    
    x_days_to_expiry = fields.Integer(
        string='Days to Expiry',
        compute='_compute_expiry_risk',
        store=True
    )
    
    x_expiry_action = fields.Char(
        string='Recommended Action',
        compute='_compute_expiry_risk',
        store=True
    )
    
    @api.depends('lot_id', 'lot_id.expiration_date')
    def _compute_expiry_risk(self):
        """Compute expiry risk based on lot expiration date."""
        today = fields.Date.today()
        
        for quant in self:
            if quant.lot_id and quant.lot_id.expiration_date:
                expiry_date = quant.lot_id.expiration_date.date() if isinstance(
                    quant.lot_id.expiration_date, datetime
                ) else quant.lot_id.expiration_date
                
                days_remaining = (expiry_date - today).days
                quant.x_days_to_expiry = days_remaining
                
                # Calculate risk score
                if days_remaining <= 0:
                    quant.x_expiry_risk_score = 1.0
                    quant.x_expiry_action = 'HẾT HẠN - Xử lý ngay'
                elif days_remaining <= 7:
                    quant.x_expiry_risk_score = 0.9
                    quant.x_expiry_action = 'Khuyến mãi 50% hoặc chuyển outlet'
                elif days_remaining <= 14:
                    quant.x_expiry_risk_score = 0.7
                    quant.x_expiry_action = 'Khuyến mãi 30%'
                elif days_remaining <= 30:
                    quant.x_expiry_risk_score = 0.4
                    quant.x_expiry_action = 'Ưu tiên xuất trước (FEFO)'
                else:
                    quant.x_expiry_risk_score = 0.2
                    quant.x_expiry_action = 'Theo dõi định kỳ'
            else:
                quant.x_days_to_expiry = 0
                quant.x_expiry_risk_score = 0.0
                quant.x_expiry_action = ''
