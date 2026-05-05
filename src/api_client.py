import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class APIClient:
    """Base API Client to handle common HTTP operations and logging."""
    
    def __init__(self, base_url, timeout=10):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        
    def _send_request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault('timeout', self.timeout)
        
        logger.info(f"Sending {method} request to {url}")
        if 'json' in kwargs:
            logger.info(f"Payload: {kwargs['json']}")
            
        response = self.session.request(method, url, **kwargs)
        
        logger.info(f"Response Status: {response.status_code}")
        try:
            logger.info(f"Response Body: {response.json()}")
        except ValueError:
            logger.info(f"Response Body: {response.text}")
            
        return response

    def get(self, endpoint, **kwargs):
        return self._send_request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._send_request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self._send_request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self._send_request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self._send_request("DELETE", endpoint, **kwargs)
