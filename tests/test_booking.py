import pytest
from src.endpoints.booking import BookingAPI
from src.endpoints.auth import AuthAPI

@pytest.fixture(scope="module")
def booking_api(base_url):
    return BookingAPI(base_url)

@pytest.fixture(scope="module")
def auth_token(base_url, env_config):
    auth_api = AuthAPI(base_url)
    creds = env_config["credentials"]
    response = auth_api.create_token(creds["valid_user"], creds["valid_pass"])
    return response.json()["token"]

@pytest.fixture
def new_booking(booking_api):
    response = booking_api.create_booking(
        "Jim", "Brown", 111, True, "2023-01-01", "2024-01-01", "Breakfast"
    )
    booking_id = response.json()["bookingid"]
    yield booking_id
    # Teardown logic handled in delete test, or we can assume test DB is cleared.

class TestBookingCRUD:
    """Test Suite for Booking CRUD Operations."""

    def test_get_booking_ids(self, booking_api):
        """Test fetching a list of bookings."""
        response = booking_api.get_booking_ids()
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_create_booking(self, booking_api):
        """Test creating a new booking."""
        response = booking_api.create_booking(
            "Sally", "Brown", 111, True, "2023-01-01", "2024-01-01", "Breakfast"
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "bookingid" in data
        assert data["booking"]["firstname"] == "Sally"

    def test_get_booking(self, booking_api, new_booking):
        """Test fetching a single booking by ID."""
        response = booking_api.get_booking(booking_id=new_booking)
        
        assert response.status_code == 200
        assert response.json()["firstname"] == "Jim"

    def test_update_booking_put(self, booking_api, new_booking, auth_token):
        """Test updating a booking entirely via PUT."""
        payload = {
            "firstname": "James",
            "lastname": "Brown",
            "totalprice": 111,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2023-01-01",
                "checkout": "2024-01-01"
            },
            "additionalneeds": "Breakfast"
        }
        response = booking_api.update_booking(new_booking, auth_token, payload)
        
        assert response.status_code == 200
        assert response.json()["firstname"] == "James"

    def test_update_booking_patch(self, booking_api, new_booking, auth_token):
        """Test updating a booking partially via PATCH."""
        payload = {"firstname": "Jimmy"}
        response = booking_api.partial_update_booking(new_booking, auth_token, payload)
        
        assert response.status_code == 200
        assert response.json()["firstname"] == "Jimmy"

    def test_delete_booking(self, booking_api, new_booking, auth_token):
        """Test deleting a booking."""
        response = booking_api.delete_booking(new_booking, auth_token)
        
        assert response.status_code == 201
