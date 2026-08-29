def test_health(client):
    body = client.get("/health").json()
    assert body["status"] == "ok"
    assert "فعال" in body["payam"]


def test_duplicate_shomare(client):
    payload = {"nam": "علی", "shomare_ozv": "OZ-1", "telephone": "09120000001"}
    assert client.post("/api/v1/ozvha", json=payload).status_code == 201
    bad = client.post("/api/v1/ozvha", json=payload)
    assert bad.status_code == 409
    assert bad.json()["detail"] == "شماره عضو تکراری است"


def test_eshterak_and_hozur(client):
    ozv = client.post("/api/v1/ozvha", json={"nam": "مریم", "shomare_ozv": "OZ-2", "telephone": "09120000002"}).json()
    ok = client.post(
        "/api/v1/eshterakha",
        json={"ozv_id" : ozv["id"], "noe": "mahane", "gheymat": 1500000, "tarikh_payan": "2099-12-31"},
    )
    assert ok.status_code == 201
    assert ok.json()["vaziat"] == "faal"
    hozur = client.post("/api/v1/hozurha", json={"ozv_id": ozv["id"]})
    assert hozur.status_code == 201


def test_second_faal_rejected(client):
    ozv = client.post("/api/v1/ozvha", json={"nam": "رضا", "shomare_ozv": "OZ-3", "telephone": "09120000003"}).json()
    client.post(
        "/api/v1/eshterakha",
        json={"ozv_id": ozv["id"], "noe": "mahane", "gheymat": 1, "tarikh_payan": "2099-01-01"},
    )
    bad = client.post(
        "/api/v1/eshterakha",
        json={"ozv_id": ozv["id"], "noe": "salane", "gheymat": 2, "tarikh_payan": "2099-01-01"},
    )
    assert bad.status_code == 409
    assert "فعال" in bad.json()["detail"]


def test_expired_blocks_hozur(client):
    ozv = client.post("/api/v1/ozvha", json={"nam": "سارا", "shomare_ozv": "OZ-4", "telephone": "09120000004"}).json()
    client.post(
        "/api/v1/eshterakha",
        json={"ozv_id": ozv["id"], "noe": "mahane", "gheymat": 1, "tarikh_payan": "2020-01-01"},
    )
    bad = client.post("/api/v1/hozurha", json={"ozv_id": ozv["id"]})
    assert bad.status_code == 422
    assert "منقضی" in bad.json()["detail"]


def test_hozur_without_plan(client):
    ozv = client.post("/api/v1/ozvha", json={"nam": "نادر", "shomare_ozv": "OZ-5", "telephone": "09120000005"}).json()
    bad = client.post("/api/v1/hozurha", json={"ozv_id": ozv["id"]})
    assert bad.status_code == 422
    assert bad.json()["detail"] == "اشتراک فعال یافت نشد"


def test_missing_ozv(client):
    assert client.post("/api/v1/eshterakha", json={"ozv_id": 99, "noe": "mahane", "gheymat": 1, "tarikh_payan": "2099-01-01"}).status_code == 404


def test_amar_cache(client):
    ozv = client.post("/api/v1/ozvha", json={"nam": "کیان", "shomare_ozv": "OZ-6", "telephone": "09120000006"}).json()
    client.post("/api/v1/eshterakha", json={"ozv_id": ozv["id"], "noe": "mahane", "gheymat": 1, "tarikh_payan": "2099-01-01"})
    first = client.get("/api/v1/amar/faal").json()
    assert first["tedad_faal"] == 1
    assert first["manba"] == "database"
    second = client.get("/api/v1/amar/faal").json()
    assert second["manba"] == "cache"
