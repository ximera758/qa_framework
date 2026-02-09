from api.users_api import UsersAPI
from api.users_api import UsersAPI

def test_login_success():
    api = UsersAPI()
    response = api.login("eve.holt@reqres.in", "cityslicka")

    assert response.status_code == 200
    assert "token" in response.json()

def test_login_failure_missing_password():
    api = UsersAPI()
    response = api.login("peter@klaven")

    assert response.status_code == 400
    assert response.json()["error"] == "Missing password"