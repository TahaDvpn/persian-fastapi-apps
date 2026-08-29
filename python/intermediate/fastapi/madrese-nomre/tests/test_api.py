def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_karnama_miyangin(client):
    da = client.post(
        "/api/v1/danesh_amuzha",
        json={"nam": "پارسا محمدی", "shomare_danesh_amuzi": "403111", "paye": "نهم"},
    ).json()
    riazi = client.post("/api/v1/dars_ha", json={"nam": "ریاضی", "zarib": 3}).json()
    farsi = client.post("/api/v1/dars_ha", json={"nam": "فارسی", "zarib": 2}).json()
    client.post("/api/v1/nomreha", json={"danesh_amuz_id": da["id"], "dars_id": riazi["id"], "nomre": 18, "term": "1403-1"})
    client.post("/api/v1/nomreha", json={"danesh_amuz_id": da["id"], "dars_id": farsi["id"], "nomre": 16, "term": "1403-1"})
    k = client.get(f"/api/v1/danesh_amuzha/{da['id']}/karnama", params={"term": "1403-1"}).json()
    assert k["miyangin"] == 17.2


def test_nomre_tekrari(client):
    da = client.post("/api/v1/danesh_amuzha", json={"nam": "آوا", "shomare_danesh_amuzi": "1", "paye": "دهم"}).json()
    dars = client.post("/api/v1/dars_ha", json={"nam": "علوم", "zarib": 1}).json()
    body = {"danesh_amuz_id": da["id"], "dars_id": dars["id"], "nomre": 15, "term": "1403-1"}
    assert client.post("/api/v1/nomreha", json=body).status_code == 201
    assert client.post("/api/v1/nomreha", json=body).status_code == 409


def test_nomre_bishtar_az_bist(client):
    da = client.post("/api/v1/danesh_amuzha", json={"nam": "کیان", "shomare_danesh_amuzi": "2", "paye": "هشتم"}).json()
    dars = client.post("/api/v1/dars_ha", json={"nam": "شیمی", "zarib": 1}).json()
    r = client.post("/api/v1/nomreha", json={"danesh_amuz_id": da["id"], "dars_id": dars["id"], "nomre": 21, "term": "t"})
    assert r.status_code == 422


def test_danesh_amuz_nist(client):
    assert client.get("/api/v1/danesh_amuzha/9/karnama").status_code == 404


def test_shomare_tekrari(client):
    body = {"nam": "الف", "shomare_danesh_amuzi": "X", "paye": "هفتم"}
    assert client.post("/api/v1/danesh_amuzha", json=body).status_code == 201
    assert client.post("/api/v1/danesh_amuzha", json=body).status_code == 409
