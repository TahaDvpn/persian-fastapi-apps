def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_sefaresh_va_mojudi(client):
    kebab = client.post("/api/v1/ghazaha", json={"nam": "چلوکباب", "gheymat_rial": 450_000, "mojudi": 5}).json()
    doogh = client.post("/api/v1/ghazaha", json={"nam": "دوغ", "gheymat_rial": 40_000, "mojudi": 10}).json()
    r = client.post(
        "/api/v1/sefareshha",
        json={
            "miz_shomare": 4,
            "radifha": [
                {"ghaza_id": kebab["id"], "tedad": 2},
                {"ghaza_id": doogh["id"], "tedad": 2},
            ],
        },
    )
    assert r.status_code == 201, r.text
    assert r.json()["jam_rial"] == 980_000
    menu = {g["nam"]: g for g in client.get("/api/v1/ghazaha").json()}
    assert menu["چلوکباب"]["mojudi"] == 3


def test_mojudi_kafi_nist(client):
    ghorme = client.post("/api/v1/ghazaha", json={"nam": "قورمه", "gheymat_rial": 380_000, "mojudi": 1}).json()
    r = client.post("/api/v1/sefareshha", json={"miz_shomare": 1, "radifha": [{"ghaza_id": ghorme["id"], "tedad": 3}]})
    assert r.status_code == 409
    assert "موجودی" in r.json()["detail"]


def test_vaziat_jaryan(client):
    ash = client.post("/api/v1/ghazaha", json={"nam": "آش", "gheymat_rial": 120_000, "mojudi": 8}).json()
    s = client.post("/api/v1/sefareshha", json={"miz_shomare": 2, "radifha": [{"ghaza_id": ash["id"], "tedad": 1}]}).json()
    r = client.patch(f"/api/v1/sefareshha/{s['id']}/vaziat", json={"vaziat": "amade"})
    assert r.status_code == 409
    ok = client.patch(f"/api/v1/sefareshha/{s['id']}/vaziat", json={"vaziat": "amade_sazi"})
    assert ok.status_code == 200
    assert ok.json()["vaziat"] == "amade_sazi"


def test_sefaresh_nist(client):
    assert client.get("/api/v1/sefareshha/9").status_code == 404


def test_nam_tekrari(client):
    body = {"nam": "زرشک‌پلو", "gheymat_rial": 400_000, "mojudi": 3}
    assert client.post("/api/v1/ghazaha", json=body).status_code == 201
    assert client.post("/api/v1/ghazaha", json=body).status_code == 409
