"""
Odoo XML-RPC Client for AI Integration
Owner: M6 - Hoàng Phúc
"""
import xmlrpc.client
from typing import List, Dict, Any, Optional
from config import ODOO_URL, ODOO_DB, ODOO_USER, ODOO_PASSWORD


class OdooClient:
    """Client for communicating with Odoo via XML-RPC."""
    
    def __init__(self):
        self.url = ODOO_URL
        self.db = ODOO_DB
        self.username = ODOO_USER
        self.password = ODOO_PASSWORD
        self.uid = None
        self.models = None
    
    def connect(self) -> bool:
        """Establish connection to Odoo."""
        try:
            common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
            self.uid = common.authenticate(self.db, self.username, self.password, {})
            
            if self.uid:
                self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
                return True
            return False
        except Exception as e:
            print(f"Connection error: {e}")
            return False
    
    def search_read(
        self, 
        model: str, 
        domain: List = None, 
        fields: List[str] = None,
        limit: int = None
    ) -> List[Dict]:
        """Search and read records from Odoo."""
        if not self.models:
            self.connect()
        
        domain = domain or []
        fields = fields or []
        
        kwargs = {'fields': fields}
        if limit:
            kwargs['limit'] = limit
        
        return self.models.execute_kw(
            self.db, self.uid, self.password,
            model, 'search_read', [domain], kwargs
        )
    
    def write(self, model: str, ids: List[int], values: Dict) -> bool:
        """Update records in Odoo."""
        if not self.models:
            self.connect()
        
        return self.models.execute_kw(
            self.db, self.uid, self.password,
            model, 'write', [ids, values]
        )
    
    def create(self, model: str, values: Dict) -> int:
        """Create a new record in Odoo."""
        if not self.models:
            self.connect()
        
        return self.models.execute_kw(
            self.db, self.uid, self.password,
            model, 'create', [values]
        )
    
    # ============ Product Methods ============
    def get_products(self, limit: int = 500) -> List[Dict]:
        """Get products with AI-related fields."""
        return self.search_read(
            'product.product',
            [('type', '=', 'product')],
            ['id', 'name', 'default_code', 'categ_id', 
             'x_ai_cluster', 'x_forecast_qty', 'x_sales_frequency'],
            limit
        )
    
    def update_product_cluster(self, product_id: int, cluster: str, zone: str) -> bool:
        """Update product AI cluster assignment."""
        return self.write('product.product', [product_id], {
            'x_ai_cluster': cluster,
            'x_recommended_zone': zone
        })
    
    def update_forecast_qty(self, product_id: int, qty: float) -> bool:
        """Update product forecast quantity."""
        return self.write('product.product', [product_id], {
            'x_forecast_qty': qty
        })
    
    # ============ Sales History Methods ============
    def get_sales_history(self, months: int = 6) -> List[Dict]:
        """Get sales order lines for forecasting."""
        from datetime import datetime, timedelta
        
        start_date = (datetime.now() - timedelta(days=months * 30)).strftime('%Y-%m-%d')
        
        return self.search_read(
            'sale.order.line',
            [
                ('order_id.state', 'in', ['sale', 'done']),
                ('order_id.date_order', '>=', start_date)
            ],
            ['product_id', 'product_uom_qty', 'order_id', 'create_date']
        )
    
    # ============ Inventory Methods ============
    def get_stock_with_lots(self, warehouse_id: Optional[int] = None) -> List[Dict]:
        """Get stock quants with lot/expiry information."""
        domain = [('quantity', '>', 0)]
        if warehouse_id:
            domain.append(('location_id.warehouse_id', '=', warehouse_id))
        
        return self.search_read(
            'stock.quant',
            domain,
            ['product_id', 'lot_id', 'quantity', 'location_id']
        )
    
    def get_lot_expiry(self, lot_ids: List[int]) -> List[Dict]:
        """Get expiry dates for lots."""
        return self.search_read(
            'stock.lot',
            [('id', 'in', lot_ids)],
            ['id', 'name', 'expiration_date', 'product_id']
        )
