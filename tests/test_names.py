"""Namen: Anrede kommt vom angemeldeten Konto, Eltern können sie überschreiben."""
from fastapi.testclient import TestClient  # noqa: F401  (Fixture aus test_auth_api)

from mathewelt import auth
from test_auth_api import H_CHILD, H_PARENT, client  # noqa: F401

H_CHILD2 = {**H_CHILD, "X-Remote-User-Display-Name": "Mia Beispiel"}
H_ANNA = {"X-Remote-User-Id": "b2" * 16, "X-Remote-User-Name": "anna", "X-Remote-User-Display-Name": "Anna"}
U1, U2, U3 = H_PARENT["X-Remote-User-Id"], "b2" * 16, H_CHILD["X-Remote-User-Id"]


def test_names_from_ha_and_settings(client, monkeypatch):  # noqa: F811
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    me = client.get("/api/me", headers=H_CHILD2).json()
    assert me["name"] == "Mia" and me["child_name"] == "Mia"
    assert client.get("/api/child/home", headers=H_CHILD2).json()["name"] == "Mia"
    p = client.get("/api/me", headers=H_PARENT).json()
    assert p["name"] == "Tom" and p["child_name"] == "Mia"
    client.get("/api/me", headers=H_ANNA)

    people = client.get("/api/parent/people", headers=H_PARENT).json()
    assert {x["id"] for x in people} == {U1, U2, U3} and people[0]["role"] == "child"
    assert client.get("/api/parent/people", headers=H_CHILD).status_code == 403

    # Eltern tragen eigene Namen ein
    r = client.put("/api/parent/settings", headers=H_PARENT, json={"names": {U3: " Nelchen ", U1: "Papa", U2: ""}})
    assert r.status_code == 200 and r.json()["names"] == {U3: "Nelchen", U1: "Papa"}
    assert client.get("/api/me", headers=H_CHILD2).json()["name"] == "Nelchen"
    p = client.get("/api/me", headers=H_PARENT).json()
    assert p["name"] == "Papa" and p["child_name"] == "Nelchen"
    assert client.get("/api/me", headers=H_ANNA).json()["name"] == "Anna"

    # Das Kind darf Namen nicht ändern, unbekannte Konten und zu lange Namen werden abgelehnt
    assert client.put("/api/parent/settings", headers=H_CHILD, json={"names": {U3: "X"}}).status_code == 403
    assert client.put("/api/parent/settings", headers=H_PARENT, json={"names": {"u99": "X"}}).status_code == 400
    assert client.put("/api/parent/settings", headers=H_PARENT, json={"names": {U3: "x" * 31}}).status_code == 400
    assert client.put("/api/parent/settings", headers=H_PARENT, json={"names": {U3: "<b>"}}).status_code == 400


def test_word_problems_use_random_names():
    import random

    from mathewelt.mathcore import generate
    seen = set()
    for g in ("frac.sach", "mult.sach", "frac.verstehen"):
        for i in range(120):
            p = generate(g, random.Random(i), 1 + i % 3).prompt
            seen.update(w for w in p.replace(".", " ").split() if w in {"Lina", "Ben", "Emma", "Noah", "Mia", "Paul"})
    assert len(seen) >= 4
