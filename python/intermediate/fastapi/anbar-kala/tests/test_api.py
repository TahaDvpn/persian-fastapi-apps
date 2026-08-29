def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_in_out(client):
    k = client.post("/api/v1/kalaha", json={"nam": "پیچ", "shomare_sku": "SKU-1", "tedad": 10, "hadaghal": 3, "gheymat": 1000}).json()
    client.post("/api/v1/harekatha", json={"kala_id": k["id"], "noe": "vorud", "tedad": 5})
    assert client.get("/api/v1/kalaha").json()[0]["tedad"] == 15
    client.post("/api/v1/harekatha", json={"kala_id": k["id"], "noe": "khoruj", "tedad": 4})
    assert client.get("/api/v1/kalaha").json()[0]["tedad"] == 11


def test_oversell(client):
    k = client.post("/api/v1/kalaha", json={"nam": "مهره", "shomare_sku": "SKU-2", "tedad": 2, "hadaghal": 1, "gheymat": 1}).json()
    bad = client.post("/api/v1/harekatha", json={"kala_id": k["id"], "noe": "khoruj", "tedad": 9})
    assert bad.status_code == 422
    assert "موجودی" in bad.json()["detail"]


def test_duplicate_sku(client):
    body = {"nam": "A", "shomare_sku": "SKU-3", "tedad": 0, "hadaghal": 1, "gheymat": 1}
    client.post("/api/v1/kalaha", json=body)
    assert client.post("/api/v1/kalaha", json=body).status_code == 409


def test_kasri_cache(client):
    client.post("/api/v1/kalaha", json={"nam": "واشر", "shomare_sku": "SKU-4", "tedad": 1, "hadaghal": 5, "gheymat": 1})
    first = client.get("/api/v1/kalaha/kasri").json()
    assert first["manba"] == "database"
    assert len(first["kalaha"]) == 1
    assert client.get("/api/v1/kalaha/kasri").json()["manba"] == "cache"


def test_missing_kala(client):
    assert client.post("/api/v1/harekatha", json={"kala_id": 9, "noe": "vorud", "tedad": 1}).status_code == 404


def test_list(client):
    client.post("/api/v1/kalaha", json={"nam": "B", "shomare_sku": "SKU-5", "tedad": 8, "hadaghal": 1, "gheymat": 1})
    assert len(client.get("/api/v1/kalaha").json()) == 1
