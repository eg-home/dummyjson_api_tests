def test_user_with_specific_email_exists(session, base_url):
    """Проверяем, что среди пользователей есть нужный email"""
    response = session.get(f"{base_url}/users")
    assert response.status_code == 200, "Не удалось получить пользователей"
    users = response.json().get("users", [])
    assert any(
        u.get("email") == "emily.johnson@x.dummyjson.com" for u in users
    ), "Пользователь с указанным email не найден"

