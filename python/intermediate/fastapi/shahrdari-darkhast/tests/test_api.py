def test_health(client):
    assert client.get("/health").json() == {"vaziat": "ok"}


def test_unknown_noe(client):
    resp = client.post("/api/v1/darkhast", json={"nam_shahrvand": "علی", "noe": "taxi", "tozih": ""})
    assert resp.status_code == 422


def test_happy_workflow(client):
    d = client.post("/api/v1/darkhast", json={"nam_shahrvand": "مینا", "noe": "asfalt", "tozih": "چاله"}).json()
    assert d["vaziat"] == "sabt"
    mid = client.post(f"/api/v1/darkhast/{d['id']}/pishraft", json={"vaziat": "barresi"})
    assert mid.json()["vaziat"] == "barresi"
    done = client.post(f"/api/v1/darkhast/{d['id']}/pishraft", json={"vaziat": "anjam"})
    assert done.json()["vaziat"] == "anjam"


def test_skip_state_rejected(client):
    d = client.post("/api/v1/darkhast", json={"nam_shahrvand": "رضا", "noe": "cheragh", "tozih": ""}).json()
    resp = client.post(f"/api/v1/darkhast/{d['id']}/pishraft", json={"vaziat": "anjam"})
    assert resp.status_code == 409


def test_rad_from_barresi(client):
    d = client.post("/api/v1/darkhast", json={"nam_shahrvand": "سارا", "noe": "park", "tozih": ""}).json()
    client.post(f"/api/v1/darkhast/{d['id']}/pishraft", json={"vaziat": "barresi"})
    rad = client.post(f"/api/v1/darkhast/{d['id']}/pishraft", json={"vaziat": "rad"})
    assert rad.json()["vaziat"] == "rad"


def test_amar_cache(client):
    client.post("/api/v1/darkhast", json={"nam_shahrvand": "نادر", "noe": "fazelab", "tozih": ""})
    first = client.get("/api/v1/amar").json()
    assert first["source"] == "database"
    assert first["tedad_baz"] == 1
    assert first["bar_noe"]["fazelab"] == 1
    second = client.get("/api/v1/amar").json()
    assert second["source"] == "cache"


def test_amar_excludes_closed(client):
    d = client.post("/api/v1/darkhast", json={"nam_shahrvand": "لیلا", "noe": "park", "tozih": ""}).json()
    client.post(f"/api/v1/darkhast/{d['id']}/pishraft", json={"vaziat": "barresi"})
    client.post(f"/api/v1/darkhast/{d['id']}/pishraft", json={"vaziat": "anjam"})
    amar = client.get("/api/v1/amar").json()
    assert amar["tedad_baz"] == 0


def test_missing_pishraft(client):
    assert client.post("/api/v1/darkhast/99/pishraft", json={"vaziat": "barresi"}).status_code == 404
