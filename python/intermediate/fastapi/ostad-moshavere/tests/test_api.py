def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_slot_overlap(client):
    o = client.post("/api/v1/ostad", json={"nam": "دکتر حسینی", "grooh_amoozeshi": "riyazi"}).json()
    ok = client.post(
        "/api/v1/slot",
        json={"ostad_id": o["id"], "starts_at": "2026-08-25T10:00:00Z", "ends_at": "2026-08-25T11:00:00Z", "zarfiat": 2},
    )
    assert ok.status_code == 201
    bad = client.post(
        "/api/v1/slot",
        json={"ostad_id": o["id"], "starts_at": "2026-08-25T10:30:00Z", "ends_at": "2026-08-25T11:30:00Z", "zarfiat": 2},
    )
    assert bad.status_code == 409


def test_capacity(client):
    o = client.post("/api/v1/ostad", json={"nam": "دکتر کاظمی", "grooh_amoozeshi": "fizik"}).json()
    s = client.post(
        "/api/v1/slot",
        json={"ostad_id": o["id"], "starts_at": "2026-08-25T14:00:00Z", "ends_at": "2026-08-25T15:00:00Z", "zarfiat": 1},
    ).json()
    assert client.post(f"/api/v1/slot/{s['id']}/rezerv", json={"nam_daneshjo": "علی"}).status_code == 201
    assert client.post(f"/api/v1/slot/{s['id']}/rezerv", json={"nam_daneshjo": "رضا"}).status_code == 409


def test_duplicate_student(client):
    o = client.post("/api/v1/ostad", json={"nam": "دکتر نوری", "grooh_amoozeshi": "shimi"}).json()
    s = client.post(
        "/api/v1/slot",
        json={"ostad_id": o["id"], "starts_at": "2026-08-25T09:00:00Z", "ends_at": "2026-08-25T10:00:00Z", "zarfiat": 3},
    ).json()
    client.post(f"/api/v1/slot/{s['id']}/rezerv", json={"nam_daneshjo": "مینا"})
    assert client.post(f"/api/v1/slot/{s['id']}/rezerv", json={"nam_daneshjo": "مینا"}).status_code == 409


def test_cancel_frees(client):
    o = client.post("/api/v1/ostad", json={"nam": "دکتر باقری", "grooh_amoozeshi": "cs"}).json()
    s = client.post(
        "/api/v1/slot",
        json={"ostad_id": o["id"], "starts_at": "2026-08-25T16:00:00Z", "ends_at": "2026-08-25T17:00:00Z", "zarfiat": 1},
    ).json()
    r = client.post(f"/api/v1/slot/{s['id']}/rezerv", json={"nam_daneshjo": "سارا"}).json()
    assert client.delete(f"/api/v1/rezerv/{r['id']}").status_code == 204
    assert client.post(f"/api/v1/slot/{s['id']}/rezerv", json={"nam_daneshjo": "نادر"}).status_code == 201


def test_slot_cache(client):
    o = client.post("/api/v1/ostad", json={"nam": "دکتر شرقی", "grooh_amoozeshi": "omumi"}).json()
    s = client.post(
        "/api/v1/slot",
        json={"ostad_id": o["id"], "starts_at": "2026-08-25T08:00:00Z", "ends_at": "2026-08-25T09:00:00Z", "zarfiat": 4},
    ).json()
    client.post(f"/api/v1/slot/{s['id']}/rezerv", json={"nam_daneshjo": "زهرا"})
    first = client.get(f"/api/v1/slot/{s['id']}").json()
    assert first["source"] == "database"
    assert first["mande"] == 3
    second = client.get(f"/api/v1/slot/{s['id']}").json()
    assert second["source"] == "cache"


def test_bad_time(client):
    o = client.post("/api/v1/ostad", json={"nam": "دکتر غربی", "grooh_amoozeshi": "adab"}).json()
    resp = client.post(
        "/api/v1/slot",
        json={"ostad_id": o["id"], "starts_at": "2026-08-25T11:00:00Z", "ends_at": "2026-08-25T10:00:00Z", "zarfiat": 2},
    )
    assert resp.status_code == 422


def test_missing_ostad(client):
    resp = client.post(
        "/api/v1/slot",
        json={"ostad_id": 99, "starts_at": "2026-08-25T10:00:00Z", "ends_at": "2026-08-25T11:00:00Z", "zarfiat": 2},
    )
    assert resp.status_code == 404
