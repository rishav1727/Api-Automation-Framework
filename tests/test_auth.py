import pytest
from src.endpoints.auth import AuthAPI

@pytest.fixture(scope="module")
def auth_api(base_url):
    return AuthAPI(base_url)

class TestAuthentication:
    """Test Suite for Authentication Endpoints."""

    def test_successful_token_creation(self, auth_api, env_config):
        """Test user can create an auth token."""
        creds = env_config["credentials"]
        response = auth_api.create_token(creds["valid_user"], creds["valid_pass"])
        
        assert response.status_code == 200
        assert "token" in response.json()

    def test_unsuccessful_token_creation(self, auth_api):
        """Test token creation fails with bad credentials."""
        response = auth_api.create_token("admin", "wrongpassword")
        
        assert response.status_code == 200
        assert "reason" in response.json()
        assert response.json()["reason"] == "Bad credentials"
