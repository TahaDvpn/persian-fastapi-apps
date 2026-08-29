def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_duplicate_kelas(client):
    client.post("/api/v1/kelas", json={"nam": "پیانو۱", "saz": "piano", "zarfiat": 2, "gheymat": 1000})
    assert client.post("/api/v1/kelas", json={"nam": "پیانو۱", "saz": "piano", "zarfiat": 3, "gheymat": 1}).status_code == 409


def test_waitlist_when_full(client):
    k = client.post("/api/v1/kelas", json={"nam": "گیتار", "saz": "guitar", "zarfiat": 1, "gheymat": 800}).json()
    a = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_honarjooz": "علی"})
    assert a.json()["vaziat"] == "ghabool"
    b = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_honarjooz": "رضا"})
    assert b.json()["vaziat"] == "waitlist"


def test_promote_waitlist(client):
    k = client.post("/api/v1/kelas", json={"nam": "ویولن", "saz": "violin", "zarfiat": 1, "gheymat": 900}).json()
    a = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_honarjooz": "مینا"}).json()
    b = client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_honarjooz": "سارا"}).json()
    assert b["vaziat"] == "waitlist"
    client.delete(f"/api/v1/sabtenam/{a['id']}")
    body = client.get(f"/api/v1/kelas/{k['id']}").json()
    assert body["tedad_ghabool"] == 1
    assert body["tedad_waitlist"] == 0
    assert body["honarjoozha"][0]["nam_honarjooz"] == "سارا"


def test_duplicate_student(client):
    k = client.post("/api/v1/kelas", json={"nam": "سنتور", "saz": "santur", "zarfiat": 4, "gheymat": 700}).json()
    client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_honarjooz": "نادر"})
    assert client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_honarjooz": "نادر"}).status_code == 409


def test_detail_cache(client):
    k = client.post("/api/v1/kelas", json={"nam": "تار", "saz": "tar", "zarfiat": 3, "gheymat": 600}).json()
    client.post(f"/api/v1/kelas/{k['id']}/sabtenam", json={"nam_honarjooz": "زهرا"})
    first = client.get(f"/api/v1/kelas/{k['id']}").json()
    assert first["source"] == "database"
    second = client.get(f"/api/v1/kelas/{k['id']}").json()
    assert second["source"] == "cache"


def test_missing_kelas(client):
    assert client.post("/api/v1/kelas/99/sabtenam", json={"nam_honarjooz": "علی"}).status_code == 404


def test_missing_cancel(client):
    assert client.delete("/api/v1/sabtenam/99").status_code == 404
