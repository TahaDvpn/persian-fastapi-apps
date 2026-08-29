def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_claim_and_approve(client):
    b = client.post("/api/v1/bimeha", json={"shomare_bime": "B-1", "nam_bimegozar": "علی", "saghf_pushesh": 10000000}).json()
    d = client.post("/api/v1/darkhastha", json={"bime_id": b["id"], "mablagh": 500000, "sharh": "تصادف"})
    assert d.status_code == 201
    ok = client.post(f"/api/v1/darkhastha/{d.json()['id']}/tasvib")
    assert ok.status_code == 200 and ok.json()["vaziat"] == "tasvib"


def test_over_cap(client):
    b = client.post("/api/v1/bimeha", json={"shomare_bime": "B-2", "nam_bimegozar": "ب", "saghf_pushesh": 100}).json()
    bad = client.post("/api/v1/darkhastha", json={"bime_id": b["id"], "mablagh": 200, "sharh": "x"})
    assert bad.status_code == 422
    assert "سقف پوشش" in bad.json()["detail"]


def test_cancelled_policy(client):
    b = client.post("/api/v1/bimeha", json={"shomare_bime": "B-3", "nam_bimegozar": "ج", "saghf_pushesh": 100}).json()
    client.post(f"/api/v1/bimeha/{b['id']}/laghv")
    bad = client.post("/api/v1/darkhastha", json={"bime_id": b["id"], "mablagh": 10, "sharh": "x"})
    assert bad.status_code == 422
    assert "لغو" in bad.json()["detail"]


def test_duplicate_shomare(client):
    body = {"shomare_bime": "B-4", "nam_bimegozar": "د", "saghf_pushesh": 1}
    client.post("/api/v1/bimeha", json=body)
    assert client.post("/api/v1/bimeha", json=body).status_code == 409


def test_double_decide(client):
    b = client.post("/api/v1/bimeha", json={"shomare_bime": "B-5", "nam_bimegozar": "ه", "saghf_pushesh": 100}).json()
    d = client.post("/api/v1/darkhastha", json={"bime_id": b["id"], "mablagh": 10, "sharh": "x"}).json()
    client.post(f"/api/v1/darkhastha/{d['id']}/rad")
    bad = client.post(f"/api/v1/darkhastha/{d['id']}/tasvib")
    assert bad.status_code == 409


def test_amar_cache(client):
    b = client.post("/api/v1/bimeha", json={"shomare_bime": "B-6", "nam_bimegozar": "و", "saghf_pushesh": 100}).json()
    client.post("/api/v1/darkhastha", json={"bime_id": b["id"], "mablagh": 10, "sharh": "x"})
    first = client.get("/api/v1/amar/montazer").json()
    assert first["tedad_montazer"] == 1 and first["manba"] == "database"
    assert client.get("/api/v1/amar/montazer").json()["manba"] == "cache"
