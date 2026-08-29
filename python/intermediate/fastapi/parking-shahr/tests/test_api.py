def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_duplicate_kod(client):
    client.post("/api/v1/mantaghe", json={"kod": "A1", "nam": "ونک", "gheymat_saati": 1000})
    assert client.post("/api/v1/mantaghe", json={"kod": "a1", "nam": "دیگر", "gheymat_saati": 2}).status_code == 409


def test_issue_and_check(client):
    m = client.post("/api/v1/mantaghe", json={"kod": "B", "nam": "تجریش", "gheymat_saati": 2000}).json()
    b = client.post(
        "/api/v1/bilit",
        json={"pelak": "12 ب 345", "mantaghe_id": m["id"], "saat_shoro": "2026-08-25T10:00:00Z", "tedad_saat": 2},
    )
    assert b.status_code == 201
    assert b.json()["mablagh"] == 4000
    chk = client.get("/api/v1/bilit/check", params={"pelak": "12ب345", "now": "2026-08-25T11:00:00Z"})
    assert chk.json()["mojaz"] is True


def test_overlap_rejected(client):
    m = client.post("/api/v1/mantaghe", json={"kod": "C", "nam": "انقلاب", "gheymat_saati": 1500}).json()
    client.post(
        "/api/v1/bilit",
        json={"pelak": "X1", "mantaghe_id": m["id"], "saat_shoro": "2026-08-25T10:00:00Z", "tedad_saat": 3},
    )
    bad = client.post(
        "/api/v1/bilit",
        json={"pelak": "x1", "mantaghe_id": m["id"], "saat_shoro": "2026-08-25T12:00:00Z", "tedad_saat": 2},
    )
    assert bad.status_code == 409


def test_pardakht_then_reissue(client):
    m = client.post("/api/v1/mantaghe", json={"kod": "D", "nam": "آزادی", "gheymat_saati": 1000}).json()
    b = client.post(
        "/api/v1/bilit",
        json={"pelak": "P9", "mantaghe_id": m["id"], "saat_shoro": "2026-08-25T10:00:00Z", "tedad_saat": 1},
    ).json()
    assert client.post(f"/api/v1/bilit/{b['id']}/pardakht").status_code == 200
    again = client.post(
        "/api/v1/bilit",
        json={"pelak": "P9", "mantaghe_id": m["id"], "saat_shoro": "2026-08-25T10:00:00Z", "tedad_saat": 1},
    )
    assert again.status_code == 201


def test_check_cache(client):
    m = client.post("/api/v1/mantaghe", json={"kod": "E", "nam": "صادقیه", "gheymat_saati": 900}).json()
    client.post(
        "/api/v1/bilit",
        json={"pelak": "CACHE1", "mantaghe_id": m["id"], "saat_shoro": "2026-08-25T08:00:00Z", "tedad_saat": 4},
    )
    params = {"pelak": "CACHE1", "now": "2026-08-25T09:00:00Z"}
    assert client.get("/api/v1/bilit/check", params=params).json()["source"] == "database"
    assert client.get("/api/v1/bilit/check", params=params).json()["source"] == "cache"


def test_expire_stale(client):
    m = client.post("/api/v1/mantaghe", json={"kod": "F", "nam": "پونک", "gheymat_saati": 800}).json()
    client.post(
        "/api/v1/bilit",
        json={"pelak": "OLD1", "mantaghe_id": m["id"], "saat_shoro": "2026-08-25T08:00:00Z", "tedad_saat": 1},
    )
    result = client.post("/api/v1/bilit/expire-stale", params={"now": "2026-08-25T12:00:00Z"}).json()
    assert result["expired"] == 1
    chk = client.get("/api/v1/bilit/check", params={"pelak": "OLD1", "now": "2026-08-25T12:00:00Z"}).json()
    assert chk["mojaz"] is False


def test_unknown_mantaghe(client):
    resp = client.post(
        "/api/v1/bilit",
        json={"pelak": "ZZ", "mantaghe_id": 99, "saat_shoro": "2026-08-25T10:00:00Z", "tedad_saat": 1},
    )
    assert resp.status_code == 404
