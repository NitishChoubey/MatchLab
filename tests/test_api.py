from fastapi.testclient import TestClient


def test_routes(tmp_path, monkeypatch):
    monkeypatch.setenv("MATCHLAB_DB", str(tmp_path / "prefs.sqlite"))
    monkeypatch.delenv("MATCHLAB_KEY", raising=False)
    from app import app
    with TestClient(app) as c:
        assert c.get("/").status_code == 200
        assert len(c.get("/api/cases").json()) == 12
        assert c.post("/api/compare",json={"resume":"","prefs":{}}).status_code == 422
        assert c.post("/api/history",json={"resume":"secret"}).status_code == 422
        assert c.post("/api/pdf",files={"file":("x.pdf",b"bad")}).status_code == 422
        assert c.post("/api/propose",json={"prefs":{},"message":"remote"}).status_code == 503
        assert c.post("/api/history",json={"minimum":20}).json()[0]["prefs"]["minimum"] == 20
        assert c.delete("/api/history").json() == []
