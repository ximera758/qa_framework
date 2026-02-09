import requests

class UsersAPI:
    BASE_URL = "https://reqres.in/api"

    def get_user(self, user_id):
        response = requests.get(f"{self.BASE_URL}/users/{user_id}")
        return response

    def login(self, email, password=None):
        payload = {"email": email}
        if password:
            payload["password"] = password
        response = requests.post(f"{self.BASE_URL}/login", json=payload)
        return response