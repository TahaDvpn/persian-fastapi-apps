def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_forward_status(client):
    s = client.post("/api/v1/sakhtemanha", json={"nam": "برج آفتاب", "address": "ونک"}).json()
    t = client.post("/api/v1/ticketha", json={"sakhteman_id": s["id"], "onvan": "آسانسور", "sharh": "گیر کرده", "olaviat": "bala"}).json()
    assert t["vaziat"] == "jadid"
    mid = client.post(f"/api/v1/ticketha/{t['id']}/vaziat", json={"vaziat": "dar_hal"})
    assert mid.status_code == 200 and mid.json()["vaziat"] == "dar_hal"
    done = client.post(f"/api/v1/ticketha/{t['id']}/vaziat", json={"vaziat": "tamam"})
    assert done.status_code == 200 and done.json()["vaziat"] == "tamam"


def test_skip_status(client):
    s = client.post("/api/v1/sakhtemanha", json={"nam": "B", "address": "A"}).json()
    t = client.post("/api/v1/ticketha", json={"sakhteman_id": s["id"], "onvan": "آب", "sharh": "نشتی", "olaviat": "paiin"}).json()
    bad = client.post(f"/api/v1/ticketha/{t['id']}/vaziat", json={"vaziat": "tamam"})
    assert bad.status_code == 422
    assert "یکی‌یکی" in bad.json()["detail"]


def test_backward_rejected(client):
    s = client.post("/api/v1/sakhtemanha", json={"nam": "C", "address": "A"}).json()
    t = client.post("/api/v1/ticketha", json={"sakhteman_id": s["id"], "onvan": "برق", "sharh": "قطع", "olaviat": "motavaset"}).json()
    client.post(f"/api/v1/ticketha/{t['id']}/vaziat", json={"vaziat": "dar_hal"})
    bad = client.post(f"/api/v1/ticketha/{t['id']}/vaziat", json={"vaziat": "jadid"})
    assert bad.status_code == 422
    assert "به جلو" in bad.json()["detail"]


def test_missing_building(client):
    bad = client.post("/api/v1/ticketha", json={"sakhteman_id": 9, "onvan": "x", "sharh": "y", "olaviat": "paiin"})
    assert bad.status_code == 404


def test_amar_cache(client):
    s = client.post("/api/v1/sakhtemanha", json={"nam": "D", "address": "A"}).json()
    client.post("/api/v1/ticketha", json={"sakhteman_id": s["id"], "onvan": "x", "sharh": "y", "olaviat": "paiin"})
    first = client.get("/api/v1/amar/baz").json()
    assert first["tedad_baz"] == 1 and first["manba"] == "database"
    assert client.get("/api/v1/amar/baz").json()["manba"] == "cache"


def test_missing_ticket(client):
    assert client.post("/api/v1/ticketha/99/vaziat", json={"vaziat": "dar_hal"}).status_code == 404
