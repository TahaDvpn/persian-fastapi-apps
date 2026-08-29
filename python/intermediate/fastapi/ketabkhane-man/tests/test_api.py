def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_amanat_va_mojudi(client):
    ketab = client.post(
        "/api/v1/ketabha",
        json={"onvan": "بوف کور", "nevisande": "هدایت", "shabak": "978-1", "tedad_naskh": 1},
    ).json()
    ozv = client.post("/api/v1/ozvha", json={"nam": "نیما", "shomare_ozviat": "OZ-1"}).json()
    r = client.post(
        "/api/v1/amanatha",
        json={"ketab_id": ketab["id"], "ozv_id": ozv["id"], "tarikh_amanat": "1403-06-01"},
    )
    assert r.status_code == 201, r.text
    ozv2 = client.post("/api/v1/ozvha", json={"nam": "سینا", "shomare_ozviat": "OZ-2"}).json()
    bad = client.post(
        "/api/v1/amanatha",
        json={"ketab_id": ketab["id"], "ozv_id": ozv2["id"], "tarikh_amanat": "1403-06-02"},
    )
    assert bad.status_code == 409
    assert "موجود نیست" in bad.json()["detail"]


def test_bazgasht_azad_mikonad(client):
    ketab = client.post(
        "/api/v1/ketabha",
        json={"onvan": "شازده احتجاب", "nevisande": "گلشیری", "shabak": "978-2", "tedad_naskh": 1},
    ).json()
    ozv = client.post("/api/v1/ozvha", json={"nam": "آذر", "shomare_ozviat": "OZ-3"}).json()
    amanat = client.post(
        "/api/v1/amanatha",
        json={"ketab_id": ketab["id"], "ozv_id": ozv["id"], "tarikh_amanat": "1403-06-01"},
    ).json()
    back = client.post(f"/api/v1/amanatha/{amanat['id']}/bazgasht", json={"tarikh_bazgasht": "1403-06-10"})
    assert back.status_code == 200
    again = client.post(
        "/api/v1/amanatha",
        json={"ketab_id": ketab["id"], "ozv_id": ozv["id"], "tarikh_amanat": "1403-06-11"},
    )
    assert again.status_code == 201


def test_shabak_tekrari(client):
    payload = {"onvan": "الف", "nevisande": "ب", "shabak": "1111", "tedad_naskh": 1}
    assert client.post("/api/v1/ketabha", json=payload).status_code == 201
    assert client.post("/api/v1/ketabha", json=payload).status_code == 409


def test_ketab_nist(client):
    assert client.get("/api/v1/ketabha/9").status_code == 404


def test_do_naskh(client):
    ketab = client.post(
        "/api/v1/ketabha",
        json={"onvan": "کلیدر", "nevisande": "دولت‌آبادی", "shabak": "978-3", "tedad_naskh": 2},
    ).json()
    a = client.post("/api/v1/ozvha", json={"nam": "الف", "shomare_ozviat": "A"}).json()
    b = client.post("/api/v1/ozvha", json={"nam": "ب", "shomare_ozviat": "B"}).json()
    assert client.post("/api/v1/amanatha", json={"ketab_id": ketab["id"], "ozv_id": a["id"], "tarikh_amanat": "1403-01-01"}).status_code == 201
    assert client.post("/api/v1/amanatha", json={"ketab_id": ketab["id"], "ozv_id": b["id"], "tarikh_amanat": "1403-01-01"}).status_code == 201
