def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_price_bw(client):
    kar = client.post(
        "/api/v1/kar",
        json={"onvan": "جزوه فیزیک", "nam_moshtari": "نیما", "tedad_safhe": 40, "rang": "siah_sefid"},
    ).json()
    assert kar["gheymat"] == 20000
    assert kar["vaziat"] == "sabt"


def test_price_color(client):
    kar = client.post(
        "/api/v1/kar",
        json={"onvan": "پوستر", "nam_moshtari": "گالری", "tedad_safhe": 10, "rang": "rangi"},
    ).json()
    assert kar["gheymat"] == 25000


def test_invalid_rang(client):
    resp = client.post(
        "/api/v1/kar",
        json={"onvan": "x", "nam_moshtari": "y", "tedad_safhe": 1, "rang": "sefid"},
    )
    assert resp.status_code == 422
    assert "رنگ" in resp.json()["detail"]


def test_flow(client):
    kar = client.post(
        "/api/v1/kar",
        json={"onvan": "کارت ویزیت", "nam_moshtari": "شرکت افق", "tedad_safhe": 8, "rang": "rangi"},
    ).json()
    early = client.post(f"/api/v1/kar/{kar['id']}/amade")
    assert early.status_code == 409
    assert client.post(f"/api/v1/kar/{kar['id']}/shoro").json()["vaziat"] == "dar_chap"
    assert client.post(f"/api/v1/kar/{kar['id']}/amade").json()["vaziat"] == "amade"


def test_saf_cache(client):
    client.post(
        "/api/v1/kar",
        json={"onvan": "جزوه", "nam_moshtari": "دانشجو", "tedad_safhe": 12, "rang": "siah_sefid"},
    )
    first = client.get("/api/v1/saf").json()
    assert first["manba"] == "database"
    assert first["tedad_safhe_saf"] == 12
    assert client.get("/api/v1/saf").json()["manba"] == "cache"


def test_missing(client):
    resp = client.post(" /api/v1/kar/9/shoro".strip())
    assert resp.status_code == 404
    assert resp.json()["detail"] == "کار چاپ پیدا نشد"


def test_cannot_start_twice(client):
    kar = client.post(
        "/api/v1/kar",
        json={"onvan": "تراکت", "nam_moshtari": "فروشگاه", "tedad_safhe": 3, "rang": "rangi"},
    ).json()
    client.post(f"/api/v1/kar/{kar['id']}/shoro")
    again = client.post(f"/api/v1/kar/{kar['id']}/shoro")
    assert again.status_code == 409
