#!/usr/bin/with-contenv sh
# Startet die App auf dem Ingress-Port. MATHEWELT_DEV wird hier nie gesetzt:
# ohne Ingress-Kopfzeilen vom Supervisor gibt es keine Rolle und damit keinen Zugriff.
set -e
unset MATHEWELT_DEV MATHEWELT_DEV_NOW
mkdir -p /data/backups
cd /app
exec python -m uvicorn mathewelt.app:app --host 0.0.0.0 --port 8099 --no-server-header --log-level info
