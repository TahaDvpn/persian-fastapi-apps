def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def _hesab(client, code: str, nam: str, noe: str = "daraei"):
    r = client.post("/api/v1/hesabha", json={"code": code, "nam": nam, "noe": noe})
    assert r.status_code == 201, r.text
    return r.json()


def test_sakhte_hesab_va_mande(client):
    naghd = _hesab(client, "1001", "صندوق")
    forush = _hesab(client, "4001", "فروش", "daramad")
    body = {
        "shomare": "SAN-1",
        "sharh": "فروش نقدی",
        "tarikh": "1403-06-01",
        "radifha": [
            {"hesab_id": naghd["id"], "bedehkar_rial": 1_000_000, "bestankar_rial": 0},
            {"hesab_id": forush["id"], "bedehkar_rial": 0, "bestankar_rial": 1_000_000},
        ],
    }
    r = client.post("/api/v1/sanadha", json=body)
    assert r.status_code == 201, r.text
    assert len(r.json()["radifha"]) == 2
    got = client.get(f"/api/v1/hesabha/{naghd['id']}").json()
    assert got["mande_rial"] == 1_000_000


def test_sanad_taraz_nist(client):
    a = _hesab(client, "1101", "بانک")
    b = _hesab(client, "4101", "درآمد", "daramad")
    r = client.post(
        "/api/v1/sanadha",
        json={
            "shomare": "SAN-2",
            "sharh": "نامتراز",
            "tarikh": "1403-06-02",
            "radifha": [
                {"hesab_id": a["id"], "bedehkar_rial": 100, "bestankar_rial": 0},
                {"hesab_id": b["id"], "bedehkar_rial": 0, "bestankar_rial": 50},
            ],
        },
    )
    assert r.status_code == 422
    assert "تراز" in r.json()["detail"]


def test_code_tekrari(client):
    _hesab(client, "1001", "صندوق")
    r = client.post("/api/v1/hesabha", json={"code": "1001", "nam": "دیگر", "noe": "daraei"})
    assert r.status_code == 409


def test_noe_namotabar(client):
    r = client.post("/api/v1/hesabha", json={"code": "9", "nam": "x", "noe": "xyz"})
    assert r.status_code == 422


def test_hesab_nist(client):
    assert client.get("/api/v1/hesabha/99").status_code == 404
    assert "پیدا نشد" in client.get("/api/v1/hesabha/99").json()["detail"]


def test_sanad_hesab_namojud(client):
    a = _hesab(client, "1", "الف")
    r = client.post(
        "/api/v1/sanadha",
        json={
            "shomare": "SAN-9",
            "sharh": "بد",
            "tarikh": "1403-01-01",
            "radifha": [
                {"hesab_id": a["id"], "bedehkar_rial": 10, "bestankar_rial": 0},
                {"hesab_id": 999, "bedehkar_rial": 0, "bestankar_rial": 10},
            ],
        },
    )
    assert r.status_code == 404
