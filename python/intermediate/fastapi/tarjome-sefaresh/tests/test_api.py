def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_same_language_rejected(client):
    resp = client.get("/api/v1/pishnahad-gheymat", params={"tedad_kalame": 100, "zaban_mabda": "fa", "zaban_maghsad": "fa"})
    assert resp.status_code == 422


def test_unknown_language(client):
    resp = client.get("/api/v1/pishnahad-gheymat", params={"tedad_kalame": 100, "zaban_mabda": "xx", "zaban_maghsad": "en"})
    assert resp.status_code == 422


def test_quote_and_order(client):
    q = client.get("/api/v1/pishnahad-gheymat", params={"tedad_kalame": 10, "zaban_mabda": "fa", "zaban_maghsad": "en"}).json()
    assert q["gheymat"] == 2500
    order = client.post(
        "/api/v1/sefaresh",
        json={"nam_moshtari": "علی", "zaban_mabda": "FA", "zaban_maghsad": "en", "tedad_kalame": 10},
    )
    assert order.status_code == 201
    assert order.json()["gheymat"] == 2500
    assert order.json()["vaziat"] == "sabt"


def test_quote_cache(client):
    params = {"tedad_kalame": 20, "zaban_mabda": "en", "zaban_maghsad": "ar"}
    assert client.get("/api/v1/pishnahad-gheymat", params=params).json()["source"] == "database"
    assert client.get("/api/v1/pishnahad-gheymat", params=params).json()["source"] == "cache"


def test_workflow(client):
    s = client.post(
        "/api/v1/sefaresh",
        json={"nam_moshtari": "مینا", "zaban_mabda": "de", "zaban_maghsad": "fa", "tedad_kalame": 8},
    ).json()
    mid = client.post(f"/api/v1/sefaresh/{s['id']}/vaziat", json={"vaziat": "tarjome"})
    assert mid.json()["vaziat"] == "tarjome"
    done = client.post(f"/api/v1/sefaresh/{s['id']}/vaziat", json={"vaziat": "tahvil"})
    assert done.json()["vaziat"] == "tahvil"


def test_skip_workflow(client):
    s = client.post(
        "/api/v1/sefaresh",
        json={"nam_moshtari": "رضا", "zaban_mabda": "fr", "zaban_maghsad": "en", "tedad_kalame": 5},
    ).json()
    assert client.post(f"/api/v1/sefaresh/{s['id']}/vaziat", json={"vaziat": "tahvil"}).status_code == 409


def test_missing_order(client):
    assert client.post("/api/v1/sefaresh/99/vaziat", json={"vaziat": "tarjome"}).status_code == 404
