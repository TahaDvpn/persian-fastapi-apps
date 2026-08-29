from app.services.logic import overlaps
from datetime import datetime, timezone


def test_health(client):
    assert client.get("/health").json()["vaziat"] == "ok"


def test_invalid_noe(client):
    resp = client.post("/api/v1/heyvan", json={"nam": "فیلو", "noe": "babr", "nam_saheb": "نیما", "sen_sal": 2})
    assert resp.status_code == 422
    assert "نوع حیوان" in resp.json()["detail"]


def test_create_heyvan_and_visit(client):
    heyvan = client.post(
        "/api/v1/heyvan",
        json={"nam": "پشمک", "noe": "gorbe", "nam_saheb": "سارا", "sen_sal": 3},
    ).json()
    vizite = client.post(
        "/api/v1/vizite",
        json={
            "heyvan_id": heyvan["id"],
            "tarikh_saat": "2026-08-26T10:00:00Z",
            "elat": "واکسن",
            "hazine": 800000,
        },
    )
    assert vizite.status_code == 201
    assert vizite.json()["vaziat"] == "dar_entezar"


def test_overlap_rejected(client):
    heyvan = client.post(
        "/api/v1/heyvan", json={"nam": "راکون", "noe": "sag", "nam_saheb": "امید", "sen_sal": 4}
    ).json()
    ok = client.post(
        "/api/v1/vizite",
        json={"heyvan_id": heyvan["id"], "tarikh_saat": "2026-08-26T10:00:00Z", "elat": "چکاپ"},
    )
    assert ok.status_code == 201
    bad = client.post(
        "/api/v1/vizite",
        json={"heyvan_id": heyvan["id"], "tarikh_saat": "2026-08-26T10:15:00Z", "elat": "ناخن"},
    )
    assert bad.status_code == 409
    assert "همپوشانی" in bad.json()["detail"]


def test_other_pet_can_overlap(client):
    a = client.post("/api/v1/heyvan", json={"nam": "آ", "noe": "sag", "nam_saheb": "ا۱", "sen_sal": 1}).json()
    b = client.post("/api/v1/heyvan", json={"nam": "ب", "noe": "sag", "nam_saheb": "ا۲", "sen_sal": 1}).json()
    client.post("/api/v1/vizite", json={"heyvan_id": a["id"], "tarikh_saat": "2026-08-26T11:00:00Z", "elat": "x"})
    other = client.post(
        "/api/v1/vizite", json={"heyvan_id": b["id"], "tarikh_saat": "2026-08-26T11:00:00Z", "elat": "y"}
    )
    assert other.status_code == 201


def test_badi_cache_and_complete(client):
    heyvan = client.post(
        "/api/v1/heyvan", json={"nam": "توپول", "noe": "khargush", "nam_saheb": "لیلا", "sen_sal": 1}
    ).json()
    vizite = client.post(
        "/api/v1/vizite",
        json={"heyvan_id": heyvan["id"], "tarikh_saat": "2026-08-27T09:00:00Z", "elat": "دندان"},
    ).json()
    first = client.get(f"/api/v1/heyvan/{heyvan['id']}/badi").json()
    assert first["manba"] == "database"
    assert first["vizite_badi"]["id"] == vizite["id"]
    second = client.get(f"/api/v1/heyvan/{heyvan['id']}/badi").json()
    assert second["manba"] == "cache"
    done = client.post(f"/api/v1/vizite/{vizite['id']}/anjam").json()
    assert done["vaziat"] == "anjam_shode"
    after = client.get(f"/api/v1/heyvan/{heyvan['id']}/badi").json()
    assert after["vizite_badi"] is None


def test_missing_heyvan(client):
    resp = client.post(
        "/api/v1/vizite", json={"heyvan_id": 9, "tarikh_saat": "2026-08-26T10:00:00Z", "elat": "x"}
    )
    assert resp.status_code == 404
    assert resp.json()["detail"] == "حیوان پیدا نشد"


def test_overlap_helper():
    a = datetime(2026, 8, 25, 10, 0, tzinfo=timezone.utc)
    b = datetime(2026, 8, 25, 10, 30, tzinfo=timezone.utc)
    c = datetime(2026, 8, 25, 10, 15, tzinfo=timezone.utc)
    d = datetime(2026, 8, 25, 10, 45, tzinfo=timezone.utc)
    assert overlaps(a, b, c, d) is True
    e = datetime(2026, 8, 25, 10, 30, tzinfo=timezone.utc)
    f = datetime(2026, 8, 25, 11, 0, tzinfo=timezone.utc)
    assert overlaps(a, b, e, f) is False
