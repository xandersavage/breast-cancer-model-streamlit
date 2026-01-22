"""
Frontend Configuration Settings

This module handles all configuration for the Streamlit frontend.
It allows easy switching between local development and production environments.
"""

import os
from typing import Literal

class Settings:
    """
    Configuration class for the Streamlit frontend
    
    Attributes:
        API_BASE_URL: The base URL of your FastAPI backend
        ENVIRONMENT: Current environment (development/production)
        APP_TITLE: Title shown in browser tab and page header
        PAGE_ICON: Emoji or image URL for browser tab
    """
    
    # Environment detection - checks if we're in production or local
    # You can set this via environment variable: export ENVIRONMENT=production
    ENVIRONMENT: Literal["development", "production"] = os.getenv(
        "ENVIRONMENT", 
        "development"
    )  # type: ignore
    
    # API Configuration
    # In development, your FastAPI runs on localhost:8000 (default)
    # In production, replace with your deployed API URL
    if ENVIRONMENT == "development":
        API_BASE_URL: str = "http://localhost:8000"
    else:
        # TODO: Replace with your actual production URL when deploying
        API_BASE_URL: str = os.getenv(
            "API_BASE_URL", 
            "https://your-api-domain.com"
        )
    
    # API Endpoints - constructed from base URL
    HEALTH_ENDPOINT: str = f"{API_BASE_URL}/api/v1/system/health"
    PREDICT_ENDPOINT: str = f"{API_BASE_URL}/api/v1/ml/predict"
    
    # App Configuration
    APP_TITLE: str = "Breast Cancer Prediction Tool"
    PAGE_ICON: str = "🎗️"  # Pink ribbon for breast cancer awareness
    
    # UI Configuration
    MAX_WIDTH: int = 1200  # Maximum width of the main content area
    
    # Timeout for API requests (in seconds)
    REQUEST_TIMEOUT: int = 30
    
    # Feature Information - helps users understand what each input means
    # This will be used to show tooltips and help text
    FEATURE_DESCRIPTIONS = {
        "radius_mean": "Average distance from center to perimeter points of the cell nucleus",
        "texture_mean": "Standard deviation of gray-scale values (measures surface texture)",
        "perimeter_mean": "Average perimeter of the cell nucleus",
        "smoothness_mean": "Local variation in radius lengths (how smooth the cell border is)",
        "compactness_mean": "Perimeter² / area - 1.0 (measures how compact/round the cell is)"
    }
    
    # Typical ranges for features (based on the Wisconsin Breast Cancer dataset)
    # These help set reasonable min/max values for input sliders
    FEATURE_RANGES = {
        "radius_mean": (6.0, 30.0),
        "texture_mean": (9.0, 40.0),
        "perimeter_mean": (43.0, 190.0),
        "smoothness_mean": (0.05, 0.16),
        "compactness_mean": (0.02, 0.35)
    }
    
    # Default values (median values from the dataset)
    # Users will see these when they first load the app
    FEATURE_DEFAULTS = {
        "radius_mean": 13.0,
        "texture_mean": 18.0,
        "perimeter_mean": 82.0,
        "smoothness_mean": 0.095,
        "compactness_mean": 0.09
    }

# Create a singleton instance
# This means we import 'settings' everywhere and get the same object
settings = Settings()