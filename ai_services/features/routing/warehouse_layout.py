"""
Warehouse Layout
Owner: M6 - Hoàng Phúc

Định nghĩa layout kho và tính khoảng cách.
"""
from typing import Dict, List, Tuple, Optional


class WarehouseLayout:
    """Định nghĩa layout kho và tính khoảng cách."""
    
    # Grid layout: location -> (row, col)
    # Row 0 gần dispatch nhất
    DEFAULT_LOCATIONS = {
        # Zone A - High frequency (gần cửa xuất)
        "A1": (0, 0), "A2": (0, 1), "A3": (0, 2), "A4": (0, 3),
        # Zone B - Medium frequency
        "B1": (1, 0), "B2": (1, 1), "B3": (1, 2), "B4": (1, 3),
        # Zone C - Low frequency
        "C1": (2, 0), "C2": (2, 1), "C3": (2, 2), "C4": (2, 3),
        # Zone D - Very low frequency (cuối kho)
        "D1": (3, 0), "D2": (3, 1), "D3": (3, 2), "D4": (3, 3),
    }
    
    # Điểm xuất phát/kết thúc (dispatch area)
    DISPATCH = (0, 0)
    
    # Zone mapping
    ZONES = {
        "A": {"name": "Zone A - Near Dispatch", "frequency": "high"},
        "B": {"name": "Zone B - Middle Area", "frequency": "medium"},
        "C": {"name": "Zone C - Back Storage", "frequency": "low"},
        "D": {"name": "Zone D - Far Storage", "frequency": "very_low"},
    }
    
    def __init__(self, custom_locations: Dict[str, Tuple[int, int]] = None):
        """
        Initialize warehouse layout.
        
        Args:
            custom_locations: Custom location grid (optional)
        """
        self.locations = custom_locations or self.DEFAULT_LOCATIONS.copy()
    
    def get_position(self, location: str) -> Tuple[int, int]:
        """
        Lấy tọa độ của location.
        
        Args:
            location: Mã vị trí (e.g., "A1", "B2")
            
        Returns:
            Tuple (row, col)
        """
        return self.locations.get(location, self.DISPATCH)
    
    def get_distance(self, loc1: str, loc2: str) -> int:
        """
        Tính Manhattan distance giữa 2 vị trí.
        
        Manhattan distance = |x1-x2| + |y1-y2|
        Phù hợp với di chuyển trong kho (chỉ đi ngang/dọc)
        
        Args:
            loc1: Vị trí 1
            loc2: Vị trí 2
            
        Returns:
            Khoảng cách (số ô)
        """
        pos1 = self.get_position(loc1)
        pos2 = self.get_position(loc2)
        
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def get_distance_from_dispatch(self, location: str) -> int:
        """
        Tính khoảng cách từ dispatch đến location.
        
        Args:
            location: Mã vị trí
            
        Returns:
            Khoảng cách
        """
        pos = self.get_position(location)
        return abs(pos[0] - self.DISPATCH[0]) + abs(pos[1] - self.DISPATCH[1])
    
    def get_total_distance(self, route: List[str]) -> int:
        """
        Tính tổng khoảng cách của route.
        
        Route: Dispatch -> loc1 -> loc2 -> ... -> locN -> Dispatch
        
        Args:
            route: Danh sách locations theo thứ tự
            
        Returns:
            Tổng khoảng cách
        """
        if not route:
            return 0
        
        total = 0
        
        # Từ dispatch đến điểm đầu
        total += self.get_distance_from_dispatch(route[0])
        
        # Giữa các điểm
        for i in range(len(route) - 1):
            total += self.get_distance(route[i], route[i + 1])
        
        # Từ điểm cuối về dispatch
        total += self.get_distance_from_dispatch(route[-1])
        
        return total
    
    def get_zone(self, location: str) -> str:
        """
        Lấy zone của location.
        
        Args:
            location: Mã vị trí (e.g., "A1")
            
        Returns:
            Zone letter (e.g., "A")
        """
        if location and len(location) > 0:
            return location[0].upper()
        return ""
    
    def get_zone_info(self, location: str) -> Dict:
        """
        Lấy thông tin zone của location.
        
        Args:
            location: Mã vị trí
            
        Returns:
            Dict với thông tin zone
        """
        zone = self.get_zone(location)
        return self.ZONES.get(zone, {"name": "Unknown", "frequency": "unknown"})
    
    def get_recommended_zone(self, frequency: str) -> str:
        """
        Gợi ý zone dựa trên frequency.
        
        Args:
            frequency: "high", "medium", "low", "very_low"
            
        Returns:
            Zone letter
        """
        mapping = {
            "high": "A",
            "medium": "B",
            "low": "C",
            "very_low": "D"
        }
        return mapping.get(frequency, "C")
    
    def get_all_locations_in_zone(self, zone: str) -> List[str]:
        """
        Lấy tất cả locations trong zone.
        
        Args:
            zone: Zone letter (e.g., "A")
            
        Returns:
            List of location codes
        """
        return [loc for loc in self.locations.keys() if loc.startswith(zone)]
    
    def visualize(self) -> str:
        """
        Tạo text visualization của warehouse layout.
        
        Returns:
            String representation
        """
        lines = []
        lines.append("        Dispatch")
        lines.append("           ↓")
        lines.append("    ┌──────────────┐")
        
        for zone in ["A", "B", "C", "D"]:
            locs = self.get_all_locations_in_zone(zone)
            locs_str = "  ".join(sorted(locs))
            zone_info = self.ZONES.get(zone, {})
            freq = zone_info.get("frequency", "")
            lines.append(f"    │ {locs_str} │  ← Zone {zone} ({freq})")
        
        lines.append("    └──────────────┘")
        
        return "\n".join(lines)
