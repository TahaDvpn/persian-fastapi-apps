def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_create_gol(client):
    resp = client.post("/api/v1/gol", json={"nam": "رز قرمز", "rang": "ghermez", "gheymat": 80000, "mojoodi": 12})
    assert resp.status_code == 201
    assert resp.json()["nam"] == "رز قرمز"


def test_duplicate_nam(client):
    client.post("/api/v1/gol", json={"nam": "میخک", "rang": "sefid", "gheymat": 40000, "mojoodi": 5})
    bad = client.post("/api/v1/gol", json={"nam": "میخک", "rang": "sorati", "gheymat": 1, "mojoodi": 1})
    assert bad.status_code == 409
    assert "تکراری" in bad.json()["detail"]


def test_oversell(client):
    gol = client.post("/api/v1/gol", json={"nam": "لیلیوم", "rang": "sefid", "gheymat": 120000, "mojoodi": 3}).json()
    bad = client.post(
        "/api/v1/sefaresh",
        json={"gol_id": gol["id"], "nam_kharidar": "مریم", "tedad": 5, "matn_cart": "تبریک"},
    )
    assert bad.status_code == 409
    assert bad.json()["detail"] == "موجودی گل کافی نیست"


def test_order_decrements_stock(client):
    gol = client.post("/api/v1/gol", json={"nam": "آفتابگردان", "rang": "zard", "gheymat": 50000, "mojoodi": 10}).json()
    sefaresh = client.post(
        "/api/v1/sefaresh",
        json={"gol_id": gol["id"], "nam_kharidar": "حسین", "tedad": 4, "matn_cart": ""},
    ).json()
    assert sefaresh["mablagh"] == 200000
    stock = client.get(f"/api/v1/gol/{gol['id']}/mojoodi").json()
    assert stock["mojoodi"] == 6
    assert stock["manba"] == "database"
    cached = client.get(f"/api/v1/gol/{gol['id']}/mojoodi").json()
    assert cached["manba"] == "cache"


def test_cancel_restores_stock(client):
    gol = client.post("/api/v1/gol", json={"nam": "ارکیده", "rang": "banafsh", "gheymat": 200000, "mojoodi": 2}).json()
    sefaresh = client.post(
        "/api/v1/sefaresh",
        json={"gol_id": gol["id"], "nam_kharidar": "زهرا", "tedad": 2},
    ).json()
    client.post(f"/api/v1/sefaresh/{sefaresh['id']}/laghv")
    stock = client.get(f"/api/v1/gol/{gol['id']}/mojoodi").json()
    assert stock["mojoodi"] == 2
    again = client.post(f"/api/v1/sefaresh/{sefaresh['id']}/laghv")
    assert again.status_code == 409


def test_missing_gol(client):
    resp = client.post("/api/v1/sefaresh", json={"gol_id": 9, "nam_kharidar": "ناشناس", "tedad": 1})
    assert resp.status_code == 404
    assert resp.json()["detail"] == "گل پیدا نشد"


def test_missing_sefaresh_cancel(client):
    assert client.post("/api/v1/sefaresh/99/laghv").json()["detail"] == "سفارش پیدا نشد"
