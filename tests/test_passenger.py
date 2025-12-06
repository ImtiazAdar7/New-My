import pytest

from controllers.passenger_controller import PassengerController
from models.passenger_model import PassengerModel
from config import Config
@pytest.fixture(scope="session", autouse=True)
def use_test_database():
    Config.USE_TEST_DB = True
def test_passenger_register_and_login():
    passenger_data = {
        "first_name": "Muhammamd Ali",
        "last_name": "Jinnah",
        "age": "54",
        "username": "jinnah_",
        "email": "jinnah1@gmail.com",
        "dob": None,
        "gender": "Male",
        "password": "quaid"
    }

    # Register
    resp, status = PassengerController.register(passenger_data)
    assert status == 201

    # Login
    login_data = {"email": "jinnah1@gmail.com", "password": "quaid"}
    resp, status = PassengerController.login(login_data)
    assert status == 200
    assert "token" in resp
