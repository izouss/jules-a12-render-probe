from app import app


def test_health():
    c = app.test_client()
    assert c.get("/api/health").status_code == 200


def test_known_branch():
    c = app.test_client()
    assert c.get("/api/build/main").status_code == 200

def test_unknown_branch():
    c = app.test_client()
    res = c.get("/api/build/unknown")
    assert res.status_code == 404
