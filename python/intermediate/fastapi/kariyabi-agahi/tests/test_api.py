def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_apply_open(client):
    a = client.post("/api/v1/agahiha", json={"onvan": "برنامه‌نویس", "nam_sherkat": "نوین", "shahr": "تهران", "gheymat_hoghugh": 40000000}).json()
    d = client.post("/api/v1/darkhastha", json={"agahi_id": a["id"], "nam_motaghazi": "علی", "shomare_tamas": "09121111111", "matn": "رزومه پیوست"})
    assert d.status_code == 201
    assert d.json()["vaziat"] == "sabt"


def test_duplicate_phone(client):
    a = client.post("/api/v1/agahiha", json={"onvan": "تحلیلگر", "nam_sherkat": "آریا", "shahr": "اصفهان", "gheymat_hoghugh": 1}).json()
    body = {"agahi_id": a["id"], "nam_motaghazi": "ب", "shomare_tamas": "09122222222", "matn": "سلام"}
    client.post("/api/v1/darkhastha", json=body)
    bad = client.post("/api/v1/darkhastha", json=body)
    assert bad.status_code == 409
    assert "شماره تماس" in bad.json()["detail"]


def test_closed_rejects(client):
    a = client.post("/api/v1/agahiha", json={"onvan": "طراح", "nam_sherkat": "پارس", "shahr": "شیراز", "gheymat_hoghugh": 1}).json()
    client.post(f"/api/v1/agahiha/{a['id']}/baste")
    bad = client.post("/api/v1/darkhastha", json={"agahi_id": a["id"], "nam_motaghazi": "ج", "shomare_tamas": "09123333333", "matn": "متن"})
    assert bad.status_code == 422
    assert "بسته" in bad.json()["detail"]


def test_close_twice(client):
    a = client.post("/api/v1/agahiha", json={"onvan": "مدیر", "nam_sherkat": "سروش", "shahr": "تبریز", "gheymat_hoghugh": 1}).json()
    assert client.post(f"/api/v1/agahiha/{a['id']}/baste").status_code == 200
    bad = client.post(f"/api/v1/agahiha/{a['id']}/baste")
    assert bad.status_code == 409


def test_missing(client):
    assert client.post("/api/v1/darkhastha", json={"agahi_id": 9, "nam_motaghazi": "د", "shomare_tamas": "09124444444", "matn": "x"}).status_code == 404


def test_amar_cache(client):
    client.post("/api/v1/agahiha", json={"onvan": "A", "nam_sherkat": "S", "shahr": "Y", "gheymat_hoghugh": 1})
    first = client.get("/api/v1/amar/baz").json()
    assert first["tedad_baz"] == 1 and first["manba"] == "database"
    assert client.get("/api/v1/amar/baz").json()["manba"] == "cache"
