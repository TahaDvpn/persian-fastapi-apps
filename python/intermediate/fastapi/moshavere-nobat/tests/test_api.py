def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_tadakhol_nobat(client):
    m = client.post(
        "/api/v1/moshaverha",
        json={"nam": "دکتر رضایی", "reshte": "خانواده", "mablagh_jalase_rial": 800_000},
    ).json()
    body = {
        "moshaver_id": m["id"],
        "moshtari_nam": "سارا",
        "saat_shoru": "2026-08-25T09:00:00Z",
        "saat_payan": "2026-08-25T10:00:00Z",
    }
    assert client.post("/api/v1/nobatha", json=body).status_code == 201
    clash = dict(body)
    clash["moshtari_nam"] = "نرگس"
    clash["saat_shoru"] = "2026-08-25T09:30:00Z"
    clash["saat_payan"] = "2026-08-25T10:30:00Z"
    r = client.post("/api/v1/nobatha", json=clash)
    assert r.status_code == 409
    assert "نوبت دیگری" in r.json()["detail"]


def test_moshaver_digar_hamzaman(client):
    a = client.post("/api/v1/moshaverha", json={"nam": "الف", "reshte": "تحصیلی", "mablagh_jalase_rial": 500_000}).json()
    b = client.post("/api/v1/moshaverha", json={"nam": "ب", "reshte": "تحصیلی", "mablagh_jalase_rial": 500_000}).json()
    slot = {"saat_shoru": "2026-08-25T11:00:00Z", "saat_payan": "2026-08-25T12:00:00Z"}
    assert client.post("/api/v1/nobatha", json={"moshaver_id": a["id"], "moshtari_nam": "ک1", **slot}).status_code == 201
    assert client.post("/api/v1/nobatha", json={"moshaver_id": b["id"], "moshtari_nam": "ک2", **slot}).status_code == 201


def test_laghv(client):
    m = client.post("/api/v1/moshaverha", json={"nam": "پ", "reshte": "شغلی", "mablagh_jalase_rial": 400_000}).json()
    n = client.post(
        "/api/v1/nobatha",
        json={
            "moshaver_id": m["id"],
            "moshtari_nam": "امید",
            "saat_shoru": "2026-08-25T13:00:00Z",
            "saat_payan": "2026-08-25T14:00:00Z",
        },
    ).json()
    assert client.delete(f"/api/v1/nobatha/{n['id']}").status_code == 204
    again = client.post(
        "/api/v1/nobatha",
        json={
            "moshaver_id": m["id"],
            "moshtari_nam": "کیان",
            "saat_shoru": "2026-08-25T13:00:00Z",
            "saat_payan": "2026-08-25T14:00:00Z",
        },
    )
    assert again.status_code == 201


def test_moshaver_nist(client):
    r = client.post(
        "/api/v1/nobatha",
        json={
            "moshaver_id": 9,
            "moshtari_nam": "x",
            "saat_shoru": "2026-08-25T15:00:00Z",
            "saat_payan": "2026-08-25T16:00:00Z",
        },
    )
    assert r.status_code == 404


def test_zaman_ghalat(client):
    m = client.post("/api/v1/moshaverha", json={"nam": "ت", "reshte": "عمومی", "mablagh_jalase_rial": 1}).json()
    r = client.post(
        "/api/v1/nobatha",
        json={
            "moshaver_id": m["id"],
            "moshtari_nam": "y",
            "saat_shoru": "2026-08-25T17:00:00Z",
            "saat_payan": "2026-08-25T16:00:00Z",
        },
    )
    assert r.status_code == 422
