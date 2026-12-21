from app import app

client = app.test_client()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_info_fields():
    data = client.get("/api/info").get_json()
    for key in ("task_id", "az", "version", "energy_drain"):
        assert key in data


def test_energy_drain_range():
    assert 0.5 <= client.get("/api/info").get_json()["energy_drain"] <= 3.0


def test_home_page():
    r = client.get("/")
    assert r.status_code == 200
    assert b"Nightmare Dash" in r.data
