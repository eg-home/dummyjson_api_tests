import pytest
import requests

BASE_URL = "https://dummyjson.com"

@pytest.fixture(scope="session")
def base_url():
    """Базовый URL API"""
    return BASE_URL

@pytest.fixture(scope="session")
def session():
    """Создаёт общую сессию requests"""
    s = requests.Session()
    return s

