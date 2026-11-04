"""Rollentrennung über die echte API (ohne Vorschaumodus)."""
import json

import pytest
from fastapi.testclient import TestClient

from mathewelt import app as appmod
from mathewelt import auth
from mathewelt.auth import RoleResolver

ID_PARENT, ID_CHILD = "a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1", "c3c3c3c3c3c3c3c3c3c3c3c3c3c3c3c3"
H_PARENT = {"X-Remote-User-Id": ID_PARENT, "X-Remote-User-Name": "tom", "X-Remote-User-Display-Name": "Tom"}
H_CHILD = {"X-Remote-User-Id": ID_CHILD, "X-Remote-User-Name": "mia", "X-Remote-User-Display-Name": "Mia"}
H_OTHER = {"X-Remote-User-Id": "f9f9f9f9f9f9f9f9f9f9f9f9f9f9f9f9", "X-Remote-User-Name": "gast", "X-Remote-User-Display-Name": "Gast"}


def test_resolver_rejects_headers_from_wrong_ip(tmp_path):
    f = tmp_path / "o.json"
    f.write_text(json.dumps({"parent_users": [ID_PARENT], "child_user": ID_CHILD}))
    r = RoleResolver(str(f), dev=False)
    assert r.resolve("192.168.1.50", {k.lower(): v for k, v in H_PARENT.items()}).role == "none"
    assert r.resolve(auth.INGRESS_PROXY, {k.lower(): v for k, v in H_PARENT.items()}).role == "parent"
    assert r.resolve(auth.INGRESS_PROXY, {k.lower(): v for k, v in H_CHILD.items()}).role == "child"
    assert r.resolve(auth.INGRESS_PROXY, {}).role == "none"


def test_names_are_not_accepted(tmp_path):
    """Nur Benutzer-IDs zählen; ein gleichlautender Anzeigename macht niemanden zum Elternteil."""
    f = tmp_path / "o.json"
    f.write_text(json.dumps({"parent_users": ["Tom", ID_PARENT], "child_user": "mia"}))
    r = RoleResolver(str(f), dev=False)
    fake = {"x-remote-user-id": "d4" * 16, "x-remote-user-name": "tom", "x-remote-user-display-name": "Tom"}
    assert r.resolve(auth.INGRESS_PROXY, fake).role == "none"
    assert r.resolve(auth.INGRESS_PROXY, {k.lower(): v for k, v in H_CHILD.items()}).role == "none"
    assert r.name_entries() == ["Tom", "mia"]


def test_resolver_ignores_dev_role_outside_dev(tmp_path):
    r = RoleResolver(str(tmp_path / "missing.json"), dev=False)
    assert r.resolve(auth.INGRESS_PROXY, {"x-remote-user-id": "u3"}, dev_role="parent").role == "none"


@pytest.fixture
def client(tmp_path, monkeypatch):
    (tmp_path / "options.json").write_text(json.dumps({"parent_users": [ID_PARENT, "b2" * 16], "child_user": ID_CHILD}))
    monkeypatch.delenv("MATHEWELT_DEV", raising=False)
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    monkeypatch.setattr(appmod, "DATA_DIR", tmp_path)
    with TestClient(appmod.app) as c:
        yield c


def test_api_without_ingress_is_closed(client):
    # TestClient kommt von "testclient", nicht vom Ingress-Proxy
    assert client.get("/api/me", headers=H_PARENT).status_code == 403
    assert client.get("/api/child/home", headers=H_CHILD).status_code == 403
    assert client.get("/api/parent/overview?as=parent").status_code == 403


def test_api_roles_via_ingress(client, monkeypatch):
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    assert client.get("/api/me", headers=H_PARENT).json()["role"] == "parent"
    assert client.get("/api/me", headers=H_CHILD).json()["role"] == "child"
    other = client.get("/api/me", headers=H_OTHER).json()
    assert other["role"] == "none" and other["configured"] is True and other["account"]["id"] == "f9" * 16
    assert client.get("/api/child/home", headers=H_OTHER).status_code == 403
    assert client.get("/api/child/home", headers=H_CHILD).status_code == 200
    for path in ["parent/overview", "parent/config", "parent/stars", "parent/export", "parent/audit", "parent/blitz"]:
        assert client.get("/api/" + path, headers=H_CHILD).status_code == 403, path
        assert client.get("/api/" + path, headers=H_PARENT).status_code == 200, path
    assert client.post("/api/parent/stars/correct", headers=H_CHILD, json={"delta": 5, "reason": "Test"}).status_code == 403
    # ?as=parent wirkt außerhalb des Vorschaumodus nicht
    assert client.get("/api/parent/overview?as=parent", headers=H_CHILD).status_code == 403
    assert client.put("/api/parent/settings", headers=H_CHILD, json={"holidays_free": False}).status_code == 403


def test_export_import_roundtrip(client, monkeypatch, tmp_path):
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    r = client.get("/api/parent/export", headers=H_PARENT)
    assert r.status_code == 200 and r.content[:15] == b"SQLite format 3"
    assert client.post("/api/parent/import", headers=H_CHILD, files={"file": ("x.sqlite", r.content)}).status_code == 403
    bad = client.post("/api/parent/import", headers=H_PARENT, files={"file": ("x.sqlite", b"kaputt")})
    assert bad.status_code == 400
    ok = client.post("/api/parent/import", headers=H_PARENT, files={"file": ("x.sqlite", r.content)})
    assert ok.status_code == 200
    assert list((tmp_path / "backups").glob("vor-import-*.sqlite"))
    assert client.get("/api/child/home", headers=H_CHILD).status_code == 200


def test_fresh_install_has_no_roles(tmp_path, monkeypatch):
    """Frisch installiert: niemand ist eingetragen, alle bekommen nur die Einrichtungshilfe."""
    (tmp_path / "options.json").write_text(json.dumps({"parent_users": []}))
    monkeypatch.delenv("MATHEWELT_DEV", raising=False)
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    monkeypatch.setattr(appmod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    with TestClient(appmod.app) as c:
        me = c.get("/api/me", headers=H_PARENT).json()
        assert me == {"role": "none", "configured": False,
                      "account": {"id": ID_PARENT, "name": "tom", "display": "Tom"}}
        assert c.get("/api/parent/overview", headers=H_PARENT).status_code == 403
        assert c.get("/api/child/home", headers=H_CHILD).status_code == 403
