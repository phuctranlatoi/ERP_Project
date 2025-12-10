"""
FEFO Algorithm
Owner: M6 - Hoàng Phúc

First Expiry First Out - Ưu tiên xuất hàng sắp hết hạn trước.
"""
from datetime import date, datetime
from typing import List, Dict, Union, Optional


class FEFOAlgorithm:
    """Thuật toán FEFO cho warehouse picking."""
    
    def sort_by_expiry(
        self, 
        inventory: List[Dict],
        expiry_field: str = 'expiry_date'
    ) -> List[Dict]:
        """
        Sắp xếp inventory theo ngày hết hạn (sớm nhất trước).
        
        Args:
            inventory: Danh sách lots
            expiry_field: Tên field chứa expiry date
            
        Returns:
            List sorted by expiry date ascending
        """
        def parse_date(item):
            exp = item.get(expiry_field)
            if isinstance(exp, str):
                return datetime.strptime(exp, '%Y-%m-%d').date()
            elif isinstance(exp, datetime):
                return exp.date()
            return exp
        
        return sorted(inventory, key=parse_date)
    
    def get_picking_order(
        self, 
        inventory: List[Dict],
        expiry_field: str = 'expiry_date'
    ) -> List[Dict]:
        """
        Lấy thứ tự picking theo FEFO.
        
        Args:
            inventory: Danh sách lots với expiry_date
            expiry_field: Tên field expiry
            
        Returns:
            List với picking_sequence
        """
        sorted_inventory = self.sort_by_expiry(inventory, expiry_field)
        
        for idx, item in enumerate(sorted_inventory, start=1):
            item['picking_sequence'] = idx
            
        return sorted_inventory
    
    def suggest_lots_for_order(
        self,
        product_id: int,
        required_qty: int,
        inventory: List[Dict],
        product_field: str = 'product_id',
        qty_field: str = 'quantity',
        expiry_field: str = 'expiry_date'
    ) -> List[Dict]:
        """
        Gợi ý lots để xuất cho đơn hàng theo FEFO.
        
        Args:
            product_id: Sản phẩm cần xuất
            required_qty: Số lượng cần
            inventory: Tồn kho hiện tại
            product_field: Tên field product ID
            qty_field: Tên field quantity
            expiry_field: Tên field expiry
            
        Returns:
            List of lots to pick với số lượng
        """
        # Filter by product
        product_lots = [
            lot for lot in inventory 
            if lot.get(product_field) == product_id
        ]
        
        if not product_lots:
            return []
        
        # Sort by expiry (FEFO)
        product_lots = self.sort_by_expiry(product_lots, expiry_field)
        
        # Pick lots until required_qty is met
        picks = []
        remaining = required_qty
        
        for lot in product_lots:
            if remaining <= 0:
                break
            
            available = lot.get(qty_field, 0)
            pick_qty = min(available, remaining)
            
            picks.append({
                'lot_id': lot.get('lot_id'),
                'pick_qty': pick_qty,
                'expiry_date': lot.get(expiry_field),
                'location': lot.get('location', ''),
                'remaining_in_lot': available - pick_qty
            })
            
            remaining -= pick_qty
        
        # Check if we have enough
        total_picked = sum(p['pick_qty'] for p in picks)
        if total_picked < required_qty:
            picks.append({
                'warning': f'Không đủ hàng. Cần {required_qty}, có {total_picked}',
                'shortage': required_qty - total_picked
            })
        
        return picks
    
    def suggest_lots_for_multiple_products(
        self,
        order_lines: List[Dict],
        inventory: List[Dict]
    ) -> Dict[int, List[Dict]]:
        """
        Gợi ý lots cho nhiều sản phẩm trong đơn hàng.
        
        Args:
            order_lines: List of {'product_id': int, 'qty': int}
            inventory: Tồn kho
            
        Returns:
            Dict mapping product_id -> list of picks
        """
        result = {}
        
        for line in order_lines:
            product_id = line.get('product_id')
            qty = line.get('qty', 0)
            
            picks = self.suggest_lots_for_order(
                product_id=product_id,
                required_qty=qty,
                inventory=inventory
            )
            
            result[product_id] = picks
        
        return result
    
    def get_expiring_soon(
        self,
        inventory: List[Dict],
        days_threshold: int = 30,
        expiry_field: str = 'expiry_date'
    ) -> List[Dict]:
        """
        Lấy danh sách lots sắp hết hạn.
        
        Args:
            inventory: Tồn kho
            days_threshold: Số ngày coi là "sắp hết hạn"
            expiry_field: Tên field expiry
            
        Returns:
            List lots sắp hết hạn, sorted by expiry
        """
        today = date.today()
        expiring = []
        
        for item in inventory:
            exp = item.get(expiry_field)
            if isinstance(exp, str):
                exp = datetime.strptime(exp, '%Y-%m-%d').date()
            elif isinstance(exp, datetime):
                exp = exp.date()
            
            if exp:
                days_remaining = (exp - today).days
                if days_remaining <= days_threshold:
                    item_copy = item.copy()
                    item_copy['days_remaining'] = days_remaining
                    expiring.append(item_copy)
        
        return self.sort_by_expiry(expiring, expiry_field)
