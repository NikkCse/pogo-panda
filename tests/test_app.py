from app import app

client = app.test_client()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_info_fields():
    data = client.get("/api/info").get_json()
    for key in ("task_id", "az", "version", "max_power"):
        assert key in data


def test_max_power_range():
    assert 0.5 <= client.get("/api/info").get_json()["max_power"] <= 3.0


def test_home_page():
    r = client.get("/")
    assert r.status_code == 200
    assert b"Pogo Panda" in r.data
