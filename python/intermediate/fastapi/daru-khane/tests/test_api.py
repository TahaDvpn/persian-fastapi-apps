def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_forush_va_mojudi(client):
    daru = client.post(
        "/api/v1/daruha",
        json={"nam": "استامینوفن", "generic_nam": "acetaminophen", "gheymat_rial": 45_000},
    ).json()
    client.post(
        f"/api/v1/daruha/{daru['id']}/vorud",
        json={"shomare_batch": "B1", "tedad": 10, "tarikh_engheza": "2027-01-01"},
    )
    r = client.post("/api/v1/forushha", json={"daru_id": daru["id"], "tedad": 3, "tarikh": "2026-08-25"})
    assert r.status_code == 201, r.text
    assert r.json()["mablagh_rial"] == 135_000
    mojudi = client.get(f"/api/v1/daruha/{daru['id']}/mojudi", params={"tarikh": "2026-08-25"}).json()
    assert mojudi["tedad_motabar"] == 7


def test_forush_bishtar(client):
    daru = client.post("/api/v1/daruha", json={"nam": "آموکسی‌سیلین", "gheymat_rial": 80_000}).json()
    client.post(
        f"/api/v1/daruha/{daru['id']}/vorud",
        json={"shomare_batch": "B2", "tedad": 2, "tarikh_engheza": "2027-06-01"},
    )
    r = client.post("/api/v1/forushha", json={"daru_id": daru["id"], "tedad": 5, "tarikh": "2026-08-25"})
    assert r.status_code == 409
    assert "موجودی" in r.json()["detail"]


def test_lat_monaghazi(client):
    daru = client.post("/api/v1/daruha", json={"nam": "شربت سرفه", "gheymat_rial": 90_000}).json()
    client.post(
        f"/api/v1/daruha/{daru['id']}/vorud",
        json={"shomare_batch": "OLD", "tedad": 8, "tarikh_engheza": "2020-01-01"},
    )
    r = client.post("/api/v1/forushha", json={"daru_id": daru["id"], "tedad": 1, "tarikh": "2026-08-25"})
    assert r.status_code == 409


def test_daru_nist(client):
    assert client.get("/api/v1/daruha/9").status_code == 404


def test_nam_tekrari(client):
    body = {"nam": "ایبوپروفن", "gheymat_rial": 50_000}
    assert client.post("/api/v1/daruha", json=body).status_code == 201
    assert client.post("/api/v1/daruha", json=body).status_code == 409
