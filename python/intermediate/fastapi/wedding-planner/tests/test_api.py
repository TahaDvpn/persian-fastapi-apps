def test_health(client):
    body = client.get("/health").json()
    assert body["vaziat"] == "ok"
    assert "سرویس" in body["payam"]


def test_create_and_list_aroosi(client):
    resp = client.post(
        "/api/v1/aroosi",
        json={"nam_aroos": "سارا", "nam_damad": "علی", "tarikh": "2026-09-10", "shahr": "tehran"},
    )
    assert resp.status_code == 201
    assert resp.json()["nam_aroos"] == "سارا"
    assert len(client.get("/api/v1/aroosi").json()) == 1


def test_kar_on_missing_aroosi(client):
    resp = client.post("/api/v1/aroosi/9/kar", json={"onvan": "سالن", "tartib": 1})
    assert resp.status_code == 404
    assert resp.json()["detail"] == "عروسی پیدا نشد"


def test_duplicate_tartib(client):
    aroosi = client.post(
        "/api/v1/aroosi",
        json={"nam_aroos": "مینا", "nam_damad": "رضا", "tarikh": "2026-10-01", "shahr": "shiraz"},
    ).json()
    client.post(f"/api/v1/aroosi/{aroosi['id']}/kar", json={"onvan": "گل", "tartib": 1})
    bad = client.post(f"/api/v1/aroosi/{aroosi['id']}/kar", json={"onvan": "کیک", "tartib": 1})
    assert bad.status_code == 409
    assert "ترتیب" in bad.json()["detail"]


def test_must_finish_in_order(client):
    aroosi = client.post(
        "/api/v1/aroosi",
        json={"nam_aroos": "نرگس", "nam_damad": "حامد", "tarikh": "2026-11-01", "shahr": "esfahan"},
    ).json()
    a = client.post(f"/api/v1/aroosi/{aroosi['id']}/kar", json={"onvan": "سالن", "tartib": 1}).json()
    b = client.post(f"/api/v1/aroosi/{aroosi['id']}/kar", json={"onvan": "عکاس", "tartib": 2}).json()
    skip = client.post(f"/api/v1/kar/{b['id']}/anjam")
    assert skip.status_code == 409
    assert "کار قبلی" in skip.json()["detail"]
    assert client.post(f"/api/v1/kar/{a['id']}/anjam").status_code == 200
    assert client.post(f"/api/v1/kar/{b['id']}/anjam").status_code == 200


def test_cannot_complete_twice(client):
    aroosi = client.post(
        "/api/v1/aroosi",
        json={"nam_aroos": "لیلا", "nam_damad": "کیان", "tarikh": "2026-12-01", "shahr": "mashhad"},
    ).json()
    kar = client.post(f"/api/v1/aroosi/{aroosi['id']}/kar", json={"onvan": "لباس", "tartib": 1}).json()
    client.post(f"/api/v1/kar/{kar['id']}/anjam")
    again = client.post(f"/api/v1/kar/{kar['id']}/anjam")
    assert again.status_code == 409
    assert "قبلاً" in again.json()["detail"]


def test_mande_cache(client):
    aroosi = client.post(
        "/api/v1/aroosi",
        json={"nam_aroos": "هستی", "nam_damad": "پوریا", "tarikh": "2027-01-01", "shahr": "karaj"},
    ).json()
    client.post(f"/api/v1/aroosi/{aroosi['id']}/kar", json={"onvan": "موسیقی", "tartib": 1})
    first = client.get(f"/api/v1/aroosi/{aroosi['id']}/mande").json()
    assert first["manba"] == "database"
    assert first["tedad_mande"] == 1
    second = client.get(f"/api/v1/aroosi/{aroosi['id']}/mande").json()
    assert second["manba"] == "cache"


def test_anjam_missing_kar(client):
    assert client.post("/api/v1/kar/404/anjam").status_code == 404
