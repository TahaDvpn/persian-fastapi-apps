def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_register_and_cache(client):
    h = client.post("/api/v1/hamayeshha", json={"nam": "پایتون", "tarikh": "2026-09-01", "zarfiat": 20, "gheymat": 1000000}).json()
    s = client.post("/api/v1/sabtha", json={"hamayesh_id": h["id"], "nam_sherkatkonande": "علی", "shomare_melli": "0011111111", "noe_bilit": "adi"})
    assert s.status_code == 201
    assert s.json()["gheymat"] == 1000000
    first = client.get(f"/api/v1/hamayeshha/{h['id']}/mande").json()
    assert first["mande"] == 19 and first["manba"] == "database"
    assert client.get(f"/api/v1/hamayeshha/{h['id']}/mande").json()["manba"] == "cache"


def test_duplicate_melli(client):
    h = client.post("/api/v1/hamayeshha", json={"nam": "جنگو", "tarikh": "2026-09-02", "zarfiat": 10, "gheymat": 1}).json()
    body = {"hamayesh_id": h["id"], "nam_sherkatkonande": "ب", "shomare_melli": "2222222222", "noe_bilit": "adi"}
    client.post("/api/v1/sabtha", json=body)
    bad = client.post("/api/v1/sabtha", json=body)
    assert bad.status_code == 409
    assert "کد ملی" in bad.json()["detail"]


def test_vip_cap(client):
    h = client.post("/api/v1/hamayeshha", json={"nam": "داده", "tarikh": "2026-09-03", "zarfiat": 10, "gheymat": 100}).json()
    ok = client.post("/api/v1/sabtha", json={"hamayesh_id": h["id"], "nam_sherkatkonande": "ج", "shomare_melli": "3333333333", "noe_bilit": "vip"})
    assert ok.status_code == 201
    assert ok.json()["gheymat"] == 150
    bad = client.post("/api/v1/sabtha", json={"hamayesh_id": h["id"], "nam_sherkatkonande": "د", "shomare_melli": "4444444444", "noe_bilit": "vip"})
    assert bad.status_code == 422
    assert "VIP" in bad.json()["detail"]


def test_closed(client):
    h = client.post("/api/v1/hamayeshha", json={"nam": "امنیت", "tarikh": "2026-09-04", "zarfiat": 5, "gheymat": 1}).json()
    client.post(f"/api/v1/hamayeshha/{h['id']}/baste")
    bad = client.post("/api/v1/sabtha", json={"hamayesh_id": h["id"], "nam_sherkatkonande": "ه", "shomare_melli": "5555555555", "noe_bilit": "adi"})
    assert bad.status_code == 422
    assert "بسته" in bad.json()["detail"]


def test_full(client):
    h = client.post("/api/v1/hamayeshha", json={"nam": "کوتاه", "tarikh": "2026-09-05", "zarfiat": 1, "gheymat": 1}).json()
    client.post("/api/v1/sabtha", json={"hamayesh_id": h["id"], "nam_sherkatkonande": "و", "shomare_melli": "6666666666", "noe_bilit": "adi"})
    bad = client.post("/api/v1/sabtha", json={"hamayesh_id": h["id"], "nam_sherkatkonande": "ز", "shomare_melli": "7777777777", "noe_bilit": "adi"})
    assert bad.status_code == 422
    assert "ظرفیت" in bad.json()["detail"]


def test_missing(client):
    assert client.post("/api/v1/sabtha", json={"hamayesh_id": 9, "nam_sherkatkonande": "ح", "shomare_melli": "8888888888", "noe_bilit": "adi"}).status_code == 404
