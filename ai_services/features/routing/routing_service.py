"""
Warehouse Route Optimization using Genetic Algorithm
Owner: M6 - Hoàng Phúc
"""
import random
from typing import List, Dict
from deap import base, creator, tools, algorithms


class RoutingService:
    """Service for optimizing warehouse picking routes using GA."""
    
    # Warehouse layout (simplified grid)
    WAREHOUSE_LAYOUT = {
        "A1": (0, 0), "A2": (0, 1), "A3": (0, 2), "A4": (0, 3),
        "B1": (1, 0), "B2": (1, 1), "B3": (1, 2), "B4": (1, 3),
        "C1": (2, 0), "C2": (2, 1), "C3": (2, 2), "C4": (2, 3),
        "D1": (3, 0), "D2": (3, 1), "D3": (3, 2), "D4": (3, 3),
    }
    
    def __init__(self):
        self.product_locations = {}
        self._setup_ga()
    
    def _setup_ga(self):
        """Setup Genetic Algorithm components."""
        # Create fitness and individual classes
        if not hasattr(creator, "FitnessMin"):
            creator.create("FitnessMin", base.Fitness, weights=(-1.0,))
        if not hasattr(creator, "Individual"):
            creator.create("Individual", list, fitness=creator.FitnessMin)
        
        self.toolbox = base.Toolbox()
    
    def _calculate_distance(self, loc1: str, loc2: str) -> float:
        """Calculate Manhattan distance between two locations."""
        pos1 = self.WAREHOUSE_LAYOUT.get(loc1, (0, 0))
        pos2 = self.WAREHOUSE_LAYOUT.get(loc2, (0, 0))
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def _evaluate_route(self, individual: List[int]) -> tuple:
        """Evaluate total distance of a route."""
        if len(individual) < 2:
            return (0,)
        
        total_distance = 0
        locations = [self.product_locations.get(pid, "A1") for pid in individual]
        
        # Start from dispatch area (A1)
        total_distance += self._calculate_distance("A1", locations[0])
        
        # Calculate route distance
        for i in range(len(locations) - 1):
            total_distance += self._calculate_distance(locations[i], locations[i + 1])
        
        # Return to dispatch
        total_distance += self._calculate_distance(locations[-1], "A1")
        
        return (total_distance,)
    
    def optimize(self, picking_list: List[int]) -> Dict:
        """
        Optimize picking route using Genetic Algorithm.
        
        Args:
            picking_list: List of product IDs to pick
            
        Returns:
            Optimized route with estimated time savings
        """
        if len(picking_list) <= 1:
            return self._simple_route(picking_list)
        
        # Assign random locations for demo (in real: load from Odoo)
        locations = list(self.WAREHOUSE_LAYOUT.keys())
        for pid in picking_list:
            if pid not in self.product_locations:
                self.product_locations[pid] = random.choice(locations)
        
        # Setup GA operators
        self.toolbox.register("indices", random.sample, picking_list, len(picking_list))
        self.toolbox.register("individual", tools.initIterate, creator.Individual, self.toolbox.indices)
        self.toolbox.register("population", tools.initRepeat, list, self.toolbox.individual)
        self.toolbox.register("evaluate", self._evaluate_route)
        self.toolbox.register("mate", tools.cxOrdered)
        self.toolbox.register("mutate", tools.mutShuffleIndexes, indpb=0.2)
        self.toolbox.register("select", tools.selTournament, tournsize=3)
        
        # Run GA
        population = self.toolbox.population(n=50)
        
        # Calculate original distance (unoptimized)
        original_distance = self._evaluate_route(picking_list)[0]
        
        # Evolve
        algorithms.eaSimple(
            population, self.toolbox,
            cxpb=0.7, mutpb=0.2,
            ngen=100, verbose=False
        )
        
        # Get best individual
        best = tools.selBest(population, k=1)[0]
        optimized_distance = self._evaluate_route(best)[0]
        
        # Calculate time saved
        time_saved = ((original_distance - optimized_distance) / original_distance * 100) if original_distance > 0 else 0
        
        # Build route response
        route = []
        for seq, pid in enumerate(best, start=1):
            route.append({
                "sequence": seq,
                "location": self.product_locations.get(pid, "A1"),
                "product_id": pid
            })
        
        return {
            "route": route,
            "time_saved": round(max(0, time_saved), 2)
        }
    
    def _simple_route(self, picking_list: List[int]) -> Dict:
        """Return simple route for small lists."""
        route = []
        for seq, pid in enumerate(picking_list, start=1):
            route.append({
                "sequence": seq,
                "location": self.product_locations.get(pid, "A1"),
                "product_id": pid
            })
        return {"route": route, "time_saved": 0}
