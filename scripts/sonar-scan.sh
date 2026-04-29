#!/usr/bin/env bash
# QA-Profil starten (optional), Bootstrap (API), SonarScanner im Container ausführen.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ "${1:-}" == "--with-up" ]]; then
  docker compose --profile qa up -d sonarqube sonarqube-db
  shift
fi

if [[ -f .env ]]; then
  set -a
  # shellcheck disable=SC1091
  source .env
  set +a
fi

"${REPO_ROOT}/scripts/sonarqube-bootstrap.sh"

set -a
if [[ -f .env.sonar.local ]]; then
  # shellcheck disable=SC1091
  source .env.sonar.local
fi
set +a

if [[ -z "${SONAR_TOKEN:-}" ]]; then
  echo "Fehler: SONAR_TOKEN fehlt nach Bootstrap (.env.sonar.local)." >&2
  exit 1
fi

docker compose --profile qa run --rm -e "SONAR_TOKEN=${SONAR_TOKEN}" sonar-scanner
