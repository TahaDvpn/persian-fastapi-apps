def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_rent_and_end(client):
    m = client.post("/api/v1/melkha", json={"nam": "واحد ۱", "address": "سعادت‌آباد", "gheymat_mahane": 20000000}).json()
    g = client.post(
        "/api/v1/gharardadha",
        json={
            "melk_id": m["id"],
            "nam_mostajer": "علی",
            "shomare_melli": "0011111111",
            "tarikh_shoro": "2026-01-01",
            "tarikh_payan": "2026-12-31",
        },
    )
    assert g.status_code == 201
    assert client.get("/api/v1/melkha").json()[0]["vaziat"] == "por"
    ended = client.post(f"/api/v1/gharardadha/{g.json()['id']}/payan")
    assert ended.json()["vaziat"] == "payan"
    assert client.get("/api/v1/melkha").json()[0]["vaziat"] == "khali"


def test_overlap_rejected(client):
    m = client.post("/api/v1/melkha", json={"nam": "واحد ۲", "address": "A", "gheymat_mahane": 1}).json()
    client.post(
        "/api/v1/gharardadha",
        json={"melk_id": m["id"], "nam_mostajer": "ب", "shomare_melli": "1111111111", "tarikh_shoro": "2026-03-01", "tarikh_payan": "2026-09-01"},
    )
    bad = client.post(
        "/api/v1/gharardadha",
        json={"melk_id": m["id"], "nam_mostajer": "ج", "shomare_melli": "2222222222", "tarikh_shoro": "2026-06-01", "tarikh_payan": "2026-12-01"},
    )
    assert bad.status_code == 409
    assert "هم‌پوشان" in bad.json()["detail"]


def test_adjacent_ok(client):
    m = client.post("/api/v1/melkha", json={"nam": "واحد ۳", "address": "A", "gheymat_mahane": 1}).json()
    first = client.post(
        "/api/v1/gharardadha",
        json={"melk_id": m["id"], "nam_mostajer": "د", "shomare_melli": "3333333333", "tarikh_shoro": "2026-01-01", "tarikh_payan": "2026-06-01"},
    )
    client.post(f"/api/v1/gharardadha/{first.json()['id']}/payan")
    second = client.post(
        "/api/v1/gharardadha",
        json={"melk_id": m["id"], "nam_mostajer": "ه", "shomare_melli": "4444444444", "tarikh_shoro": "2026-06-01", "tarikh_payan": "2026-12-01"},
    )
    assert second.status_code == 201


def test_bad_dates(client):
    m = client.post("/api/v1/melkha", json={"nam": "واحد ۴", "address": "A", "gheymat_mahane": 1}).json()
    bad = client.post(
        "/api/v1/gharardadha",
        json={"melk_id": m["id"], "nam_mostajer": "و", "shomare_melli": "5555555555", "tarikh_shoro": "2026-06-01", "tarikh_payan": "2026-01-01"},
    )
    assert bad.status_code == 422


def test_missing_melk(client):
    bad = client.post(
        "/api/v1/gharardadha",
        json={"melk_id": 9, "nam_mostajer": "ز", "shomare_melli": "6666666666", "tarikh_shoro": "2026-01-01", "tarikh_payan": "2026-02-01"},
    )
    assert bad.status_code == 404


def test_amar_cache(client):
    m = client.post("/api/v1/melkha", json={"nam": "واحد ۵", "address": "A", "gheymat_mahane": 1}).json()
    client.post(
        "/api/v1/gharardadha",
        json={"melk_id": m["id"], "nam_mostajer": "ح", "shomare_melli": "7777777777", "tarikh_shoro": "2026-01-01", "tarikh_payan": "2026-02-01"},
    )
    first = client.get("/api/v1/amar/faal").json()
    assert first["tedad_faal"] == 1 and first["manba"] == "database"
    assert client.get("/api/v1/amar/faal").json()["manba"] == "cache"
