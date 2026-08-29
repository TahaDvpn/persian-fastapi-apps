def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_duplicate_nam(client):
    client.post("/api/v1/campaigns", json={"nam": "مدرسه", "hadaf_mablagh": 1000})
    assert client.post("/api/v1/campaigns", json={"nam": "مدرسه", "hadaf_mablagh": 500}).status_code == 409


def test_komak_and_auto_close(client):
    c = client.post("/api/v1/campaigns", json={"nam": "دارو", "hadaf_mablagh": 100}).json()
    first = client.post(f"/api/v1/campaigns/{c['id']}/komak", json={"nam_komakkonande": "علی", "mablagh": 60})
    assert first.status_code == 201
    second = client.post(f"/api/v1/campaigns/{c['id']}/komak", json={"nam_komakkonande": "رضا", "mablagh": 40})
    assert second.status_code == 201
    assert client.get(f"/api/v1/campaigns/{c['id']}/kholase").json()["vaziat"] == "baste"


def test_over_goal_rejected(client):
    c = client.post("/api/v1/campaigns", json={"nam": "آب", "hadaf_mablagh": 50}).json()
    resp = client.post(f"/api/v1/campaigns/{c['id']}/komak", json={"nam_komakkonande": "مینا", "mablagh": 80})
    assert resp.status_code == 422


def test_closed_rejects_komak(client):
    c = client.post("/api/v1/campaigns", json={"nam": "کتاب", "hadaf_mablagh": 200}).json()
    client.post(f"/api/v1/campaigns/{c['id']}/bastan")
    resp = client.post(f"/api/v1/campaigns/{c['id']}/komak", json={"nam_komakkonande": "سارا", "mablagh": 10})
    assert resp.status_code == 409


def test_kholase_cache(client):
    c = client.post("/api/v1/campaigns", json={"nam": "غذا", "hadaf_mablagh": 300}).json()
    client.post(f"/api/v1/campaigns/{c['id']}/komak", json={"nam_komakkonande": "نادر", "mablagh": 20})
    first = client.get(f"/api/v1/campaigns/{c['id']}/kholase").json()
    assert first["source"] == "database"
    assert first["jam_komak"] == 20
    second = client.get(f"/api/v1/campaigns/{c['id']}/kholase").json()
    assert second["source"] == "cache"


def test_missing_campaign(client):
    assert client.get("/api/v1/campaigns/99/kholase").status_code == 404


def test_bastan_twice(client):
    c = client.post("/api/v1/campaigns", json={"nam": "پوشاک", "hadaf_mablagh": 80}).json()
    assert client.post(f"/api/v1/campaigns/{c['id']}/bastan").status_code == 200
    assert client.post(f"/api/v1/campaigns/{c['id']}/bastan").status_code == 409
