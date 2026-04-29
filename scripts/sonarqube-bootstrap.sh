#!/usr/bin/env bash
# Headless SonarQube Bootstrap: Warten auf API, Admin-Passwort, Projekt, Token.
# Voraussetzung: SONAR_ADMIN_PASSWORD in .env (SonarQube-Richtlinie: mind. 12 Zeichen,
# Großbuchstabe, Kleinbuchstabe, Ziffer, Sonderzeichen).
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ -f .env ]]; then
  set -a
  # shellcheck disable=SC1091
  source .env
  set +a
fi

SONAR_URL="${SONAR_URL:-http://127.0.0.1:9000}"
SONAR_URL="${SONAR_URL%/}"
SONAR_PROJECT_KEY="${SONAR_PROJECT_KEY:-blueprint-agency}"
SONAR_PROJECT_NAME="${SONAR_PROJECT_NAME:-Blueprint Agency}"
TOKEN_NAME="${SONAR_TOKEN_NAME:-blueprint-scanner-automation}"
SONAR_LOCAL_ENV="${SONAR_LOCAL_ENV:-.env.sonar.local}"

log() { printf '%s\n' "$*" >&2; }

require_admin_password() {
  if [[ -z "${SONAR_ADMIN_PASSWORD:-}" ]]; then
    log "Fehler: SONAR_ADMIN_PASSWORD ist nicht gesetzt (siehe .env.example)."
    exit 1
  fi
}

wait_for_sonar() {
  local i
  log "Warte auf SonarQube (${SONAR_URL}) …"
  for i in $(seq 1 120); do
    local body
    body="$(curl -sf "${SONAR_URL}/api/system/status" 2>/dev/null || true)"
    if echo "$body" | grep -qE '"status"[[:space:]]*:[[:space:]]*"UP"'; then
      log "SonarQube ist UP."
      return 0
    fi
    sleep 2
  done
  log "Timeout: SonarQube wurde nicht rechtzeitig bereit."
  exit 1
}

api_users_current() {
  local user="$1" pass="$2"
  curl -sf -u "${user}:${pass}" "${SONAR_URL}/api/users/current" >/dev/null
}

ensure_admin_password() {
  require_admin_password
  if api_users_current "admin" "${SONAR_ADMIN_PASSWORD}"; then
    log "Admin-Authentifizierung mit SONAR_ADMIN_PASSWORD ok."
    return 0
  fi
  if api_users_current "admin" "admin"; then
    log "Setze Admin-Passwort per API (Wechsel von Default admin/admin) …"
    local http body
    body="$(curl -sS -w "\n%{http_code}" -u "admin:admin" -X POST "${SONAR_URL}/api/users/change_password" \
      --data-urlencode "login=admin" \
      --data-urlencode "previousPassword=admin" \
      --data-urlencode "password=${SONAR_ADMIN_PASSWORD}")"
    http="$(echo "$body" | tail -n1)"
    body="$(echo "$body" | sed '$d')"
    if [[ "$http" != "204" && "$http" != "200" ]]; then
      log "change_password fehlgeschlagen (HTTP ${http}). Antwort: ${body}"
      log "Prüfe SONAR_ADMIN_PASSWORD gegen die SonarQube-Passwortrichtlinie."
      exit 1
    fi
    log "Admin-Passwort gesetzt."
    return 0
  fi
  log "Konnte weder mit SONAR_ADMIN_PASSWORD noch mit admin/admin authentifizieren."
  log "Leere SonarQube-Volumes neu aufsetzen oder korrektes SONAR_ADMIN_PASSWORD setzen."
  exit 1
}

ensure_project() {
  local user="admin" pass="${SONAR_ADMIN_PASSWORD}"
  local http body
  body="$(curl -sS -w "\n%{http_code}" -u "${user}:${pass}" -X POST "${SONAR_URL}/api/projects/create" \
    --data-urlencode "project=${SONAR_PROJECT_KEY}" \
    --data-urlencode "name=${SONAR_PROJECT_NAME}")"
  http="$(echo "$body" | tail -n1)"
  body="$(echo "$body" | sed '$d')"
  if [[ "$http" == "200" ]]; then
    log "Projekt ${SONAR_PROJECT_KEY} angelegt."
    return 0
  fi
  if echo "$body" | grep -qiE 'already exists|key already exists|already been taken'; then
    log "Projekt ${SONAR_PROJECT_KEY} existiert bereits."
    return 0
  fi
  log "projects/create fehlgeschlagen (HTTP ${http}): ${body}"
  exit 1
}

token_valid() {
  [[ -n "${SONAR_TOKEN:-}" ]] || return 1
  curl -sf -u "${SONAR_TOKEN}:" "${SONAR_URL}/api/authentication/validate" | grep -q '"valid"[[:space:]]*:[[:space:]]*true'
}

ensure_token() {
  if token_valid; then
    log "SONAR_TOKEN ist gültig; überspringe Token-Erneuerung."
    umask 077
    printf 'SONAR_TOKEN=%s\n' "${SONAR_TOKEN}" > "${SONAR_LOCAL_ENV}"
    chmod 600 "${SONAR_LOCAL_ENV}" 2>/dev/null || true
    log "Synchronisiert ${SONAR_LOCAL_ENV} mit gültigem SONAR_TOKEN."
    return 0
  fi

  local user="admin" pass="${SONAR_ADMIN_PASSWORD}"
  local http body token
  curl -sS -u "${user}:${pass}" -X POST "${SONAR_URL}/api/user_tokens/revoke" \
    --data-urlencode "name=${TOKEN_NAME}" >/dev/null 2>&1 || true

  body="$(curl -sS -w "\n%{http_code}" -u "${user}:${pass}" -X POST "${SONAR_URL}/api/user_tokens/generate" \
    --data-urlencode "name=${TOKEN_NAME}" \
    --data-urlencode "login=admin")"
  http="$(echo "$body" | tail -n1)"
  body="$(echo "$body" | sed '$d')"
  if [[ "$http" != "200" ]]; then
    log "user_tokens/generate fehlgeschlagen (HTTP ${http}): ${body}"
    exit 1
  fi
  token="$(echo "$body" | sed -n 's/.*"token"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
  if [[ -z "$token" ]]; then
    log "Konnte Token nicht aus API-Antwort parsen: ${body}"
    exit 1
  fi

  umask 077
  printf 'SONAR_TOKEN=%s\n' "$token" > "${SONAR_LOCAL_ENV}"
  chmod 600 "${SONAR_LOCAL_ENV}" 2>/dev/null || true
  log "Token geschrieben nach ${SONAR_LOCAL_ENV}"
}

main() {
  wait_for_sonar
  ensure_admin_password
  ensure_project
  ensure_token
  log "Bootstrap abgeschlossen."
}

main "$@"
