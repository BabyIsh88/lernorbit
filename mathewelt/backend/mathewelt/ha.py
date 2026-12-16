"""Verbindung zu Home Assistant über die interne Supervisor-API.

Die App nutzt ausschließlich das vom Supervisor automatisch gesetzte
``SUPERVISOR_TOKEN`` (Option ``homeassistant_api: true``). Es wird kein
Token gespeichert oder ausgegeben. Schreibende Aufrufe laufen in einem
Hintergrund-Thread, damit das Kind nie auf Home Assistant warten muss.
"""

from __future__ import annotations

import json
import logging
import os
import queue
import threading
import urllib.error
import urllib.request

log = logging.getLogger("mathewelt.ha")


class HAClient:
    def __init__(self, base: str = "http://supervisor/core/api", token: str | None = None, timeout: float = 5.0):
        self.base = base.rstrip("/")
        self.token = token or os.environ.get("SUPERVISOR_TOKEN", "")
        self.timeout = timeout
        self._q: queue.Queue = queue.Queue(maxsize=200)
        self._t = threading.Thread(target=self._worker, name="ha-writer", daemon=True)
        self._t.start()

    @property
    def available(self) -> bool:
        return bool(self.token)

    def _request(self, method: str, path: str, body: dict | None = None):
        if not self.token:
            return None
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(f"{self.base}{path}", data=data, method=method, headers={
            "Authorization": f"Bearer {self.token}", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:  # noqa: S310 - feste interne Adresse
            raw = resp.read()
            return json.loads(raw) if raw else None

    def _worker(self) -> None:
        while True:
            method, path, body = self._q.get()
            try:
                self._request(method, path, body)
            except (urllib.error.URLError, OSError, ValueError) as exc:
                log.warning("Home Assistant nicht erreichbar (%s %s): %s", method, path, exc)

    def _enqueue(self, method: str, path: str, body: dict) -> None:
        if not self.token:
            return
        try:
            self._q.put_nowait((method, path, body))
        except queue.Full:
            log.warning("Warteschlange zu Home Assistant voll, Meldung verworfen")

    # ------------------------------------------------------------ öffentliche Methoden

    def get_state(self, entity_id: str) -> dict | None:
        try:
            return self._request("GET", f"/states/{entity_id}")
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            log.warning("Status %s nicht lesbar: %s", entity_id, exc)
        except (urllib.error.URLError, OSError, ValueError) as exc:
            log.warning("Status %s nicht lesbar: %s", entity_id, exc)
        return None

    def entity_ids(self, domain: str) -> list[str] | None:
        """Alle Entitäten einer Domäne (für die automatische Suche nach dem Ferien-Sensor). None = nicht lesbar."""
        try:
            rows = self._request("GET", "/states") or []
        except (urllib.error.URLError, OSError, ValueError) as exc:
            log.warning("Entitäten nicht lesbar: %s", exc)
            return None
        return sorted(r["entity_id"] for r in rows if str(r.get("entity_id", "")).startswith(domain + "."))

    def set_state(self, entity_id: str, state, attributes: dict) -> None:
        self._enqueue("POST", f"/states/{entity_id}", {"state": str(state), "attributes": attributes})

    def fire_event(self, event_type: str, data: dict) -> None:
        self._enqueue("POST", f"/events/{event_type}", data)
