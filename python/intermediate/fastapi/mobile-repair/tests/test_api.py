def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_full_flow(client):
    t = client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "A54", "shomare_serie": "IMEI1111", "nam_moshtari": "فرهاد", "moshkel": "صفحه شکسته"},
    ).json()
    assert t["vaziat"] == "darkhast"
    skip = client.post(f"/api/v1/ticket/{t['id']}/tamir")
    assert skip.status_code == 409
    assert "تشخیص" in skip.json()["detail"]
    diag = client.post(f"/api/v1/ticket/{t['id']}/tashkhis", json={"gheymat_takhmim": 3500000})
    assert diag.json()["gheymat_takhmim"] == 3500000
    assert client.post(f"/api/v1/ticket/{t['id']}/tamir").json()["vaziat"] == "dar_tamir"
    assert client.post(f"/api/v1/ticket/{t['id']}/tahvil").json()["vaziat"] == "tahvil_shode"


def test_open_serial_conflict(client):
    client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "S23", "shomare_serie": "IMEI2222", "nam_moshtari": "آرش", "moshkel": "باتری"},
    )
    bad = client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "S23", "shomare_serie": "IMEI2222", "nam_moshtari": "آرش", "moshkel": "اسپیکر"},
    )
    assert bad.status_code == 409
    assert "تیکت باز" in bad.json()["detail"]


def test_serial_free_after_tahvil(client):
    t = client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "Note", "shomare_serie": "IMEI3333", "nam_moshtari": "مینا", "moshkel": "شارژ"},
    ).json()
    client.post(f"/api/v1/ticket/{t['id']}/tashkhis", json={"gheymat_takhmim": 500000})
    client.post(f"/api/v1/ticket/{t['id']}/tamir")
    client.post(f"/api/v1/ticket/{t['id']}/tahvil")
    again = client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "Note", "shomare_serie": "IMEI3333", "nam_moshtari": "مینا", "moshkel": "دوربین"},
    )
    assert again.status_code == 201


def test_baz_cache(client):
    client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "X", "shomare_serie": "IMEI4444", "nam_moshtari": "سینا", "moshkel": "لمس"},
    )
    first = client.get("/api/v1/baz").json()
    assert first["manba"] == "database"
    assert first["tedad_baz"] == 1
    assert client.get("/api/v1/baz").json()["manba"] == "cache"


def test_missing_ticket(client):
    resp = client.post("/api/v1/ticket/9/tashkhis", json={"gheymat_takhmim": 1})
    assert resp.status_code == 404
    assert resp.json()["detail"] == "تیکت پیدا نشد"


def test_cannot_tahvil_early(client):
    t = client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "Y", "shomare_serie": "IMEI5555", "nam_moshtari": "بهار", "moshkel": "دکمه"},
    ).json()
    bad = client.post(f"/api/v1/ticket/{t['id']}/tahvil")
    assert bad.status_code == 409
    assert "تمام نشده" in bad.json()["detail"]


def test_list_tickets(client):
    client.post(
        "/api/v1/ticket",
        json={"model_gooshi": "Z", "shomare_serie": "IMEI6666", "nam_moshtari": "کیان", "moshkel": "وای‌فای"},
    )
    assert len(client.get("/api/v1/ticket").json()) == 1
