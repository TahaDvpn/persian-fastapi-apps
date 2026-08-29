def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_warranty_must_be_zero(client):
    t = client.post(
        "/api/v1/ticket",
        json={
            "brand": "Lenovo",
            "model": "T14",
            "shomare_serie": "SN1111",
            "nam_moshtari": "نگار",
            "moshkel": "فن",
            "zir_garanti": True,
        },
    ).json()
    bad = client.post(f"/api/v1/ticket/{t['id']}/tashkhis", json={"gheymat": 2000000})
    assert bad.status_code == 422
    assert "گارانتی" in bad.json()["detail"]
    ok = client.post(f"/api/v1/ticket/{t['id']}/tashkhis", json={"gheymat": 0})
    assert ok.json()["gheymat"] == 0


def test_non_warranty_needs_price(client):
    t = client.post(
        "/api/v1/ticket",
        json={
            "brand": "HP",
            "model": "Elite",
            "shomare_serie": "SN2222",
            "nam_moshtari": "کامران",
            "moshkel": "رم",
            "zir_garanti": False,
        },
    ).json()
    bad = client.post(f"/api/v1/ticket/{t['id']}/tashkhis", json={"gheymat": 0})
    assert bad.status_code == 422
    assert "هزینه" in bad.json()["detail"]


def test_open_serial(client):
    client.post(
        "/api/v1/ticket",
        json={"brand": "Dell", "model": "XPS", "shomare_serie": "SN3333", "nam_moshtari": "آیدا", "moshkel": "صفحه"},
    )
    bad = client.post(
        "/api/v1/ticket",
        json={"brand": "Dell", "model": "XPS", "shomare_serie": "SN3333", "nam_moshtari": "آیدا", "moshkel": "کیبورد"},
    )
    assert bad.status_code == 409
    assert "تیکت باز" in bad.json()["detail"]


def test_full_flow(client):
    t = client.post(
        "/api/v1/ticket",
        json={"brand": "Asus", "model": "Vivo", "shomare_serie": "SN4444", "nam_moshtari": "پویا", "moshkel": "شارژر"},
    ).json()
    client.post(f"/api/v1/ticket/{t['id']}/tashkhis", json={"gheymat": 900000})
    assert client.post(f"/api/v1/ticket/{t['id']}/tamir").json()["vaziat"] == "tamir"
    assert client.post(f"/api/v1/ticket/{t['id']}/amade").json()["vaziat"] == "amade_tahvil"
    again = client.post(
        "/api/v1/ticket",
        json={"brand": "Asus", "model": "Vivo", "shomare_serie": "SN4444", "nam_moshtari": "پویا", "moshkel": "هارد"},
    )
    assert again.status_code == 201


def test_baz_cache(client):
    client.post(
        "/api/v1/ticket",
        json={"brand": "Acer", "model": "A", "shomare_serie": "SN5555", "nam_moshtari": "سارا", "moshkel": "لولا"},
    )
    first = client.get("/api/v1/baz").json()
    assert first["manba"] == "database"
    assert first["tedad_baz"] == 1
    assert client.get("/api/v1/baz").json()["manba"] == "cache"


def test_missing(client):
    resp = client.post("/api/v1/ticket/9/tamir")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "تیکت پیدا نشد"


def test_cannot_amade_early(client):
    t = client.post(
        "/api/v1/ticket",
        json={"brand": "MSI", "model": "GF", "shomare_serie": "SN6666", "nam_moshtari": "ایلیا", "moshkel": "گرافیک"},
    ).json()
    bad = client.post(f"/api/v1/ticket/{t['id']}/amade")
    assert bad.status_code == 409
