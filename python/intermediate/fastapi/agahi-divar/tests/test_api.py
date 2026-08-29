def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_agahi_shahr_va_forush(client):
    daste = client.post("/api/v1/dasteha", json={"nam": "کالای دیجیتال"}).json()
    a = client.post(
        "/api/v1/agahiha",
        json={
            "daste_id": daste["id"],
            "onvan": "گوشی کارکرده",
            "sharh": "سالم",
            "gheymat_rial": 12_000_000,
            "shahr": "اصفهان",
            "telephone": "09131234567",
        },
    )
    assert a.status_code == 201, a.text
    client.post(
        "/api/v1/agahiha",
        json={
            "daste_id": daste["id"],
            "onvan": "لپ‌تاپ",
            "sharh": "",
            "gheymat_rial": 30_000_000,
            "shahr": "تهران",
            "telephone": "09121111111",
        },
    )
    esf = client.get("/api/v1/agahiha", params={"shahr": "اصفهان"}).json()
    assert len(esf) == 1
    sold = client.post(f"/api/v1/agahiha/{a.json()['id']}/forush")
    assert sold.json()["vaziat"] == "forush_rafte"


def test_daste_tekrari(client):
    assert client.post("/api/v1/dasteha", json={"nam": "املاک"}).status_code == 201
    assert client.post("/api/v1/dasteha", json={"nam": "املاک"}).status_code == 409


def test_agahi_nist(client):
    r = client.get("/api/v1/agahiha/99")
    assert r.status_code == 404
    assert "آگهی" in r.json()["detail"]


def test_daste_nist(client):
    r = client.post(
        "/api/v1/agahiha",
        json={
            "daste_id": 9,
            "onvan": "x",
            "gheymat_rial": 1,
            "shahr": "شیراز",
            "telephone": "09171111111",
        },
    )
    assert r.status_code == 404


def test_forush_dobare(client):
    daste = client.post("/api/v1/dasteha", json={"nam": "وسایل"}).json()
    agahi = client.post(
        "/api/v1/agahiha",
        json={
            "daste_id": daste["id"],
            "onvan": "میز",
            "gheymat_rial": 2_000_000,
            "shahr": "تبریز",
            "telephone": "09141111111",
        },
    ).json()
    assert client.post(f"/api/v1/agahiha/{agahi['id']}/forush").status_code == 200
    assert client.post(f"/api/v1/agahiha/{agahi['id']}/forush").status_code == 409
