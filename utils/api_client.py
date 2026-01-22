"""
API Client for communicating with FastAPI backend

This module handles all HTTP requests to your backend API.
It includes error handling and type-safe responses.
"""

import requests
from typing import Dict, Tuple, Optional
from config import settings
import logging

# Set up logging to help with debugging
logger = logging.getLogger(__name__)

class APIClient:
    """
    Client for interacting with the Cancer Prediction API
    
    This class wraps all API calls and handles:
    - Request formatting
    - Error handling
    - Response parsing
    - Timeout management
    """
    
    def __init__(self):
        """Initialize the API client with base configuration"""
        self.base_url = settings.API_BASE_URL
        self.timeout = settings.REQUEST_TIMEOUT
        
    def check_health(self) -> Tuple[bool, str]:
        """
        Check if the backend API is healthy and responding
        
        Returns:
            Tuple[bool, str]: (is_healthy, message)
            - is_healthy: True if API is up, False otherwise
            - message: Status message or error description
            
        Example:
            >>> client = APIClient()
            >>> is_healthy, msg = client.check_health()
            >>> if is_healthy:
            >>>     print(f"API is up: {msg}")
        """
        try:
            response = requests.get(
                settings.HEALTH_ENDPOINT,
                timeout=self.timeout
            )
            
            # Check if request was successful (status code 200-299)
            if response.ok:
                data = response.json()
                return True, data.get("status", "API is healthy")
            else:
                return False, f"API returned status code: {response.status_code}"
                
        except requests.exceptions.ConnectionError:
            # This happens when the API is not running or unreachable
            logger.error("Connection error: Cannot reach API")
            return False, "Cannot connect to API. Is the backend running?"
            
        except requests.exceptions.Timeout:
            # Request took too long
            logger.error("Request timeout")
            return False, "Request timed out. API may be slow or unresponsive."
            
        except Exception as e:
            # Catch any other unexpected errors
            logger.error(f"Unexpected error during health check: {str(e)}")
            return False, f"Unexpected error: {str(e)}"
    
    def predict(self, features: Dict[str, float]) -> Tuple[bool, Optional[Dict]]:
        """
        Send prediction request to the backend
        
        Args:
            features: Dictionary with feature names and values
                Example: {
                    "radius_mean": 17.99,
                    "texture_mean": 10.38,
                    ...
                }
        
        Returns:
            Tuple[bool, Optional[Dict]]: (success, result)
            - success: True if prediction succeeded, False if failed
            - result: Dictionary with prediction results or error message
                On success: {
                    "prediction": "Benign" or "Malignant",
                    "probability": 0.85,
                    "status": "success"
                }
                On failure: {
                    "error": "Error message"
                }
        
        Example:
            >>> client = APIClient()
            >>> success, result = client.predict({
            ...     "radius_mean": 13.0,
            ...     "texture_mean": 18.0,
            ...     ...
            ... })
            >>> if success:
            ...     print(f"Prediction: {result['prediction']}")
        """
        try:
            # Log the request for debugging (helpful during development)
            logger.info(f"Sending prediction request with features: {features}")
            
            # Make POST request to prediction endpoint
            response = requests.post(
                settings.PREDICT_ENDPOINT,
                json=features,  # FastAPI will receive this as CancerInput
                timeout=self.timeout,
                headers={"Content-Type": "application/json"}
            )
            
            # Parse response
            if response.ok:
                result = response.json()
                logger.info(f"Prediction successful: {result}")
                return True, result
            else:
                # API returned an error (4xx or 5xx status code)
                error_detail = "Unknown error"
                try:
                    error_data = response.json()
                    error_detail = error_data.get("detail", error_detail)
                except:
                    error_detail = response.text
                
                logger.error(f"Prediction failed: {error_detail}")
                return False, {
                    "error": f"API Error: {error_detail}",
                    "status_code": response.status_code
                }
        
        except requests.exceptions.ConnectionError:
            logger.error("Connection error during prediction")
            return False, {
                "error": "Cannot connect to API. Please check if the backend is running."
            }
        
        except requests.exceptions.Timeout:
            logger.error("Prediction request timed out")
            return False, {
                "error": "Request timed out. The model may be processing slowly."
            }
        
        except requests.exceptions.JSONDecodeError:
            logger.error("Failed to parse API response")
            return False, {
                "error": "Invalid response from API. Please try again."
            }
        
        except Exception as e:
            logger.error(f"Unexpected error during prediction: {str(e)}")
            return False, {
                "error": f"Unexpected error: {str(e)}"
            }

# Create a singleton instance
# Import this in your Streamlit app: from frontend.utils.api_client import api_client
api_client = APIClient()