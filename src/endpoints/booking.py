from src.api_client import APIClient

class BookingAPI(APIClient):
    """API Client for Booking CRUD Endpoints."""
    
    def __init__(self, base_url):
        super().__init__(base_url)
        self.booking_endpoint = "/booking"

    def get_booking_ids(self):
        return self.get(self.booking_endpoint)

    def get_booking(self, booking_id):
        headers = {"Accept": "application/json"}
        return self.get(f"{self.booking_endpoint}/{booking_id}", headers=headers)

    def create_booking(self, firstname, lastname, totalprice, depositpaid, checkin, checkout, additionalneeds):
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        payload = {
            "firstname": firstname,
            "lastname": lastname,
            "totalprice": totalprice,
            "depositpaid": depositpaid,
            "bookingdates": {
                "checkin": checkin,
                "checkout": checkout
            },
            "additionalneeds": additionalneeds
        }
        return self.post(self.booking_endpoint, json=payload, headers=headers)

    def update_booking(self, booking_id, token, payload):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": f"token={token}"
        }
        return self.put(f"{self.booking_endpoint}/{booking_id}", json=payload, headers=headers)
        
    def partial_update_booking(self, booking_id, token, payload):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": f"token={token}"
        }
        return self.patch(f"{self.booking_endpoint}/{booking_id}", json=payload, headers=headers)

    def delete_booking(self, booking_id, token):
        headers = {
            "Content-Type": "application/json",
            "Cookie": f"token={token}"
        }
        return self.delete(f"{self.booking_endpoint}/{booking_id}", headers=headers)
