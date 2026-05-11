"""
Dynamic Feature Store

A scalable, real-time feature engineering platform for machine learning models.
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__license__ = "MIT"

# Import essential modules for external access
from .feature_ingestion import ingest_features
from .feature_transformation import transform_features
from .feature_retrieval import get_feature
from .monitoring import monitor_features

__all__ = [
    "ingest_features",
    "transform_features",
    "get_feature",
    "monitor_features",
]
