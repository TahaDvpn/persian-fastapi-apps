def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_duplicate_baste(client):
    client.post("/api/v1/baste", json={"nam": "لوگو", "gheymat": 500000, "tedad_rooz": 5})
    assert client.post("/api/v1/baste", json={"nam": "لوگو", "gheymat": 1, "tedad_rooz": 2}).status_code == 409


def test_order_deadline(client):
    b = client.post("/api/v1/baste", json={"nam": "بنر", "gheymat": 200000, "tedad_rooz": 3}).json()
    s = client.post(
        "/api/v1/sefaresh",
        json={"baste_id": b["id"], "nam_moshtari": "علی", "tozih": "بنر فروشگاه", "shoro": "2026-08-25"},
    ).json()
    assert s["moadl"] == "2026-08-28"
    assert s["gheymat"] == 200000


def test_baste_cache(client):
    client.post("/api/v1/baste", json={"nam": "کارت ویزیت", "gheymat": 80000, "tedad_rooz": 2})
    first = client.get("/api/v1/baste").json()
    assert first["source"] == "database"
    assert len(first["items"]) == 1
    second = client.get("/api/v1/baste").json()
    assert second["source"] == "cache"


def test_workflow(client):
    b = client.post("/api/v1/baste", json={"nam": "بسته‌بندی", "gheymat": 300000, "tedad_rooz": 7}).json()
    s = client.post(
        "/api/v1/sefaresh",
        json={"baste_id": b["id"], "nam_moshtari": "مینا", "tozih": "", "shoro": "2026-08-01"},
    ).json()
    mid = client.post(f"/api/v1/sefaresh/{s['id']}/vaziat", json={"vaziat": "dar_tarahi"})
    assert mid.json()["vaziat"] == "dar_tarahi"
    done = client.post(f"/api/v1/sefaresh/{s['id']}/vaziat", json={"vaziat": "tahvil"})
    assert done.json()["vaziat"] == "tahvil"


def test_skip_workflow(client):
    b = client.post("/api/v1/baste", json={"nam": "کاتالوگ", "gheymat": 100000, "tedad_rooz": 4}).json()
    s = client.post(
        "/api/v1/sefaresh",
        json={"baste_id": b["id"], "nam_moshtari": "رضا", "shoro": "2026-08-01"},
    ).json()
    assert client.post(f"/api/v1/sefaresh/{s['id']}/vaziat", json={"vaziat": "tahvil"}).status_code == 409


def test_missing_baste(client):
    resp = client.post("/api/v1/sefaresh", json={"baste_id": 99, "nam_moshtari": "سارا", "shoro": "2026-08-01"})
    assert resp.status_code == 404


def test_cache_bust_on_new_baste(client):
    client.post("/api/v1/baste", json={"nam": "A", "gheymat": 10, "tedad_rooz": 1})
    client.get("/api/v1/baste")
    client.post("/api/v1/baste", json={"nam": "B", "gheymat": 20, "tedad_rooz": 1})
    body = client.get("/api/v1/baste").json()
    assert body["source"] == "database"
    assert len(body["items"]) == 2
