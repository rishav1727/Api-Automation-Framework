from src.api_client import APIClient

class AuthAPI(APIClient):
    """API Client for Authentication Endpoints."""
    
    def __init__(self, base_url):
        super().__init__(base_url)
        self.register_endpoint = "/register"
        self.login_endpoint = "/login"

    def register_user(self, email, password):
        """Registers a new user and returns the response."""
        payload = {"email": email, "password": password}
        return self.post(self.register_endpoint, json=payload)

    def login_user(self, email, password):
        """Logs in a user and returns the response."""
        payload = {"email": email, "password": password}
        return self.post(self.login_endpoint, json=payload)
