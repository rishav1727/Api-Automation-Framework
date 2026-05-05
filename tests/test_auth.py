import pytest
from src.endpoints.auth import AuthAPI

@pytest.fixture(scope="module")
def auth_api(base_url):
    return AuthAPI(base_url)

class TestAuthentication:
    """Test Suite for Authentication Endpoints."""

    def test_successful_registration(self, auth_api, env_config):
        """Test user can register successfully."""
        creds = env_config["credentials"]
        response = auth_api.register_user(creds["valid_user"], creds["valid_pass"])
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert "token" in response.json()

    def test_unsuccessful_registration(self, auth_api):
        """Test registration fails when missing password."""
        response = auth_api.register_user("eve.holt@reqres.in", "")
        
        assert response.status_code == 400
        assert response.json()["error"] == "Missing password"

    def test_successful_login(self, auth_api, env_config):
        """Test user can login successfully."""
        creds = env_config["credentials"]
        response = auth_api.login_user(creds["valid_user"], creds["valid_pass"])
        
        assert response.status_code == 200
        assert "token" in response.json()

    def test_unsuccessful_login(self, auth_api):
        """Test login fails when missing password."""
        response = auth_api.login_user("peter@klaven", "")
        
        assert response.status_code == 400
        assert response.json()["error"] == "Missing password"
