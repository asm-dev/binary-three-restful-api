import json

PRODUCT = {"id": 10, "name": "Laptop", "price": 1200}
ORDER = {"id": 101, "products": [1, 2]}


def test_product_crud(client):
    assert client.post("/products", json=PRODUCT).status_code == 201
    assert client.get("/products/10").get_json()["name"] == "Laptop"
    r = client.put("/products/10", json={"name": "Laptop Pro", "price": 1500})
    assert r.status_code == 200
    assert client.get("/products/10").get_json() == {"id": 10, "name": "Laptop Pro", "price": 1500}
    assert client.delete("/products/10").status_code == 200
    assert client.get("/products/10").status_code == 404


def test_list_products_sorted_by_id(client):
    client.post("/products", json={"id": 0, "name": "First"})
    ids = [p["id"] for p in client.get("/products").get_json()]
    assert ids == sorted(ids) and ids[0] == 0


def test_duplicate_product_returns_409(client):
    client.post("/products", json=PRODUCT)
    assert client.post("/products", json=PRODUCT).status_code == 409


def test_invalid_bodies_return_400(client):
    assert client.post("/products", data="not json").status_code == 400
    assert client.post("/products", json=[1, 2]).status_code == 400
    assert client.post("/products", json={"id": "x", "name": "n"}).status_code == 400
    assert client.post("/orders", json={"id": 1}).status_code == 400
    assert client.put("/products/1", json={"id": 2, "name": "x"}).status_code == 400


def test_product_not_found(client):
    assert client.get("/products/9999").status_code == 404
    assert client.put("/products/9999", json={"name": "x"}).status_code == 404
    assert client.delete("/products/9999").status_code == 404


def test_order_crud_and_ordering(client):
    client.post("/orders", json={"id": 201, "products": [1]})
    client.post("/orders", json={"id": 202, "products": [2]})
    client.put("/orders/201", json={"products": [3]})
    ids = [o["id"] for o in client.get("/orders").get_json()]
    assert ids[-2:] == [201, 202]  # update keeps arrival order
    assert client.get("/orders/201").get_json()["products"] == [3]
    assert client.delete("/orders/201").status_code == 200
    assert client.get("/orders/201").status_code == 404


def test_duplicate_order_returns_409(client):
    client.post("/orders", json=ORDER)
    assert client.post("/orders", json=ORDER).status_code == 409


def test_persistence_across_app_instances(data_dir):
    from app.routes import create_app
    c1 = create_app(data_dir=str(data_dir)).test_client()
    c1.post("/products", json=PRODUCT)
    c1.post("/orders", json=ORDER)
    c2 = create_app(data_dir=str(data_dir)).test_client()
    assert c2.get("/products/10").status_code == 200
    assert c2.get("/orders/101").status_code == 200
    assert json.loads((data_dir / "orders.json").read_text())[-1]["id"] == 101


def test_pagination(client):
    for i in range(100, 105):
        client.post("/products", json={"id": i, "name": f"p{i}"})
    page = client.get("/products?limit=2&offset=3").get_json()
    assert len(page) == 2
    assert client.get("/products?limit=abc").status_code == 400
    assert client.get("/orders?offset=-1").status_code == 400


def test_concurrent_posts_are_safe(client):
    from concurrent.futures import ThreadPoolExecutor
    def add(i):
        return client.post("/orders", json={"id": 500 + i, "products": []}).status_code
    with ThreadPoolExecutor(8) as ex:
        assert set(ex.map(add, range(40))) == {201}
    assert len([o for o in client.get("/orders").get_json() if o["id"] >= 500]) == 40
