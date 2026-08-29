def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_unknown_language(client):
    resp = client.post("/api/v1/kelas", json={"nam": "اسپانیایی", "zaban": "es", "sath": "A1", "zarfiat": 10, "gheymat": 1})
    assert resp.status_code == 422


def test_unknown_level(client):
    resp = client.post("/api/v1/kelas", json={"nam": "انگلیسی", "zaban": "en", "sath": "C2", "zarfiat": 10, "gheymat": 1})
    assert resp.status_code == 422


def test_level_mismatch(client):
    k = client.post("/api/v1/kelas", json={"nam": "آلمانی B1", "zaban": "de", "sath": "B1", "zarfiat": 5, "gheymat": 2000}).json()
    resp = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "علی", "sath_daneshjo": "A2"})
    assert resp.status_code == 422


def test_capacity(client):
    k = client.post("/api/v1/kelas", json={"nam": "فرانسه A1", "zaban": "fr", "sath": "A1", "zarfiat": 1, "gheymat": 1500}).json()
    ok = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "مینا", "sath_daneshjo": "a1"})
    assert ok.status_code == 201
    bad = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "رضا", "sath_daneshjo": "A1"})
    assert bad.status_code == 409


def test_duplicate_student(client):
    k = client.post("/api/v1/kelas", json={"nam": "عربی A2", "zaban": "ar", "sath": "A2", "zarfiat": 4, "gheymat": 1200}).json()
    client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "سارا", "sath_daneshjo": "A2"})
    assert client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "سارا", "sath_daneshjo": "A2"}).status_code == 409


def test_cancel_frees(client):
    k = client.post("/api/v1/kelas", json={"nam": "انگلیسی C1", "zaban": "en", "sath": "C1", "zarfiat": 1, "gheymat": 3000}).json()
    s = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "نادر", "sath_daneshjo": "C1"}).json()
    assert client.delete(f"/api/v1/sabtenam/{s['id']}").status_code == 204
    again = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "زهرا", "sath_daneshjo": "C1"})
    assert again.status_code == 201


def test_list_cache(client):
    k = client.post("/api/v1/kelas", json={"nam": "فارسی B2", "zaban": "fa", "sath": "B2", "zarfiat": 8, "gheymat": 900}).json()
    client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_daneshjo": "لیلا", "sath_daneshjo": "B2"})
    first = client.get(f"/api/v1/kelas/{k['id']}/list").json()
    assert first["source"] == "database"
    assert first["tedad"] == 1
    second = client.get(f"/api/v1/kelas/{k['id']}/list").json()
    assert second["source"] == "cache"
