def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_create_baste_and_cache(client):
    resp = client.post(
        "/api/v1/baste",
        json={"nam": "طلایی", "gheymat_nafar": 450000, "min_nafar": 20, "max_nafar": 80},
    )
    assert resp.status_code == 201
    first = client.get("/api/v1/baste").json()
    assert first["manba"] == "database"
    assert first["baste_ha"][0]["nam"] == "طلایی"
    second = client.get("/api/v1/baste").json()
    assert second["manba"] == "cache"


def test_duplicate_nam(client):
    client.post("/api/v1/baste", json={"nam": "نقره", "gheymat_nafar": 300000, "min_nafar": 10, "max_nafar": 40})
    bad = client.post("/api/v1/baste", json={"nam": "نقره", "gheymat_nafar": 1, "min_nafar": 1, "max_nafar": 2})
    assert bad.status_code == 409
    assert "تکراری" in bad.json()["detail"]


def test_max_less_than_min(client):
    resp = client.post("/api/v1/baste", json={"nam": "بد", "gheymat_nafar": 1, "min_nafar": 10, "max_nafar": 2})
    assert resp.status_code == 422
    assert "حداکثر" in resp.json()["detail"]


def test_order_out_of_range(client):
    baste = client.post(
        "/api/v1/baste",
        json={"nam": "برنز", "gheymat_nafar": 200000, "min_nafar": 15, "max_nafar": 30},
    ).json()
    bad = client.post(
        "/api/v1/sefaresh",
        json={"baste_id": baste["id"], "nam_moshtari": "شرکت نور", "tedad_nafar": 5, "tarikh": "2026-09-01"},
    )
    assert bad.status_code == 422
    assert "محدوده" in bad.json()["detail"]


def test_inactive_package(client):
    baste = client.post(
        "/api/v1/baste",
        json={"nam": "قدیمی", "gheymat_nafar": 100000, "min_nafar": 5, "max_nafar": 10, "faal": False},
    ).json()
    bad = client.post(
        "/api/v1/sefaresh",
        json={"baste_id": baste["id"], "nam_moshtari": "احمد", "tedad_nafar": 6, "tarikh": "2026-09-02"},
    )
    assert bad.status_code == 409
    assert "غیرفعال" in bad.json()["detail"]


def test_order_total_and_cancel(client):
    baste = client.post(
        "/api/v1/baste",
        json={"nam": "الماس", "gheymat_nafar": 500000, "min_nafar": 10, "max_nafar": 50},
    ).json()
    sefaresh = client.post(
        "/api/v1/sefaresh",
        json={"baste_id": baste["id"], "nam_moshtari": "هلدینگ پارس", "tedad_nafar": 12, "tarikh": "2026-09-03"},
    ).json()
    assert sefaresh["mablagh_kol"] == 6000000
    assert sefaresh["vaziat"] == "sabt_shode"
    cancelled = client.post(f"/api/v1/sefaresh/{sefaresh['id']}/laghv").json()
    assert cancelled["vaziat"] == "laghv_shode"
    again = client.post(f"/api/v1/sefaresh/{sefaresh['id']}/laghv")
    assert again.status_code == 409


def test_missing_baste(client):
    resp = client.post(
        "/api/v1/sefaresh",
        json={"baste_id": 99, "nam_moshtari": "ناشناس", "tedad_nafar": 10, "tarikh": "2026-09-04"},
    )
    assert resp.status_code == 404
    assert resp.json()["detail"] == "بسته پیدا نشد"
