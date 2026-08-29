def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_signup_and_capacity(client):
    t = client.post("/api/v1/tourha", json={"nam": "کیش", "maghsad": "کیش", "zarfiat": 3, "gheymat": 9000000}).json()
    ok = client.post(
        "/api/v1/sabtenamha",
        json={"tour_id": t["id"], "nam_mosafer": "علی", "shomare_melli": "0011111111", "tedad_nafar": 2},
    )
    assert ok.status_code == 201
    assert ok.json()["vaziat"] == "taeed"
    z = client.get(f"/api/v1/tourha/{t['id']}/zarfiat").json()
    assert z["mande"] == 1
    assert z["manba"] == "database"
    z2 = client.get(f"/api/v1/tourha/{t['id']}/zarfiat").json()
    assert z2["manba"] == "cache"


def test_waitlist_when_full(client):
    t = client.post("/api/v1/tourha", json={"nam": "شیراز", "maghsad": "شیراز", "zarfiat": 2, "gheymat": 1}).json()
    client.post("/api/v1/sabtenamha", json={"tour_id": t["id"], "nam_mosafer": "آ", "shomare_melli": "1111111111", "tedad_nafar": 2})
    wait = client.post("/api/v1/sabtenamha", json={"tour_id": t["id"], "nam_mosafer": "ب", "shomare_melli": "2222222222", "tedad_nafar": 1})
    assert wait.status_code == 201
    assert wait.json()["vaziat"] == "entezar"


def test_duplicate_melli(client):
    t = client.post("/api/v1/tourha", json={"nam": "یزد", "maghsad": "یزد", "zarfiat": 5, "gheymat": 1}).json()
    body = {"tour_id": t["id"], "nam_mosafer": "ج", "shomare_melli": "3333333333", "tedad_nafar": 1}
    client.post("/api/v1/sabtenamha", json=body)
    bad = client.post("/api/v1/sabtenamha", json=body)
    assert bad.status_code == 409
    assert "کد ملی" in bad.json()["detail"]


def test_closed_tour(client):
    t = client.post("/api/v1/tourha", json={"nam": "قم", "maghsad": "قم", "zarfiat": 5, "gheymat": 1}).json()
    client.post(f"/api/v1/tourha/{t['id']}/baste")
    bad = client.post("/api/v1/sabtenamha", json={"tour_id": t["id"], "nam_mosafer": "د", "shomare_melli": "4444444444", "tedad_nafar": 1})
    assert bad.status_code == 422
    assert "بسته" in bad.json()["detail"]


def test_over_total_capacity(client):
    t = client.post("/api/v1/tourha", json={"nam": "رشت", "maghsad": "رشت", "zarfiat": 2, "gheymat": 1}).json()
    bad = client.post("/api/v1/sabtenamha", json={"tour_id": t["id"], "nam_mosafer": "ه", "shomare_melli": "5555555555", "tedad_nafar": 9})
    assert bad.status_code == 422


def test_missing_tour(client):
    assert client.get("/api/v1/tourha/99/zarfiat").status_code == 404
