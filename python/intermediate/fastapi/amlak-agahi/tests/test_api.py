def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_create_listing(client):
    resp = client.post(
        "/api/v1/agahi",
        json={"onvan": "آپارتمان ونک", "noe": "forush", "metraj": 95, "gheymat": 12000000000, "mahalle": "vanak"},
    )
    assert resp.status_code == 201
    assert resp.json()["vaziat"] == "faal"


def test_invalid_noe(client):
    resp = client.post(
        "/api/v1/agahi",
        json={"onvan": "x", "noe": "rahn", "metraj": 50, "gheymat": 1, "mahalle": "tajrish"},
    )
    assert resp.status_code == 422
    assert "فروش یا اجاره" in resp.json()["detail"]


def test_duplicate_active_title(client):
    payload = {"onvan": "برج باغ", "noe": "ejare", "metraj": 140, "gheymat": 80000000, "mahalle": "jordan"}
    assert client.post("/api/v1/agahi", json=payload).status_code == 201
    bad = client.post("/api/v1/agahi", json=payload)
    assert bad.status_code == 409
    assert "تکراری" in bad.json()["detail"]


def test_search_cache(client):
    client.post(
        "/api/v1/agahi",
        json={"onvan": "واحد پاسداران", "noe": "forush", "metraj": 70, "gheymat": 9000000000, "mahalle": "pasdaran"},
    )
    first = client.get("/api/v1/agahi/mahalle/pasdaran").json()
    assert first["manba"] == "database"
    assert first["tedad"] == 1
    assert client.get("/api/v1/agahi/mahalle/pasdaran").json()["manba"] == "cache"


def test_mark_sold(client):
    agahi = client.post(
        "/api/v1/agahi",
        json={"onvan": "خانه نیاوران", "noe": "forush", "metraj": 200, "gheymat": 40000000000, "mahalle": "tajrish"},
    ).json()
    sold = client.post(f"/api/v1/agahi/{agahi['id']}/forush").json()
    assert sold["vaziat"] == "forukh_raft"
    again = client.post(f"/api/v1/agahi/{agahi['id']}/forush")
    assert again.status_code == 409
    # بعد از فروش، همان عنوان دوباره قابل ثبت است
    reuse = client.post(
        "/api/v1/agahi",
        json={"onvan": "خانه نیاوران", "noe": "forush", "metraj": 200, "gheymat": 41000000000, "mahalle": "tajrish"},
    )
    assert reuse.status_code == 201


def test_missing(client):
    resp = client.post("/api/v1/agahi/9/forush")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "آگهی پیدا نشد"


def test_list(client):
    client.post(
        "/api/v1/agahi",
        json={"onvan": "استودیو انقلاب", "noe": "ejare", "metraj": 40, "gheymat": 25000000, "mahalle": "enghelab"},
    )
    assert len(client.get("/api/v1/agahi").json()) == 1
