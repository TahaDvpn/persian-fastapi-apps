def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def _salon(client, nam="گل‌گیسو", sandal=1):
    r = client.post("/api/v1/salonha", json={"nam": nam, "shahr": "تهران", "tedad_sandal": sandal})
    assert r.status_code == 201, r.text
    return r.json()


def test_nobat_ok_va_tadakhol(client):
    salon = _salon(client)
    kh = client.post(
        f"/api/v1/salonha/{salon['id']}/khadamat",
        json={"nam": "کوتاهی", "modat_daghighe": 45, "gheymat_rial": 350_000},
    ).json()
    body = {
        "salon_id": salon["id"],
        "khadamat_id": kh["id"],
        "moshtari_nam": "مریم",
        "saat_shoru": "2026-08-25T10:00:00Z",
        "saat_payan": "2026-08-25T11:00:00Z",
    }
    assert client.post("/api/v1/nobatha", json=body).status_code == 201
    clash = dict(body)
    clash["moshtari_nam"] = "سارا"
    clash["saat_shoru"] = "2026-08-25T10:30:00Z"
    clash["saat_payan"] = "2026-08-25T11:30:00Z"
    r = client.post("/api/v1/nobatha", json=clash)
    assert r.status_code == 409
    assert "تداخل" in r.json()["detail"]


def test_do_sandal_hamzaman(client):
    salon = _salon(client, sandal=2)
    kh = client.post(
        f"/api/v1/salonha/{salon['id']}/khadamat",
        json={"nam": "رنگ", "modat_daghighe": 90, "gheymat_rial": 1_200_000},
    ).json()
    body = {
        "salon_id": salon["id"],
        "khadamat_id": kh["id"],
        "moshtari_nam": "آوا",
        "saat_shoru": "2026-08-25T12:00:00Z",
        "saat_payan": "2026-08-25T13:00:00Z",
    }
    assert client.post("/api/v1/nobatha", json=body).status_code == 201
    body2 = dict(body)
    body2["moshtari_nam"] = "نیکا"
    assert client.post("/api/v1/nobatha", json=body2).status_code == 201


def test_laghv_azad_mikonad(client):
    salon = _salon(client)
    kh = client.post(
        f"/api/v1/salonha/{salon['id']}/khadamat",
        json={"nam": "براشینگ", "modat_daghighe": 30, "gheymat_rial": 200_000},
    ).json()
    body = {
        "salon_id": salon["id"],
        "khadamat_id": kh["id"],
        "moshtari_nam": "لیلا",
        "saat_shoru": "2026-08-25T14:00:00Z",
        "saat_payan": "2026-08-25T15:00:00Z",
    }
    nobat = client.post("/api/v1/nobatha", json=body).json()
    assert client.delete(f"/api/v1/nobatha/{nobat['id']}").status_code == 204
    body["moshtari_nam"] = "مهسا"
    assert client.post("/api/v1/nobatha", json=body).status_code == 201


def test_payan_ghabl_shoru(client):
    salon = _salon(client)
    kh = client.post(
        f"/api/v1/salonha/{salon['id']}/khadamat",
        json={"nam": "اصلاح", "modat_daghighe": 20, "gheymat_rial": 150_000},
    ).json()
    r = client.post(
        "/api/v1/nobatha",
        json={
            "salon_id": salon["id"],
            "khadamat_id": kh["id"],
            "moshtari_nam": "آرش",
            "saat_shoru": "2026-08-25T16:00:00Z",
            "saat_payan": "2026-08-25T15:00:00Z",
        },
    )
    assert r.status_code == 422


def test_salon_nist(client):
    assert client.get("/api/v1/salonha/9").status_code == 404
