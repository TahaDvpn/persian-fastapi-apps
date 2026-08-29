def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def _survey(client):
    r = client.post("/api/v1/porseshnameha", json={"onvan": "رضایت مترو", "sharh": "خط ۱"})
    assert r.status_code == 201, r.text
    return r.json()


def test_pasokh_va_natije(client):
    s = _survey(client)
    soal = client.post(
        f"/api/v1/porseshnameha/{s['id']}/soalha",
        json={"matn": "کیفیت خدمات؟", "noe": "chandsorati", "gozineha": ["خوب", "متوسط", "بد"]},
    ).json()
    r = client.post(
        f"/api/v1/porseshnameha/{s['id']}/pasokhha",
        json={"karbar_nam": "علی", "javabha": [{"soal_id": soal["id"], "meghdar": "خوب"}]},
    )
    assert r.status_code == 201, r.text
    natije = client.get(f"/api/v1/porseshnameha/{s['id']}/natije").json()
    assert natije["soalha"][0]["shomaresh"]["خوب"] == 1


def test_gozine_namotabar(client):
    s = _survey(client)
    soal = client.post(
        f"/api/v1/porseshnameha/{s['id']}/soalha",
        json={"matn": "؟", "noe": "chandsorati", "gozineha": ["آری", "خیر"]},
    ).json()
    r = client.post(
        f"/api/v1/porseshnameha/{s['id']}/pasokhha",
        json={"karbar_nam": "زهرا", "javabha": [{"soal_id": soal["id"], "meghdar": "شاید"}]},
    )
    assert r.status_code == 422


def test_baste_pasokh_nemidehad(client):
    s = _survey(client)
    soal = client.post(
        f"/api/v1/porseshnameha/{s['id']}/soalha",
        json={"matn": "نظر", "noe": "matni", "gozineha": []},
    ).json()
    assert client.post(f"/api/v1/porseshnameha/{s['id']}/payan").json()["vaziat"] == "baste"
    r = client.post(
        f"/api/v1/porseshnameha/{s['id']}/pasokhha",
        json={"karbar_nam": "رضا", "javabha": [{"soal_id": soal["id"], "meghdar": "عالی"}]},
    )
    assert r.status_code == 409
    assert "بسته" in r.json()["detail"]


def test_porseshname_nist(client):
    assert client.get("/api/v1/porseshnameha/99").status_code == 404


def test_soal_chandsorati_bedun_gozine(client):
    s = _survey(client)
    r = client.post(
        f"/api/v1/porseshnameha/{s['id']}/soalha",
        json={"matn": "؟", "noe": "chandsorati", "gozineha": ["فقط"]},
    )
    assert r.status_code == 422
