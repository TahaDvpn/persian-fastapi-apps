def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_create_job(client):
    resp = client.post(
        "/api/v1/kar",
        json={"mabda_mahalle": "vanak", "maghsad_mahalle": "tajrish", "nam_ferestande": "حسین", "tozih": "اسناد"},
    )
    assert resp.status_code == 201
    assert resp.json()["gheymat"] == 80000
    assert resp.json()["vaziat"] == "sabt"


def test_same_mahalle(client):
    resp = client.post(
        "/api/v1/kar",
        json={"mabda_mahalle": "narmak", "maghsad_mahalle": "narmak", "nam_ferestande": "علی"},
    )
    assert resp.status_code == 422
    assert "یکی" in resp.json()["detail"]


def test_outside_tehran(client):
    resp = client.post(
        "/api/v1/kar",
        json={"mabda_mahalle": "karaj", "maghsad_mahalle": "vanak", "nam_ferestande": "رضا"},
    )
    assert resp.status_code == 422
    assert "تهران" in resp.json()["detail"]


def test_flow(client):
    kar = client.post(
        "/api/v1/kar",
        json={"mabda_mahalle": "azadi", "maghsad_mahalle": "enghelab", "nam_ferestande": "مینا"},
    ).json()
    early = client.post(f"/api/v1/kar/{kar['id']}/tahvil")
    assert early.status_code == 409
    assert client.post(f"/api/v1/kar/{kar['id']}/shoro").json()["vaziat"] == "dar_rah"
    assert client.post(f"/api/v1/kar/{kar['id']}/tahvil").json()["vaziat"] == "tahvil_shode"


def test_faal_cache(client):
    client.post(
        "/api/v1/kar",
        json={"mabda_mahalle": "jordan", "maghsad_mahalle": "pasdaran", "nam_ferestande": "سارا"},
    )
    first = client.get("/api/v1/faal").json()
    assert first["manba"] == "database"
    assert first["tedad_faal"] == 1
    assert client.get("/api/v1/faal").json()["manba"] == "cache"


def test_missing(client):
    resp = client.post("/api/v1/kar/9/shoro")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "ماموریت پیدا نشد"


def test_capacity(client):
    for i in range(20):
        mabda = "vanak"
        maghsad = "tajrish"
        resp = client.post(
            "/api/v1/kar",
            json={"mabda_mahalle": mabda, "maghsad_mahalle": maghsad, "nam_ferestande": f"f{i}"},
        )
        assert resp.status_code == 201
    extra = client.post(
        "/api/v1/kar",
        json={"mabda_mahalle": "vanak", "maghsad_mahalle": "narmak", "nam_ferestande": "پر"},
    )
    assert extra.status_code == 409
    assert "ظرفیت" in extra.json()["detail"]
