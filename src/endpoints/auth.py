from src.api_client import APIClient

class AuthAPI(APIClient):
    """API Client for Authentication Endpoints."""
    
    def __init__(self, base_url):
        super().__init__(base_url)
        self.auth_endpoint = "/auth"

    def create_token(self, username, password):
        """Creates an auth token."""
        payload = {"username": username, "password": password}
        return self.post(self.auth_endpoint, json=payload)
