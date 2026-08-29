def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_order_and_cancel_restores(client):
    m = client.post("/api/v1/mahsulha", json={"nam": "کتاب", "gheymat": 100000, "mojudi": 5}).json()
    s = client.post("/api/v1/sefarshha", json={"mahsul_id": m["id"], "tedad": 2, "nam_kharidar": "علی", "shomare_tamas": "09120000001"})
    assert s.status_code == 201
    assert s.json()["gheymat_kol"] == 200000
    assert client.get(f"/api/v1/mahsulha/{m['id']}/mojudi").json()["mojudi"] == 3
    client.post(f"/api/v1/sefarshha/{s.json()['id']}/laghv")
    assert client.get("/api/v1/mahsulha").json()[0]["mojudi"] == 5


def test_insufficient(client):
    m = client.post("/api/v1/mahsulha", json={"nam": "قلم", "gheymat": 1, "mojudi": 1}).json()
    bad = client.post("/api/v1/sefarshha", json={"mahsul_id": m["id"], "tedad": 5, "nam_kharidar": "ب", "shomare_tamas": "09120000002"})
    assert bad.status_code == 422
    assert "موجودی" in bad.json()["detail"]


def test_zero_stock_namojud(client):
    m = client.post("/api/v1/mahsulha", json={"nam": "دفتر", "gheymat": 1, "mojudi": 1}).json()
    client.post("/api/v1/sefarshha", json={"mahsul_id": m["id"], "tedad": 1, "nam_kharidar": "ج", "shomare_tamas": "09120000003"})
    assert client.get("/api/v1/mahsulha").json()[0]["vaziat"] == "namojud"
    bad = client.post("/api/v1/sefarshha", json={"mahsul_id": m["id"], "tedad": 1, "nam_kharidar": "د", "shomare_tamas": "09120000004"})
    assert bad.status_code == 422
    assert "ناموجود" in bad.json()["detail"]


def test_mojudi_cache(client):
    m = client.post("/api/v1/mahsulha", json={"nam": "پاک‌کن", "gheymat": 1, "mojudi": 4}).json()
    first = client.get(f"/api/v1/mahsulha/{m['id']}/mojudi").json()
    assert first["manba"] == "database"
    assert client.get(f"/api/v1/mahsulha/{m['id']}/mojudi").json()["manba"] == "cache"


def test_missing(client):
    assert client.post("/api/v1/sefarshha", json={"mahsul_id": 9, "tedad": 1, "nam_kharidar": "ه", "shomare_tamas": "09120000005"}).status_code == 404


def test_double_cancel(client):
    m = client.post("/api/v1/mahsulha", json={"nam": "خط‌کش", "gheymat": 1, "mojudi": 3}).json()
    s = client.post("/api/v1/sefarshha", json={"mahsul_id": m["id"], "tedad": 1, "nam_kharidar": "و", "shomare_tamas": "09120000006"}).json()
    client.post(f"/api/v1/sefarshha/{s['id']}/laghv")
    assert client.post(f"/api/v1/sefarshha/{s['id']}/laghv").status_code == 409
