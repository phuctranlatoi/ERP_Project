"""
Product Slotting Service using K-Means Clustering
Owner: M5 - Hoàng Nhẩn
"""
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import joblib
from pathlib import Path
from typing import List
from config import SLOTTING_MODEL_PATH


class SlottingService:
    """Service for product clustering (ABC analysis) using K-Means."""
    
    ZONE_MAPPING = {
        0: {"cluster": "A", "zone": "Zone A - Near Dispatch"},
        1: {"cluster": "B", "zone": "Zone B - Middle Area"},
        2: {"cluster": "C", "zone": "Zone C - Back Storage"}
    }
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.model_path = Path(SLOTTING_MODEL_PATH)
        self._load_model()
    
    def _load_model(self):
        """Load trained model if exists."""
        if self.model_path.exists():
            data = joblib.load(self.model_path)
            self.model = data.get('model')
            self.scaler = data.get('scaler', StandardScaler())
    
    def train(self, product_data: pd.DataFrame, n_clusters: int = 3):
        """
        Train K-Means model for product clustering.
        
        Args:
            product_data: DataFrame with sales metrics
            n_clusters: Number of clusters (default 3 for ABC)
        """
        features = ['sales_frequency', 'total_quantity', 'avg_order_size']
        X = product_data[features].fillna(0)
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Train K-Means
        self.model = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10
        )
        self.model.fit(X_scaled)
        
        # Save model
        self.model_path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler
        }, self.model_path)
        
        return self.model
    
    def cluster_products(self, n_clusters: int = 3) -> List[dict]:
        """
        Cluster products based on sales frequency.
        
        Returns:
            List of product cluster assignments
        """
        # Load product data
        product_data = self._load_product_data()
        
        if self.model is None:
            self.train(product_data, n_clusters)
        
        features = ['sales_frequency', 'total_quantity', 'avg_order_size']
        X = product_data[features].fillna(0)
        X_scaled = self.scaler.transform(X)
        
        labels = self.model.predict(X_scaled)
        
        results = []
        for idx, (_, row) in enumerate(product_data.iterrows()):
            cluster_info = self.ZONE_MAPPING.get(labels[idx], self.ZONE_MAPPING[2])
            results.append({
                "product_id": int(row['product_id']),
                "cluster": cluster_info["cluster"],
                "sales_frequency": float(row['sales_frequency']),
                "recommended_zone": cluster_info["zone"]
            })
        
        return results
    
    def get_zone_recommendations(self) -> dict:
        """Get zone recommendations summary."""
        clusters = self.cluster_products()
        
        summary = {"A": [], "B": [], "C": []}
        for item in clusters:
            summary[item["cluster"]].append(item["product_id"])
        
        return {
            "zone_a_products": len(summary["A"]),
            "zone_b_products": len(summary["B"]),
            "zone_c_products": len(summary["C"]),
            "recommendations": summary
        }
    
    def _load_product_data(self) -> pd.DataFrame:
        """Load product sales metrics."""
        # TODO: Load from Odoo or aggregated sales data
        # Placeholder
        return pd.DataFrame({
            'product_id': range(1, 101),
            'sales_frequency': np.random.randint(1, 100, 100),
            'total_quantity': np.random.randint(100, 10000, 100),
            'avg_order_size': np.random.randint(5, 50, 100)
        })
