def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_end_before_start(client):
    p = client.post("/api/v1/pezeshk", json={"nam": "دکتر احمدی", "takhasos": "ghalb"}).json()
    resp = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "علی", "starts_at": "2026-08-25T11:00:00Z", "ends_at": "2026-08-25T10:00:00Z"},
    )
    assert resp.status_code == 422


def test_overlap_rejected(client):
    p = client.post("/api/v1/pezeshk", json={"nam": "دکتر رضوی", "takhasos": "pust"}).json()
    ok = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "مینا", "starts_at": "2026-08-25T10:00:00Z", "ends_at": "2026-08-25T10:30:00Z"},
    )
    assert ok.status_code == 201
    bad = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "رضا", "starts_at": "2026-08-25T10:15:00Z", "ends_at": "2026-08-25T10:45:00Z"},
    )
    assert bad.status_code == 409


def test_buffer_blocks_adjacent(client):
    p = client.post("/api/v1/pezeshk", json={"nam": "دکتر نوری", "takhasos": "dandan"}).json()
    client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "سارا", "starts_at": "2026-08-25T10:00:00Z", "ends_at": "2026-08-25T11:00:00Z"},
    )
    bad = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "نادر", "starts_at": "2026-08-25T11:05:00Z", "ends_at": "2026-08-25T11:30:00Z"},
    )
    assert bad.status_code == 409
    ok = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "لیلا", "starts_at": "2026-08-25T11:15:00Z", "ends_at": "2026-08-25T11:45:00Z"},
    )
    assert ok.status_code == 201


def test_other_doctor_can_overlap(client):
    a = client.post("/api/v1/pezeshk", json={"nam": "الف", "takhasos": "omumi"}).json()
    b = client.post("/api/v1/pezeshk", json={"nam": "ب", "takhasos": "omumi"}).json()
    client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": a["id"], "nam_bimar": "علی", "starts_at": "2026-08-25T10:00:00Z", "ends_at": "2026-08-25T10:30:00Z"},
    )
    other = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": b["id"], "nam_bimar": "رضا", "starts_at": "2026-08-25T10:00:00Z", "ends_at": "2026-08-25T10:30:00Z"},
    )
    assert other.status_code == 201


def test_cancel_frees_slot(client):
    p = client.post("/api/v1/pezeshk", json={"nam": "دکتر کیانی", "takhasos": "maghz"}).json()
    n = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "حامد", "starts_at": "2026-08-25T14:00:00Z", "ends_at": "2026-08-25T14:20:00Z"},
    ).json()
    assert client.delete(f"/api/v1/nobat/{n['id']}").status_code == 204
    again = client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "نیما", "starts_at": "2026-08-25T14:00:00Z", "ends_at": "2026-08-25T14:20:00Z"},
    )
    assert again.status_code == 201


def test_barname_cache(client):
    p = client.post("/api/v1/pezeshk", json={"nam": "دکتر شرقی", "takhasos": "cheshm"}).json()
    client.post(
        "/api/v1/nobat",
        json={"pezeshk_id": p["id"], "nam_bimar": "زهرا", "starts_at": "2026-08-25T09:00:00Z", "ends_at": "2026-08-25T09:20:00Z"},
    )
    first = client.get(f"/api/v1/pezeshk/{p['id']}/barname", params={"on_date": "2026-08-25"}).json()
    assert first["source"] == "database"
    assert len(first["nobatha"]) == 1
    second = client.get(f"/api/v1/pezeshk/{p['id']}/barname", params={"on_date": "2026-08-25"}).json()
    assert second["source"] == "cache"


def test_missing_cancel(client):
    assert client.delete("/api/v1/nobat/999").status_code == 404
