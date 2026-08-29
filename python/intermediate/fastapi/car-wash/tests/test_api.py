def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_create_with_price(client):
    resp = client.post("/api/v1/ticket", json={"pelak": "12ب345", "nam_ranande": "مجید", "noe_khedmat": "kamel"})
    assert resp.status_code == 201
    assert resp.json()["gheymat"] == 280000
    assert resp.json()["vaziat"] == "sabt_shode"


def test_invalid_service(client):
    resp = client.post("/api/v1/ticket", json={"pelak": "11الف11", "nam_ranande": "علی", "noe_khedmat": "naghsh"})
    assert resp.status_code == 422
    assert "نوع خدمت" in resp.json()["detail"]


def test_duplicate_open_pelak(client):
    client.post("/api/v1/ticket", json={"pelak": "22ج22", "nam_ranande": "رضا", "noe_khedmat": "sakhr"})
    bad = client.post("/api/v1/ticket", json={"pelak": "22ج22", "nam_ranande": "رضا", "noe_khedmat": "polish"})
    assert bad.status_code == 409
    assert "صف کارواش" in bad.json()["detail"]


def test_status_flow(client):
    t = client.post("/api/v1/ticket", json={"pelak": "33د33", "nam_ranande": "نادر", "noe_khedmat": "polish"}).json()
    assert t["gheymat"] == 450000
    early = client.post(f"/api/v1/ticket/{t['id']}/payan")
    assert early.status_code == 409
    assert "شروع نشده" in early.json()["detail"]
    assert client.post(f"/api/v1/ticket/{t['id']}/shoro").json()["vaziat"] == "dar_hal_shostesho"
    assert client.post(f"/api/v1/ticket/{t['id']}/payan").json()["vaziat"] == "tamiz_shode"
    # پلاک آزاد می‌شود
    again = client.post("/api/v1/ticket", json={"pelak": "33د33", "nam_ranande": "نادر", "noe_khedmat": "sakhr"})
    assert again.status_code == 201


def test_saf_cache(client):
    client.post("/api/v1/ticket", json={"pelak": "44ه44", "nam_ranande": "سینا", "noe_khedmat": "sakhr"})
    first = client.get("/api/v1/saf").json()
    assert first["manba"] == "database"
    assert first["tedad_saf"] == 1
    second = client.get("/api/v1/saf").json()
    assert second["manba"] == "cache"


def test_missing_ticket(client):
    resp = client.post("/api/v1/ticket/9/shoro")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "بلیت پیدا نشد"


def test_cannot_start_twice(client):
    t = client.post("/api/v1/ticket", json={"pelak": "55و55", "nam_ranande": "بهرام", "noe_khedmat": "kamel"}).json()
    client.post(f"/api/v1/ticket/{t['id']}/shoro")
    again = client.post(f"/api/v1/ticket/{t['id']}/shoro")
    assert again.status_code == 409
