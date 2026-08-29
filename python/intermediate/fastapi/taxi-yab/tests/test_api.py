def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_cycle_safar(client):
    ranande = client.post("/api/v1/ranandeha", json={"nam": "حسین", "pelak": "12ب345ایران11"}).json()
    safar = client.post(
        "/api/v1/safarha",
        json={"mosafar_nam": "مینا", "mabda": "ونک", "maghsad": "تجریش"},
    ).json()
    assert safar["vaziat"] == "darkhast"
    assigned = client.post(f"/api/v1/safarha/{safar['id']}/ekhtesas", json={"ranande_id": ranande["id"]})
    assert assigned.status_code == 200
    assert assigned.json()["vaziat"] == "dar_rah"
    done = client.post(f"/api/v1/safarha/{safar['id']}/payan", json={"mablagh_rial": 180_000})
    assert done.status_code == 200
    assert done.json()["mablagh_rial"] == 180_000
    drivers = client.get("/api/v1/ranandeha").json()
    assert drivers[0]["vaziat"] == "azad"


def test_ranande_mashghul(client):
    r1 = client.post("/api/v1/ranandeha", json={"nam": "جواد", "pelak": "22د111ایران22"}).json()
    s1 = client.post("/api/v1/safarha", json={"mosafar_nam": "الف", "mabda": "آزادی", "maghsad": "انقلاب"}).json()
    s2 = client.post("/api/v1/safarha", json={"mosafar_nam": "ب", "mabda": "ولیعصر", "maghsad": "صادقیه"}).json()
    assert client.post(f"/api/v1/safarha/{s1['id']}/ekhtesas", json={"ranande_id": r1["id"]}).status_code == 200
    bad = client.post(f"/api/v1/safarha/{s2['id']}/ekhtesas", json={"ranande_id": r1["id"]})
    assert bad.status_code == 409
    assert "در دسترس نیست" in bad.json()["detail"]


def test_mabda_maghsad_yeksan(client):
    r = client.post("/api/v1/safarha", json={"mosafar_nam": "ک", "mabda": "ونک", "maghsad": "ونک"})
    assert r.status_code == 422


def test_safar_nist(client):
    assert client.get("/api/v1/safarha/9").status_code == 404


def test_pelak_tekrari(client):
    body = {"nam": "الف", "pelak": "11الف111ایران11"}
    assert client.post("/api/v1/ranandeha", json=body).status_code == 201
    assert client.post("/api/v1/ranandeha", json=body).status_code == 409
