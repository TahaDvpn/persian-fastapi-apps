ZAMAN = "2026-08-25T18:00:00Z"


def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_reserve_and_remaining(client):
    s = client.post("/api/v1/sansha", json={"nam_film": "جدایی", "zaman": ZAMAN, "zarfiat": 3, "gheymat": 150000}).json()
    b = client.post("/api/v1/bilitha", json={"sans_id": s["id"], "nam_moshtari": "علی", "shomare_sandali": "A1"})
    assert b.status_code == 201
    first = client.get(f"/api/v1/sansha/{s['id']}/mande").json()
    assert first["mande"] == 2 and first["manba"] == "database"
    assert client.get(f"/api/v1/sansha/{s['id']}/mande").json()["manba"] == "cache"


def test_duplicate_seat(client):
    s = client.post("/api/v1/sansha", json={"nam_film": "فروشنده", "zaman": ZAMAN, "zarfiat": 5, "gheymat": 1}).json()
    body = {"sans_id": s["id"], "nam_moshtari": "ب", "shomare_sandali": "B2"}
    client.post("/api/v1/bilitha", json=body)
    bad = client.post("/api/v1/bilitha", json=body)
    assert bad.status_code == 409
    assert "صندلی" in bad.json()["detail"]


def test_capacity(client):
    s = client.post("/api/v1/sansha", json={"nam_film": "درباره الی", "zaman": ZAMAN, "zarfiat": 1, "gheymat": 1}).json()
    client.post("/api/v1/bilitha", json={"sans_id": s["id"], "nam_moshtari": "ج", "shomare_sandali": "C1"})
    bad = client.post("/api/v1/bilitha", json={"sans_id": s["id"], "nam_moshtari": "د", "shomare_sandali": "C2"})
    assert bad.status_code == 422
    assert "ظرفیت" in bad.json()["detail"]


def test_cancel_frees_seat(client):
    s = client.post("/api/v1/sansha", json={"nam_film": "گذشته", "zaman": ZAMAN, "zarfiat": 1, "gheymat": 1}).json()
    b = client.post("/api/v1/bilitha", json={"sans_id": s["id"], "nam_moshtari": "ه", "shomare_sandali": "D1"}).json()
    client.post(f"/api/v1/bilitha/{b['id']}/laghv")
    again = client.post("/api/v1/bilitha", json={"sans_id": s["id"], "nam_moshtari": "و", "shomare_sandali": "D1"})
    assert again.status_code == 201


def test_double_cancel(client):
    s = client.post("/api/v1/sansha", json={"nam_film": "خورشید", "zaman": ZAMAN, "zarfiat": 2, "gheymat": 1}).json()
    b = client.post("/api/v1/bilitha", json={"sans_id": s["id"], "nam_moshtari": "ز", "shomare_sandali": "E1"}).json()
    client.post(f"/api/v1/bilitha/{b['id']}/laghv")
    assert client.post(f"/api/v1/bilitha/{b['id']}/laghv").status_code == 409


def test_missing_sans(client):
    assert client.post("/api/v1/bilitha", json={"sans_id": 9, "nam_moshtari": "ح", "shomare_sandali": "F1"}).status_code == 404
