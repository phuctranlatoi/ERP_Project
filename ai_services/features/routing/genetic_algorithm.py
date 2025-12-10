"""
Genetic Algorithm for Route Optimization
Owner: M6 - Hoàng Phúc

Sử dụng DEAP library để tối ưu route picking trong kho.
"""
import random
from typing import List, Tuple, Callable
from deap import base, creator, tools, algorithms

from .warehouse_layout import WarehouseLayout


class GeneticAlgorithm:
    """Genetic Algorithm để tối ưu route picking."""
    
    def __init__(
        self, 
        warehouse: WarehouseLayout = None,
        population_size: int = 50,
        generations: int = 100,
        crossover_prob: float = 0.7,
        mutation_prob: float = 0.2
    ):
        """
        Initialize GA.
        
        Args:
            warehouse: WarehouseLayout instance
            population_size: Kích thước quần thể
            generations: Số thế hệ
            crossover_prob: Xác suất crossover
            mutation_prob: Xác suất mutation
        """
        self.warehouse = warehouse or WarehouseLayout()
        self.population_size = population_size
        self.generations = generations
        self.crossover_prob = crossover_prob
        self.mutation_prob = mutation_prob
        
        self._setup_deap()
    
    def _setup_deap(self):
        """Setup DEAP framework."""
        # Tạo fitness class (minimize distance)
        if not hasattr(creator, "FitnessMin"):
            creator.create("FitnessMin", base.Fitness, weights=(-1.0,))
        
        # Tạo individual class
        if not hasattr(creator, "Individual"):
            creator.create("Individual", list, fitness=creator.FitnessMin)
        
        self.toolbox = base.Toolbox()
    
    def _evaluate(self, individual: List[str]) -> Tuple[float]:
        """
        Fitness function - tính tổng khoảng cách.
        
        Args:
            individual: Route (list of locations)
            
        Returns:
            Tuple với tổng distance (để minimize)
        """
        distance = self.warehouse.get_total_distance(individual)
        return (distance,)
    
    def _setup_operators(self, locations: List[str]):
        """
        Setup GA operators cho bài toán cụ thể.
        
        Args:
            locations: Danh sách locations cần đi qua
        """
        # Tạo individual: random permutation của locations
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
        
        # Fitness function
        self.toolbox.register("evaluate", self._evaluate)
        
        # Crossover: Ordered Crossover (OX) - phù hợp cho TSP
        self.toolbox.register("mate", tools.cxOrdered)
        
        # Mutation: Shuffle một phần
        self.toolbox.register(
            "mutate",
            tools.mutShuffleIndexes,
            indpb=0.2  # Xác suất shuffle mỗi gene
        )
        
        # Selection: Tournament
        self.toolbox.register(
            "select",
            tools.selTournament,
            tournsize=3
        )
    
    def optimize(
        self,
        locations: List[str],
        verbose: bool = False
    ) -> Tuple[List[str], dict]:
        """
        Tìm route tối ưu bằng GA.
        
        Args:
            locations: Danh sách locations cần đi qua
            verbose: In thông tin quá trình
            
        Returns:
            Tuple (optimized_route, stats)
        """
        if len(locations) <= 2:
            # Không cần optimize cho route ngắn
            return locations, {"generations": 0, "improvement": 0}
        
        # Setup operators
        self._setup_operators(locations)
        
        # Tạo population ban đầu
        population = self.toolbox.population(n=self.population_size)
        
        # Tính fitness ban đầu
        original_distance = self.warehouse.get_total_distance(locations)
        
        # Statistics
        stats = tools.Statistics(lambda ind: ind.fitness.values)
        stats.register("min", min)
        stats.register("avg", lambda x: sum(v[0] for v in x) / len(x))
        
        # Hall of Fame - lưu best individual
        hof = tools.HallOfFame(1)
        
        # Run evolution
        population, logbook = algorithms.eaSimple(
            population,
            self.toolbox,
            cxpb=self.crossover_prob,
            mutpb=self.mutation_prob,
            ngen=self.generations,
            stats=stats if verbose else None,
            halloffame=hof,
            verbose=verbose
        )
        
        # Get best individual
        best = hof[0]
        optimized_distance = self._evaluate(best)[0]
        
        # Calculate improvement
        if original_distance > 0:
            improvement = (original_distance - optimized_distance) / original_distance * 100
        else:
            improvement = 0
        
        result_stats = {
            "generations": self.generations,
            "original_distance": original_distance,
            "optimized_distance": optimized_distance,
            "improvement_pct": round(improvement, 2),
            "population_size": self.population_size
        }
        
        return list(best), result_stats
    
    def optimize_with_constraints(
        self,
        locations: List[str],
        must_visit_first: List[str] = None,
        must_visit_last: List[str] = None
    ) -> Tuple[List[str], dict]:
        """
        Optimize với constraints (phải đi qua một số điểm trước/sau).
        
        Args:
            locations: Tất cả locations
            must_visit_first: Locations phải đi trước
            must_visit_last: Locations phải đi sau
            
        Returns:
            Tuple (optimized_route, stats)
        """
        must_visit_first = must_visit_first or []
        must_visit_last = must_visit_last or []
        
        # Locations cần optimize
        middle_locations = [
            loc for loc in locations
            if loc not in must_visit_first and loc not in must_visit_last
        ]
        
        # Optimize phần giữa
        if middle_locations:
            optimized_middle, stats = self.optimize(middle_locations)
        else:
            optimized_middle = []
            stats = {"generations": 0, "improvement": 0}
        
        # Combine
        final_route = must_visit_first + optimized_middle + must_visit_last
        
        return final_route, stats
