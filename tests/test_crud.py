import pytest
from src.endpoints.users import UsersAPI

@pytest.fixture(scope="module")
def users_api(base_url):
    return UsersAPI(base_url)

class TestUsersCRUD:
    """Test Suite for User CRUD Operations."""

    def test_get_users_list(self, users_api):
        """Test fetching a list of users."""
        response = users_api.get_users(page=2)
        
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 2
        assert len(data["data"]) > 0

    def test_get_single_user(self, users_api):
        """Test fetching a single user by ID."""
        response = users_api.get_user(user_id=2)
        
        assert response.status_code == 200
        assert response.json()["data"]["id"] == 2
        assert response.json()["data"]["first_name"] == "Janet"

    def test_get_user_not_found(self, users_api):
        """Test fetching a non-existent user returns 404."""
        response = users_api.get_user(user_id=23)
        assert response.status_code == 404

    @pytest.mark.parametrize("name, job", [
        ("morpheus", "leader"),
        ("neo", "the one"),
        ("trinity", "hacker")
    ])
    def test_create_user(self, users_api, name, job):
        """Test creating new users with parametrized data."""
        response = users_api.create_user(name=name, job=job)
        
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == name
        assert data["job"] == job
        assert "id" in data
        assert "createdAt" in data

    def test_update_user_put(self, users_api):
        """Test updating a user entirely via PUT."""
        response = users_api.update_user(user_id=2, name="morpheus", job="zion resident")
        
        assert response.status_code == 200
        assert response.json()["name"] == "morpheus"
        assert response.json()["job"] == "zion resident"

    def test_update_user_patch(self, users_api):
        """Test updating a user partially via PATCH."""
        response = users_api.patch_user(user_id=2, job="manager")
        
        assert response.status_code == 200
        assert response.json()["job"] == "manager"

    def test_delete_user(self, users_api):
        """Test deleting a user."""
        response = users_api.delete_user(user_id=2)
        
        assert response.status_code == 204
