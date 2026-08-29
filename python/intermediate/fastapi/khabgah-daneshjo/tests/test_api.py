def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_duplicate_shomare(client):
    client.post("/api/v1/otagh", json={"shomare": "101", "zarfiat": 2, "jensiat": "mard"})
    assert client.post("/api/v1/otagh", json={"shomare": "101", "zarfiat": 3, "jensiat": "zan"}).status_code == 409


def test_gender_mismatch(client):
    o = client.post("/api/v1/otagh", json={"shomare": "202", "zarfiat": 2, "jensiat": "zan"}).json()
    resp = client.post(
        "/api/v1/takhsis",
        json={"otagh_id": o["id"], "nam_daneshjo": "علی", "jensiat": "mard", "shomare_daneshjoi": "4001"},
    )
    assert resp.status_code == 422


def test_capacity_enforced(client):
    o = client.post("/api/v1/otagh", json={"shomare": "303", "zarfiat": 1, "jensiat": "mard"}).json()
    ok = client.post(
        "/api/v1/takhsis",
        json={"otagh_id": o["id"], "nam_daneshjo": "رضا", "jensiat": "mard", "shomare_daneshjoi": "4002"},
    )
    assert ok.status_code == 201
    bad = client.post(
        "/api/v1/takhsis",
        json={"otagh_id": o["id"], "nam_daneshjo": "نادر", "jensiat": "mard", "shomare_daneshjoi": "4003"},
    )
    assert bad.status_code == 409


def test_duplicate_student(client):
    a = client.post("/api/v1/otagh", json={"shomare": "404", "zarfiat": 2, "jensiat": "zan"}).json()
    b = client.post("/api/v1/otagh", json={"shomare": "405", "zarfiat": 2, "jensiat": "zan"}).json()
    client.post(
        "/api/v1/takhsis",
        json={"otagh_id": a["id"], "nam_daneshjo": "مینا", "jensiat": "zan", "shomare_daneshjoi": "5001"},
    )
    resp = client.post(
        "/api/v1/takhsis",
        json={"otagh_id": b["id"], "nam_daneshjo": "مینا", "jensiat": "zan", "shomare_daneshjoi": "5001"},
    )
    assert resp.status_code == 409


def test_azad_frees_bed(client):
    o = client.post("/api/v1/otagh", json={"shomare": "506", "zarfiat": 1, "jensiat": "mard"}).json()
    t = client.post(
        "/api/v1/takhsis",
        json={"otagh_id": o["id"], "nam_daneshjo": "حامد", "jensiat": "mard", "shomare_daneshjoi": "6001"},
    ).json()
    assert client.delete(f"/api/v1/takhsis/{t['id']}").status_code == 204
    again = client.post(
        "/api/v1/takhsis",
        json={"otagh_id": o["id"], "nam_daneshjo": "نیما", "jensiat": "mard", "shomare_daneshjoi": "6002"},
    )
    assert again.status_code == 201


def test_eshghal_cache(client):
    o = client.post("/api/v1/otagh", json={"shomare": "707", "zarfiat": 3, "jensiat": "zan"}).json()
    client.post(
        "/api/v1/takhsis",
        json={"otagh_id": o["id"], "nam_daneshjo": "زهرا", "jensiat": "zan", "shomare_daneshjoi": "7001"},
    )
    first = client.get(f"/api/v1/otagh/{o['id']}/eshghal").json()
    assert first["source"] == "database"
    assert first["tedad_eshghal"] == 1
    assert first["mande"] == 2
    second = client.get(f"/api/v1/otagh/{o['id']}/eshghal").json()
    assert second["source"] == "cache"


def test_missing_otagh(client):
    assert client.get("/api/v1/otagh/99/eshghal").status_code == 404
