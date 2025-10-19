import pytest

def test_products_list(session, base_url):
    """Проверяем, что вернулось минимум 5 продуктов"""
    response = session.get(f"{base_url}/products")
    assert response.status_code == 200, "Ошибка при получении списка продуктов"
    products = response.json().get("products", [])
    assert len(products) >= 5, "Меньше 5 продуктов в ответе"

    for p in products:
        assert p.get("title"), "Нет title"
        assert p.get("price") is not None, "Нет price"
        assert p.get("description"), "Нет description"

@pytest.mark.parametrize("query", ["Apple", "Samsung", "iPhone", "MacBook", "Huawei"])
def test_product_search(session, base_url, query):
    """Проверяем поиск по пяти запросам"""
    response = session.get(f"{base_url}/products/search", params={"q": query})
    assert response.status_code == 200, f"Ошибка поиска по {query}"
    products = response.json().get("products", [])
    assert len(products) > 0, f"Нет результатов по {query}"

