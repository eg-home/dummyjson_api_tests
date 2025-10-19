import pytest


@pytest.fixture(scope="session")
def auth_token(session, base_url):
    """Авторизация и получение accessToken"""
    payload = {"username": "emilys", "password": "emilyspass"}
    response = session.post(f"{base_url}/auth/login", json=payload)
    assert response.status_code == 200, f"Авторизация не удалась: {response.text}"

    data = response.json()
    token = data.get("accessToken")
    assert token, f"Токен не получен, ответ: {data}"
    return token


def test_authorization_me(session, base_url, auth_token):
    """Проверяем доступ к /user/me с accessToken"""
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = session.get(f"{base_url}/user/me", headers=headers)
    assert response.status_code == 200, f"Не удалось получить профиль: {response.text}"
    data = response.json()
    assert data.get("username") == "emilys", "Неверное имя пользователя"
    assert data.get("email") == "emily.johnson@x.dummyjson.com", "Неверный email"

