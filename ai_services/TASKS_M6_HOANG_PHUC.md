# 📋 M6 - Hoàng Phúc (AI Developer - Expiry & Integration)

## 🎯 Mục tiêu
Xây dựng thuật toán FEFO, Route Optimization (GA), và tích hợp AI ↔ Odoo.

---

## 📁 CẤU TRÚC FOLDER

```
ai_services/
├── features/
│   ├── __init__.py
│   │
│   ├── expiry/                      # 👈 FOLDER CỦA BẠN
│   │   ├── __init__.py
│   │   ├── expiry_service.py        # Service chính
│   │   ├── risk_calculator.py       # Tính Risk Score
│   │   └── fefo_algorithm.py        # Thuật toán FEFO
│   │
│   └── routing/                     # 👈 FOLDER CỦA BẠN
│       ├── __init__.py
│       ├── routing_service.py       # Service chính
│       ├── genetic_algorithm.py     # GA implementation
│       └── warehouse_layout.py      # Định nghĩa layout kho
│
├── integrations/                    # 👈 FOLDER CỦA BẠN
│   ├── __init__.py
│   ├── odoo_client.py               # XML-RPC client
│   └── sync_service.py              # Đồng bộ AI → Odoo
│
├── api/routes/
│   ├── expiry.py                    # 👈 API endpoint của bạn
│   └── routing.py                   # 👈 API endpoint của bạn
│
└── TASKS_M6_HOANG_PHUC.md
```

---

## 📊 FEATURE 3: EXPIRY RISK ANALYSIS (FEFO)

### Input Data Format (từ Odoo)
```python
# Inventory với Lot/Expiry
inventory = [
    {
        "product_id": 1,
        "lot_id": "LOT240601-001",
        "quantity": 100,
        "expiry_date": "2025-01-15",
        "location": "Zone A/A1"
    },
    ...
]
```

### Output Format
```python
{
    "success": True,
    "at_risk_items": [
        {
            "product_id": 1,
            "lot_id": "LOT240601-001",
            "expiry_date": "2025-01-15",
            "days_remaining": 5,
            "risk_score": 0.9,
            "recommended_action": "Khuyến mãi 50% hoặc chuyển outlet"
        },
        ...
    ]
}
```

### File: features/expiry/risk_calculator.py
```python
from datetime import datetime, date

class RiskCalculator:
    """Tính Risk Score dựa trên ngày hết hạn."""
    
    # Ngưỡng risk
    THRESHOLDS = {
        "critical": 7,    # <= 7 ngày
        "high": 14,       # <= 14 ngày
        "medium": 30,     # <= 30 ngày
        "low": 60         # <= 60 ngày
    }
    
    # Hành động khuyến nghị
    ACTIONS = {
        "critical": "Khuyến mãi 50% hoặc chuyển outlet",
        "high": "Khuyến mãi 30%",
        "medium": "Ưu tiên xuất trước (FEFO)",
        "low": "Theo dõi định kỳ"
    }
    
    def calculate_risk_score(self, expiry_date: date) -> float:
        """
        Tính risk score từ 0 đến 1.
        
        Args:
            expiry_date: Ngày hết hạn
            
        Returns:
            float: Risk score (1 = cao nhất)
        """
        today = date.today()
        days_remaining = (expiry_date - today).days
        
        if days_remaining <= 0:
            return 1.0  # Đã hết hạn
        elif days_remaining <= self.THRESHOLDS["critical"]:
            return 0.9
        elif days_remaining <= self.THRESHOLDS["high"]:
            return 0.7
        elif days_remaining <= self.THRESHOLDS["medium"]:
            return 0.4
        elif days_remaining <= self.THRESHOLDS["low"]:
            return 0.2
        else:
            return 0.1
    
    def get_recommended_action(self, days_remaining: int) -> str:
        """Lấy hành động khuyến nghị."""
        if days_remaining <= self.THRESHOLDS["critical"]:
            return self.ACTIONS["critical"]
        elif days_remaining <= self.THRESHOLDS["high"]:
            return self.ACTIONS["high"]
        elif days_remaining <= self.THRESHOLDS["medium"]:
            return self.ACTIONS["medium"]
        else:
            return self.ACTIONS["low"]
```

### File: features/expiry/fefo_algorithm.py
```python
class FEFOAlgorithm:
    """First Expiry First Out - Ưu tiên xuất hàng sắp hết hạn."""
    
    def get_picking_order(self, inventory: List[dict]) -> List[dict]:
        """
        Sắp xếp thứ tự picking theo FEFO.
        
        Args:
            inventory: Danh sách lots với expiry_date
            
        Returns:
            List sorted by expiry_date (sớm nhất trước)
        """
        # Sort by expiry date
        sorted_inventory = sorted(
            inventory,
            key=lambda x: x['expiry_date']
        )
        
        # Add picking sequence
        for idx, item in enumerate(sorted_inventory, start=1):
            item['picking_sequence'] = idx
            
        return sorted_inventory
    
    def suggest_lot_for_order(
        self, 
        product_id: int, 
        required_qty: int,
        inventory: List[dict]
    ) -> List[dict]:
        """
        Gợi ý lots để xuất cho đơn hàng.
        
        Args:
            product_id: Sản phẩm cần xuất
            required_qty: Số lượng cần
            inventory: Tồn kho hiện tại
            
        Returns:
            List of lots to pick (FEFO order)
        """
        # Filter by product
        product_lots = [
            lot for lot in inventory 
            if lot['product_id'] == product_id
        ]
        
        # Sort by expiry (FEFO)
        product_lots = sorted(product_lots, key=lambda x: x['expiry_date'])
        
        # Pick lots until required_qty is met
        picks = []
        remaining = required_qty
        
        for lot in product_lots:
            if remaining <= 0:
                break
                
            pick_qty = min(lot['quantity'], remaining)
            picks.append({
                'lot_id': lot['lot_id'],
                'pick_qty': pick_qty,
                'expiry_date': lot['expiry_date']
            })
            remaining -= pick_qty
            
        return picks
```

### File: features/expiry/expiry_service.py
```python
class ExpiryService:
    """Service chính cho Expiry Risk Analysis."""
    
    def __init__(self):
        self.risk_calculator = RiskCalculator()
        self.fefo = FEFOAlgorithm()
        
    def analyze_risk(
        self, 
        warehouse_id: int = None,
        days_threshold: int = 30
    ) -> List[dict]:
        """Phân tích risk cho inventory."""
        inventory = self._load_inventory(warehouse_id)
        
        results = []
        today = date.today()
        
        for item in inventory:
            expiry_date = item['expiry_date']
            days_remaining = (expiry_date - today).days
            
            if days_remaining <= days_threshold:
                risk_score = self.risk_calculator.calculate_risk_score(expiry_date)
                action = self.risk_calculator.get_recommended_action(days_remaining)
                
                results.append({
                    "product_id": item['product_id'],
                    "lot_id": item['lot_id'],
                    "expiry_date": expiry_date,
                    "days_remaining": days_remaining,
                    "risk_score": risk_score,
                    "recommended_action": action
                })
        
        # Sort by risk (highest first)
        results.sort(key=lambda x: x['risk_score'], reverse=True)
        return results
    
    def get_fefo_order(self) -> dict:
        """Lấy thứ tự picking theo FEFO."""
        inventory = self._load_inventory()
        fefo_order = self.fefo.get_picking_order(inventory)
        
        return {
            "success": True,
            "fefo_order": fefo_order,
            "total_lots": len(fefo_order)
        }
```

---

## 📊 FEATURE 4: ROUTE OPTIMIZATION (Genetic Algorithm)

### Warehouse Layout
```
        Dispatch
           ↓
    ┌──────────────┐
    │ A1  A2  A3  A4 │  ← Zone A (High freq)
    │ B1  B2  B3  B4 │  ← Zone B (Medium freq)
    │ C1  C2  C3  C4 │  ← Zone C (Low freq)
    │ D1  D2  D3  D4 │
    └──────────────┘
```

### Input Format
```python
{
    "picking_list": [1, 5, 12, 8, 3]  # Product IDs to pick
}
```

### Output Format
```python
{
    "success": True,
    "optimized_route": [
        {"sequence": 1, "location": "A1", "product_id": 1},
        {"sequence": 2, "location": "A3", "product_id": 3},
        {"sequence": 3, "location": "B2", "product_id": 5},
        {"sequence": 4, "location": "C1", "product_id": 8},
        {"sequence": 5, "location": "D4", "product_id": 12}
    ],
    "estimated_time_saved": 25.5  # % so với route gốc
}
```

### File: features/routing/warehouse_layout.py
```python
class WarehouseLayout:
    """Định nghĩa layout kho và tính khoảng cách."""
    
    # Grid layout (row, col)
    LOCATIONS = {
        "A1": (0, 0), "A2": (0, 1), "A3": (0, 2), "A4": (0, 3),
        "B1": (1, 0), "B2": (1, 1), "B3": (1, 2), "B4": (1, 3),
        "C1": (2, 0), "C2": (2, 1), "C3": (2, 2), "C4": (2, 3),
        "D1": (3, 0), "D2": (3, 1), "D3": (3, 2), "D4": (3, 3),
    }
    
    DISPATCH = (0, 0)  # Điểm xuất phát/kết thúc
    
    def get_distance(self, loc1: str, loc2: str) -> int:
        """Tính Manhattan distance giữa 2 vị trí."""
        pos1 = self.LOCATIONS.get(loc1, self.DISPATCH)
        pos2 = self.LOCATIONS.get(loc2, self.DISPATCH)
        
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def get_total_distance(self, route: List[str]) -> int:
        """Tính tổng khoảng cách của route."""
        if not route:
            return 0
            
        total = 0
        
        # Từ dispatch đến điểm đầu
        total += self.get_distance("A1", route[0])
        
        # Giữa các điểm
        for i in range(len(route) - 1):
            total += self.get_distance(route[i], route[i+1])
        
        # Từ điểm cuối về dispatch
        total += self.get_distance(route[-1], "A1")
        
        return total
```

### File: features/routing/genetic_algorithm.py
```python
from deap import base, creator, tools, algorithms
import random

class GeneticAlgorithm:
    """Genetic Algorithm để tối ưu route."""
    
    def __init__(self, warehouse: WarehouseLayout):
        self.warehouse = warehouse
        self._setup_ga()
        
    def _setup_ga(self):
        """Setup DEAP framework."""
        # Minimize distance
        if not hasattr(creator, "FitnessMin"):
            creator.create("FitnessMin", base.Fitness, weights=(-1.0,))
        if not hasattr(creator, "Individual"):
            creator.create("Individual", list, fitness=creator.FitnessMin)
        
        self.toolbox = base.Toolbox()
        
    def _evaluate(self, individual: List[str]) -> tuple:
        """Fitness function - tổng khoảng cách."""
        distance = self.warehouse.get_total_distance(individual)
        return (distance,)
    
    def optimize(
        self, 
        locations: List[str],
        population_size: int = 50,
        generations: int = 100
    ) -> List[str]:
        """
        Tìm route tối ưu bằng GA.
        
        Args:
            locations: Danh sách vị trí cần đi qua
            population_size: Kích thước quần thể
            generations: Số thế hệ
            
        Returns:
            Optimized route
        """
        if len(locations) <= 2:
            return locations
        
        # Setup operators
        self.toolbox.register(
            "indices", 
            random.sample, 
            locations, 
            len(locations)
        )
        self.toolbox.register(
            "individual", 
            tools.initIterate, 
            creator.Individual, 
            self.toolbox.indices
        )
        self.toolbox.register(
            "population", 
            tools.initRepeat, 
            list, 
            self.toolbox.individual
        )
        self.toolbox.register("evaluate", self._evaluate)
        self.toolbox.register("mate", tools.cxOrdered)
        self.toolbox.register("mutate", tools.mutShuffleIndexes, indpb=0.2)
        self.toolbox.register("select", tools.selTournament, tournsize=3)
        
        # Create population
        population = self.toolbox.population(n=population_size)
        
        # Run evolution
        algorithms.eaSimple(
            population, 
            self.toolbox,
            cxpb=0.7,      # Crossover probability
            mutpb=0.2,     # Mutation probability
            ngen=generations,
            verbose=False
        )
        
        # Get best individual
        best = tools.selBest(population, k=1)[0]
        return list(best)
```

### File: features/routing/routing_service.py
```python
class RoutingService:
    """Service chính cho Route Optimization."""
    
    def __init__(self):
        self.warehouse = WarehouseLayout()
        self.ga = GeneticAlgorithm(self.warehouse)
        self.product_locations = {}  # Cache product → location
        
    def optimize(self, picking_list: List[int]) -> dict:
        """
        Tối ưu route cho picking list.
        
        Args:
            picking_list: Danh sách product_id cần pick
            
        Returns:
            Optimized route với time saved
        """
        # Get locations for products
        locations = []
        for pid in picking_list:
            loc = self._get_product_location(pid)
            locations.append(loc)
        
        # Calculate original distance
        original_distance = self.warehouse.get_total_distance(locations)
        
        # Optimize with GA
        optimized_locations = self.ga.optimize(locations)
        optimized_distance = self.warehouse.get_total_distance(optimized_locations)
        
        # Calculate time saved
        if original_distance > 0:
            time_saved = (original_distance - optimized_distance) / original_distance * 100
        else:
            time_saved = 0
        
        # Build response
        route = []
        for seq, loc in enumerate(optimized_locations, start=1):
            pid = self._get_product_at_location(loc, picking_list)
            route.append({
                "sequence": seq,
                "location": loc,
                "product_id": pid
            })
        
        return {
            "route": route,
            "time_saved": round(max(0, time_saved), 2)
        }
```

---

## 📊 INTEGRATION: ODOO CLIENT

### File: integrations/odoo_client.py
```python
import xmlrpc.client
from config import ODOO_URL, ODOO_DB, ODOO_USER, ODOO_PASSWORD

class OdooClient:
    """XML-RPC client để giao tiếp với Odoo."""
    
    def __init__(self):
        self.url = ODOO_URL
        self.db = ODOO_DB
        self.uid = None
        self.models = None
        
    def connect(self) -> bool:
        """Kết nối tới Odoo."""
        try:
            common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
            self.uid = common.authenticate(self.db, ODOO_USER, ODOO_PASSWORD, {})
            
            if self.uid:
                self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
                return True
            return False
        except Exception as e:
            print(f"Connection error: {e}")
            return False
    
    # ========== READ METHODS ==========
    
    def get_products(self, limit: int = 500) -> List[dict]:
        """Lấy danh sách products."""
        return self._search_read(
            'product.product',
            [('type', '=', 'product')],
            ['id', 'name', 'default_code', 'x_ai_cluster', 'x_forecast_qty'],
            limit
        )
    
    def get_sales_history(self, months: int = 6) -> List[dict]:
        """Lấy lịch sử bán hàng."""
        from datetime import datetime, timedelta
        start_date = (datetime.now() - timedelta(days=months*30)).strftime('%Y-%m-%d')
        
        return self._search_read(
            'sale.order.line',
            [
                ('order_id.state', 'in', ['sale', 'done']),
                ('order_id.date_order', '>=', start_date)
            ],
            ['product_id', 'product_uom_qty', 'create_date']
        )
    
    def get_inventory_with_lots(self) -> List[dict]:
        """Lấy tồn kho với thông tin Lot/Expiry."""
        quants = self._search_read(
            'stock.quant',
            [('quantity', '>', 0)],
            ['product_id', 'lot_id', 'quantity', 'location_id']
        )
        
        # Get expiry dates for lots
        lot_ids = [q['lot_id'][0] for q in quants if q.get('lot_id')]
        lots = self._search_read(
            'stock.lot',
            [('id', 'in', lot_ids)],
            ['id', 'name', 'expiration_date']
        )
        lot_map = {l['id']: l for l in lots}
        
        # Merge data
        for quant in quants:
            if quant.get('lot_id'):
                lot = lot_map.get(quant['lot_id'][0], {})
                quant['expiry_date'] = lot.get('expiration_date')
                
        return quants
    
    # ========== WRITE METHODS ==========
    
    def update_product_cluster(self, product_id: int, cluster: str, zone: str):
        """Cập nhật cluster cho product."""
        return self._write('product.product', [product_id], {
            'x_ai_cluster': cluster,
            'x_recommended_zone': zone
        })
    
    def update_forecast_qty(self, product_id: int, qty: float):
        """Cập nhật forecast quantity."""
        return self._write('product.product', [product_id], {
            'x_forecast_qty': qty
        })
    
    # ========== PRIVATE METHODS ==========
    
    def _search_read(self, model, domain, fields, limit=None):
        if not self.models:
            self.connect()
        kwargs = {'fields': fields}
        if limit:
            kwargs['limit'] = limit
        return self.models.execute_kw(
            self.db, self.uid, ODOO_PASSWORD,
            model, 'search_read', [domain], kwargs
        )
    
    def _write(self, model, ids, values):
        if not self.models:
            self.connect()
        return self.models.execute_kw(
            self.db, self.uid, ODOO_PASSWORD,
            model, 'write', [ids, values]
        )
```

### File: integrations/sync_service.py
```python
class SyncService:
    """Đồng bộ kết quả AI vào Odoo."""
    
    def __init__(self):
        self.odoo = OdooClient()
        
    def sync_forecast_results(self, forecasts: List[dict]):
        """Đồng bộ kết quả forecast vào Odoo."""
        for forecast in forecasts:
            self.odoo.update_forecast_qty(
                forecast['product_id'],
                forecast['predicted_qty']
            )
    
    def sync_slotting_results(self, clusters: List[dict]):
        """Đồng bộ kết quả slotting vào Odoo."""
        for cluster in clusters:
            self.odoo.update_product_cluster(
                cluster['product_id'],
                cluster['cluster'],
                cluster['recommended_zone']
            )
```

---

## 🔧 COMMANDS

```bash
# Test Odoo connection
python -c "
from integrations.odoo_client import OdooClient
client = OdooClient()
print('Connected:', client.connect())
products = client.get_products(limit=5)
print(f'Found {len(products)} products')
"

# Test Expiry API
curl -X POST http://localhost:8000/api/v1/expiry \
  -H "Content-Type: application/json" \
  -d '{"days_threshold": 30}'

# Test Routing API
curl -X POST http://localhost:8000/api/v1/routing \
  -H "Content-Type: application/json" \
  -d '{"picking_list": [1,2,3,4,5]}'

# Run tests
pytest tests/unit/test_expiry.py -v
pytest tests/unit/test_routing.py -v
```

---

## ✅ CHECKLIST

### Tuần 1 (09-14/12)
- [ ] Tạo risk_calculator.py
- [ ] Tạo fefo_algorithm.py
- [ ] Tạo expiry_service.py
- [ ] Tạo warehouse_layout.py
- [ ] Tạo genetic_algorithm.py
- [ ] Tạo routing_service.py
- [ ] Test APIs

### Tuần 2 (15-21/12)
- [ ] Tạo odoo_client.py
- [ ] Tạo sync_service.py
- [ ] Test kết nối Odoo
- [ ] Tích hợp với M4 (Server Actions)
- [ ] Viết tài liệu thuật toán
