from fastapi.testclient import TestClient

from app import registry
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_registry_has_18_fields():
    assert len(client.get("/api/registry").json()) == 18


def test_passport_fields_are_encrypted_and_private():
    for f in client.get("/api/registry").json():
        if f["key"].startswith("passport."):
            assert f["encrypted"] and f["max"] == "private"


def test_unknown_field_is_404():
    r = client.get("/api/registry/passport.photo")
    assert r.status_code == 404
    assert r.json()["detail"] == "FIELD_NOT_FOUND"


def test_registry_is_valid():
    registry.validate()
