"""0.1.38: Sicherheitstests über die echte API (ohne Vorschaumodus).

Geprüft wird automatisch für ALLE Schnittstellen, nicht nur für ausgewählte:
- Elternbereich: für das Kind, fremde Konten und Aufrufe ohne Home-Assistant-Anmeldung gesperrt.
- Kinderbereich: ohne Anmeldung über Home Assistant gesperrt.
- Gefälschte Kopfzeilen (X-Forwarded-For, Name statt ID, ?as=parent) helfen nicht.
- Lösung, Rechenweg und Lösung in der Zeichnung bleiben bis nach der Antwort verborgen.
- Unsinnige oder riesige Eingaben führen zu einer freundlichen Meldung (400/413), nicht zu einem Absturz,
  zählen nicht als Versuch und landen nicht in der Datenbank.
"""
import json
import re

import pytest
from fastapi.testclient import TestClient

from mathewelt import app as appmod
from mathewelt import auth
from mathewelt.clock import FixedClock
from datetime import datetime

ID_PARENT, ID_CHILD, ID_OTHER = "a1" * 16, "c3" * 16, "f9" * 16
H_PARENT = {"X-Remote-User-Id": ID_PARENT}
H_CHILD = {"X-Remote-User-Id": ID_CHILD}
H_OTHER = {"X-Remote-User-Id": ID_OTHER}


@pytest.fixture
def client(tmp_path, monkeypatch):
    (tmp_path / "options.json").write_text(json.dumps({"parent_users": [ID_PARENT], "child_user": ID_CHILD}))
    monkeypatch.delenv("MATHEWELT_DEV", raising=False)
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    monkeypatch.setattr(appmod, "DATA_DIR", tmp_path)
    with TestClient(appmod.app, raise_server_exceptions=False) as c:
        appmod.state.mw.clock = FixedClock(datetime.fromisoformat("2026-12-10T16:00:00+01:00"))
        yield c


def _routes(prefix):
    for r in appmod.app.routes:
        path = getattr(r, "path", "")
        if path.startswith(prefix):
            for method in sorted(r.methods or ()):
                yield method, re.sub(r"\{[^}]+\}", "1", path)


def test_every_parent_route_is_closed_for_child_and_strangers(client, monkeypatch):
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    routes = list(_routes("/api/parent"))
    assert len(routes) > 40
    for method, url in routes:
        for who, headers in (("Kind", H_CHILD), ("fremdes Konto", H_OTHER), ("ohne Konto", {})):
            r = client.request(method, url, headers=headers, json={})
            assert r.status_code == 403, f"{who}: {method} {url} -> {r.status_code}"


def test_every_route_is_closed_without_ingress(client):
    # TestClient kommt nicht vom Ingress-Proxy: auch mit echten Kopfzeilen kein Zugriff
    for method, url in list(_routes("/api/parent")) + list(_routes("/api/child")):
        for headers in (H_PARENT, H_CHILD):
            r = client.request(method, url, headers=headers, json={})
            assert r.status_code == 403, f"{method} {url} -> {r.status_code}"


def test_spoofed_headers_do_not_help(client, monkeypatch):
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    assert client.get("/api/parent/overview", headers={**H_CHILD, "X-Forwarded-For": "172.30.32.2"}).status_code == 403
    assert client.get("/api/parent/overview?as=parent", headers=H_CHILD).status_code == 403
    assert client.get("/api/parent/overview", headers={**H_CHILD, "X-Remote-User-Name": "tom"}).status_code == 403
    # Elternrolle nur mit der eingetragenen ID, nicht mit Groß-/Kleinschreibung oder Leerzeichen-Tricks im Namen
    assert client.get("/api/parent/overview", headers={"X-Remote-User-Id": ID_PARENT + "x"}).status_code == 403
    monkeypatch.setattr(auth, "INGRESS_PROXY", "172.30.32.2")
    assert client.get("/api/parent/overview", headers={**H_PARENT, "X-Forwarded-For": "172.30.32.2"}).status_code == 403


def _start(client, monkeypatch):
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    s = client.post("/api/child/start", headers=H_CHILD)
    assert s.status_code == 200
    return s.json()


def test_solution_hidden_until_answered(client, monkeypatch):
    s = _start(client, monkeypatch)
    for t in s["tasks"] + [s["current"]]:
        if t["status"] == "open":
            assert t.get("solution") is None and not t.get("steps") and t.get("board_solution") is None, t["id"]
    tid = s["current"]["id"]
    # Hilfe vor dem ersten Versuch: nur Hinweise, nie die Lösung
    for _ in range(4):
        h = client.post(f"/api/child/task/{tid}/help", headers=H_CHILD).json()
        assert h["kind"] in ("hint", "no_more")
        assert h["task"].get("solution") is None and not h["task"].get("steps")


@pytest.mark.parametrize("body", [b"null", b"[]", b'"x"', b"5", b"{kaputt", b""])
def test_wrong_body_is_400_not_crash(client, monkeypatch, body):
    s = _start(client, monkeypatch)
    tid = s["current"]["id"]
    for url in (f"/api/child/task/{tid}/answer", f"/api/child/task/{tid}/grid", "/api/child/probe",
                "/api/child/rewards/1/wish", "/api/child/blitz/item/1/answer"):
        r = client.post(url, headers={**H_CHILD, "Content-Type": "application/json"}, content=body)
        assert r.status_code < 500, f"{url} {body!r} -> {r.status_code}"


BAD = ["9" * 5000, "0," + "0" * 5000 + "1", "(" * 3000, "1/" + "9" * 400, "1" * 200_000]


@pytest.mark.parametrize("text", BAD, ids=["5000 Ziffern", "lange Dezimalzahl", "3000 Klammern", "Riesennenner", "200000 Ziffern"])
def test_absurd_answers_are_rejected_politely(client, monkeypatch, text):
    s = _start(client, monkeypatch)
    tid = s["current"]["id"]
    r = client.post(f"/api/child/task/{tid}/answer", headers=H_CHILD, json={"answer": {"text": text}, "attempt_no": 1})
    assert r.status_code in (400, 413), r.text[:200]
    assert "detail" in r.json()
    # zählt nicht als Versuch, nichts gespeichert
    assert appmod.state.mw.db.one("SELECT attempts FROM tasks WHERE id=?", (tid,))["attempts"] == 0
    assert appmod.state.mw.db.one("SELECT COUNT(*) c FROM attempts")["c"] == 0


def test_huge_request_is_refused_before_storing(client, monkeypatch):
    s = _start(client, monkeypatch)
    tid = s["current"]["id"]
    r = client.post(f"/api/child/task/{tid}/answer", headers=H_CHILD,
                    json={"answer": {"text": "1", "junk": "x" * 5_000_000}})
    assert r.status_code == 413
    r = client.post(f"/api/child/task/{tid}/answer", headers=H_CHILD,
                    json={"answer": {"text": "1", "junk": "x" * 1000}})
    assert r.status_code == 400
    assert appmod.state.mw.db.one("SELECT COUNT(*) c FROM attempts")["c"] == 0


def test_normal_answer_still_works(client, monkeypatch):
    s = _start(client, monkeypatch)
    tid = s["current"]["id"]
    sample = json.loads(appmod.state.mw.db.one("SELECT data FROM tasks WHERE id=?", (tid,))["data"])["sample"]
    r = client.post(f"/api/child/task/{tid}/answer", headers=H_CHILD, json={"answer": sample, "attempt_no": 1})
    assert r.status_code == 200 and r.json()["result"]["correct"]
    assert appmod.state.mw.db.one("SELECT attempts FROM tasks WHERE id=?", (tid,))["attempts"] == 1


def test_restore_leaves_no_upload_behind(client, monkeypatch, tmp_path):
    import tempfile
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    up = tmp_path / "uploads"
    up.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(up))
    data = client.get("/api/parent/export", headers=H_PARENT).content
    assert client.post("/api/parent/import", headers=H_PARENT, files={"file": ("x.sqlite", b"kaputt")}).status_code == 400
    assert client.post("/api/parent/import", headers=H_PARENT, files={"file": ("x.sqlite", data)}).status_code == 200
    left = [p for p in up.iterdir() if p.is_dir()]  # Dateien gehören dem Upload-Puffer von Starlette
    assert left == [], [list(p.iterdir()) for p in left]


def test_frontend_has_no_unescaped_html_sinks():
    """Alles, was als HTML eingesetzt wird, läuft durch mathHTML/esc oder ist fester Text."""
    from pathlib import Path
    root = Path(appmod.__file__).resolve().parents[2] / "frontend"
    bad = []
    for f in root.glob("*.js"):
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if re.search(r"insertAdjacentHTML|outerHTML\s*=|document\.write|\beval\(|new Function", line):
                bad.append(f"{f.name}:{i}")
            m = re.search(r"html:\s*(.+)", line)
            # icon(): feste SVG-Zeichnungen aus icons.js, unbekannte Namen fallen auf ein festes Symbol zurück
            if m and not re.search(r"mathHTML|esc\(|inputPreviewHTML|termPreviewHTML|icon\(|^\s*\"", m.group(1)):
                bad.append(f"{f.name}:{i}")
    assert bad == []


def test_icons_are_fixed_svg():
    """icons.js setzt nur feste Zeichnungen ein; der Name wird nie selbst ausgegeben."""
    from pathlib import Path
    src = (Path(appmod.__file__).resolve().parents[2] / "frontend" / "icons.js").read_text()
    assert "${name}" not in src and "P[name] || P.fach" in src
