from src.api_client import APIClient

class UsersAPI(APIClient):
    """API Client for User CRUD Endpoints."""
    
    def __init__(self, base_url):
        super().__init__(base_url)
        self.users_endpoint = "/users"

    def get_users(self, page=1):
        """Fetch a list of users by page."""
        return self.get(f"{self.users_endpoint}?page={page}")

    def get_user(self, user_id):
        """Fetch a single user by ID."""
        return self.get(f"{self.users_endpoint}/{user_id}")

    def create_user(self, name, job):
        """Create a new user."""
        payload = {"name": name, "job": job}
        return self.post(self.users_endpoint, json=payload)

    def update_user(self, user_id, name, job):
        """Update a user via PUT."""
        payload = {"name": name, "job": job}
        return self.put(f"{self.users_endpoint}/{user_id}", json=payload)
        
    def patch_user(self, user_id, **kwargs):
        """Partially update a user via PATCH."""
        return self.patch(f"{self.users_endpoint}/{user_id}", json=kwargs)

    def delete_user(self, user_id):
        """Delete a user."""
        return self.delete(f"{self.users_endpoint}/{user_id}")
