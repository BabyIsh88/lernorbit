"""Rollen: Kind oder Eltern, serverseitig.

Home Assistant meldet den angemeldeten Benutzer über Ingress in den
Kopfzeilen ``X-Remote-User-Id``, ``X-Remote-User-Name`` und
``X-Remote-User-Display-Name``. Diese Kopfzeilen werden nur akzeptiert,
wenn die Anfrage vom Ingress-Proxy des Supervisors kommt (172.30.32.2).
Direkte Aufrufe von anderswo werden abgelehnt.

Welche Konten Eltern sind und welches Konto dem Kind gehört, steht in den
App-Optionen (Einstellungen → Apps → Mathewelt → Konfiguration).
Diese Seite können nur Administratoren öffnen.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path

INGRESS_PROXY = "172.30.32.2"


@dataclass
class User:
    id: str
    name: str
    display: str
    role: str  # "parent" | "child" | "none"

    @property
    def label(self) -> str:
        return self.display or self.name or self.id


class RoleResolver:
    def __init__(self, options_file: str = "/data/options.json", dev: bool | None = None):
        self.options_file = options_file
        self.dev = dev if dev is not None else os.environ.get("MATHEWELT_DEV") == "1"

    def options(self) -> dict:
        p = Path(self.options_file)
        if p.exists():
            try:
                return json.loads(p.read_text())
            except ValueError:
                return {}
        return {}

    def configured(self) -> bool:
        """True, sobald mindestens ein Elternteil eingetragen ist."""
        return any(str(x).strip() for x in self.options().get("parent_users") or [])

    def _norm(self, v: str) -> str:
        return (v or "").strip().casefold()

    def resolve(self, client_ip: str | None, headers, dev_role: str | None = None) -> User:
        if self.dev:
            role = dev_role if dev_role in ("parent", "child") else "child"
            return User("dev-" + role, "dev", ("Eltern (Vorschau)" if role == "parent" else "Kind (Vorschau)"), role)
        if client_ip != INGRESS_PROXY:
            return User("", "", "", "none")
        uid = headers.get("x-remote-user-id", "")
        name = headers.get("x-remote-user-name", "")
        display = headers.get("x-remote-user-display-name", "")
        if not uid:
            return User("", "", "", "none")
        opts = self.options()
        keys = {self._norm(uid), self._norm(name), self._norm(display)} - {""}
        parents = {self._norm(x) for x in opts.get("parent_users", [])}
        children = {self._norm(x) for x in ([opts.get("child_user")] if opts.get("child_user") else [])}
        if keys & parents:
            return User(uid, name, display, "parent")
        if keys & children:
            return User(uid, name, display, "child")
        return User(uid, name, display, "none")
