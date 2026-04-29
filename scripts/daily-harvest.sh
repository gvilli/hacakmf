#!/usr/bin/env bash
# =============================================================================
# daily-harvest.sh
# -----------------------------------------------------------------------------
# Sammelt deterministisch Fakten fuer den Daily-Close-Out (Rolle 14_CHIEF_OF_STAFF).
# Schreibt eine JSON-Datei nach .agency/memory/daily/_harvest_<DATE>.json, die der
# Agent im Workflow daily_close_out.md interpretiert.
#
# Das Skript ist defensiv: fehlende Tools (git, gh, jq, sonar-report) fuehren
# NICHT zum Abbruch, sondern zu "null"-Werten oder Status-Flags im Output.
#
# Usage:
#   scripts/daily-harvest.sh                # heute
#   scripts/daily-harvest.sh 2026-04-24     # expliziter Tag
#
# Pfadkonvention: das Skript wird aus dem Repo-Root aufgerufen ODER aus
# scripts/ heraus -- es ermittelt den Repo-Root selbst.
# =============================================================================

set -eo pipefail

# -----------------------------------------------------------------------------
# 0. Helper
# -----------------------------------------------------------------------------
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$REPO_ROOT"

DATE="${1:-$(date +%Y-%m-%d)}"
ISO_WEEK="$(date -j -f "%Y-%m-%d" "$DATE" +"%G-W%V" 2>/dev/null || date -d "$DATE" +"%G-W%V" 2>/dev/null || echo "unknown")"

OUT_DIR=".agency/memory/daily"
OUT_FILE="$OUT_DIR/_harvest_${DATE}.json"
mkdir -p "$OUT_DIR"

_has() { command -v "$1" >/dev/null 2>&1; }
_json_string() {
  # Escaped JSON-String aus stdin; fallback ohne jq
  if _has jq; then
    jq -Rs .
  else
    sed 's/\\/\\\\/g; s/"/\\"/g; s/\x09/\\t/g' | awk 'BEGIN{printf "\""} {printf "%s\\n", $0} END{printf "\""}'
  fi
}

# -----------------------------------------------------------------------------
# 1. Git-Signale (Commits, Typen, Hotfix, Tags, ADRs)
# -----------------------------------------------------------------------------
GIT_COMMITS_TODAY=0
GIT_TYPES_JSON='{}'
GIT_AUTHORS_JSON='[]'
HOTFIX_MERGED=false
PHASE_TAG_PUSHED=false
ADR_ADDED=false
SPRINT_END_TAG=false

if _has git && git rev-parse --git-dir >/dev/null 2>&1; then
  SINCE="${DATE} 00:00:00"
  UNTIL="${DATE} 23:59:59"
  GIT_COMMITS_TODAY=$(git log --since="$SINCE" --until="$UNTIL" --pretty=oneline 2>/dev/null | wc -l | tr -d ' ')

  # Conventional-Commit-Typen zaehlen (feat|fix|refactor|chore|docs|perf|test|hotfix)
  if [ "$GIT_COMMITS_TODAY" -gt 0 ]; then
    _types_raw=$(git log --since="$SINCE" --until="$UNTIL" --pretty=format:"%s" 2>/dev/null \
      | awk '{ match($0, /^(feat|fix|refactor|chore|docs|perf|test|hotfix)/, m); if (m[1]) print m[1] }' \
      | sort | uniq -c | awk '{print "\""$2"\":"$1}' | paste -sd "," -)
    [ -n "$_types_raw" ] && GIT_TYPES_JSON="{${_types_raw}}"

    GIT_AUTHORS_JSON=$(git log --since="$SINCE" --until="$UNTIL" --pretty=format:"%an" 2>/dev/null \
      | sort -u | awk 'BEGIN{printf "["} NR>1{printf ","} {printf "\"%s\"", $0} END{printf "]"}')
  fi

  # Hotfix-Merges (Branch-Name) heute
  if git log --since="$SINCE" --until="$UNTIL" --merges --pretty=format:"%s" 2>/dev/null | grep -qi "hotfix/"; then
    HOTFIX_MERGED=true
  fi

  # Phase-Transition-Tags heute
  if git tag --list --contains HEAD 2>/dev/null | grep -Eq "^(phase[0-9]+-spec-frozen|phase[0-9]+-released)$"; then
    # Pruefen ob Tag heute gesetzt wurde
    if git for-each-ref --format="%(refname:short) %(creatordate:short)" refs/tags 2>/dev/null \
        | awk -v d="$DATE" '$2==d {print $1}' | grep -Eq "^phase[0-9]"; then
      PHASE_TAG_PUSHED=true
    fi
  fi

  # ADR-Diff (neue Eintraege in decisions.md heute)
  if git log --since="$SINCE" --until="$UNTIL" --name-only --pretty=format: -- .agency/memory/decisions.md 2>/dev/null | grep -q "decisions.md"; then
    ADR_ADDED=true
  fi

  # Sprint-End-Tag (konvention: sprint-XX-end)
  if git for-each-ref --format="%(refname:short) %(creatordate:short)" refs/tags 2>/dev/null \
      | awk -v d="$DATE" '$2==d {print $1}' | grep -Eq "^sprint-[0-9]+-end$"; then
    SPRINT_END_TAG=true
  fi
fi

# -----------------------------------------------------------------------------
# 2. CI-Status (GitHub CLI optional)
# -----------------------------------------------------------------------------
CI_MAIN_STATUS="unknown"
if _has gh && gh auth status >/dev/null 2>&1; then
  CI_MAIN_STATUS=$(gh run list --branch main --limit 1 --json status,conclusion 2>/dev/null \
    | (_has jq && jq -r '.[0].conclusion // .[0].status // "unknown"') 2>/dev/null || echo "unknown")
fi

# -----------------------------------------------------------------------------
# 3. SonarQube-Report (wenn Scanner-Report als JSON vorliegt)
# -----------------------------------------------------------------------------
SONAR_QUALITY_GATE="unknown"
SONAR_REPORT=".scannerwork/report-task.txt"
if [ -f "$SONAR_REPORT" ]; then
  SONAR_QUALITY_GATE="report_present"
fi

QUALITY_GATE_RED_STREAK=0
# Red-Streak wird im Agenten synthetisiert aus den letzten N Daily-Files;
# der Harvester liefert nur den heutigen Status.

# -----------------------------------------------------------------------------
# 4. Coverage
# -----------------------------------------------------------------------------
COVERAGE_BACKEND="null"
COVERAGE_FRONTEND="null"
if [ -f "backend/coverage.xml" ]; then
  # pytest-cov Cobertura: line-rate Attribut auf <coverage ...>
  _cov=$(grep -o 'line-rate="[0-9.]*"' backend/coverage.xml | head -1 | grep -o '[0-9.]*' || echo "")
  [ -n "$_cov" ] && COVERAGE_BACKEND=$(awk -v c="$_cov" 'BEGIN{printf "%.1f", c*100}')
fi
if [ -f "frontend/coverage/lcov.info" ]; then
  _lf=$(grep -c "^LF:" frontend/coverage/lcov.info 2>/dev/null || echo 0)
  _lh=$(grep -c "^LH:" frontend/coverage/lcov.info 2>/dev/null || echo 0)
  # Einfache Mittelung ueber alle Files; fuer praezise Zahlen spaeter anpassen
  if [ "$_lf" -gt 0 ]; then
    COVERAGE_FRONTEND=$(awk -v lh="$_lh" -v lf="$_lf" 'BEGIN{printf "%.1f", (lh/lf)*100}')
  fi
fi

# -----------------------------------------------------------------------------
# 5. CVE-Zaehlungen (pip-audit / npm audit, wenn verfuegbar)
# -----------------------------------------------------------------------------
CVE_BACKEND_HIGH=0
CVE_BACKEND_CRITICAL=0
CVE_FRONTEND_HIGH=0
CVE_FRONTEND_CRITICAL=0
CVE_HIGH_AGE_DAYS=0

if _has pip-audit; then
  _pip_out=$(pip-audit -r backend/requirements.txt --format json 2>/dev/null || echo "[]")
  if _has jq; then
    CVE_BACKEND_HIGH=$(echo "$_pip_out" | jq '[.vulnerabilities[]? | select(.fix_versions != null) | select(.severity=="HIGH")] | length' 2>/dev/null || echo 0)
    CVE_BACKEND_CRITICAL=$(echo "$_pip_out" | jq '[.vulnerabilities[]? | select(.severity=="CRITICAL")] | length' 2>/dev/null || echo 0)
  fi
fi

if _has npm && [ -f frontend/package.json ]; then
  _npm_out=$(cd frontend && npm audit --json --omit=dev 2>/dev/null || echo "{}")
  if _has jq; then
    CVE_FRONTEND_HIGH=$(echo "$_npm_out" | jq '.metadata.vulnerabilities.high // 0' 2>/dev/null || echo 0)
    CVE_FRONTEND_CRITICAL=$(echo "$_npm_out" | jq '.metadata.vulnerabilities.critical // 0' 2>/dev/null || echo 0)
  fi
fi

# CVE-Alter: heuristisch aus letzter ADR mit type=CVE-Akzeptanz
# (Agent ermittelt exakt aus memory/decisions.md; hier nur Platzhalter)

# -----------------------------------------------------------------------------
# 6. Inbox-Auswertung
# -----------------------------------------------------------------------------
INBOX_PENDING_COUNT=0
INBOX_OLDEST_PENDING_AGE_DAYS=0

if [ -d ".agency/agent_inbox" ]; then
  INBOX_PENDING_COUNT=$(grep -rh "status: *\"\{0,1\}PENDING" .agency/agent_inbox/ 2>/dev/null | wc -l | tr -d ' ')
  # Alter aus mtime der aeltesten PENDING-haltigen Datei
  _oldest=$(grep -rl "status: *\"\{0,1\}PENDING" .agency/agent_inbox/ 2>/dev/null \
    | xargs -I {} stat -f "%m %N" {} 2>/dev/null \
    | sort -n | head -1 | awk '{print $1}')
  if [ -n "$_oldest" ]; then
    _now=$(date +%s)
    INBOX_OLDEST_PENDING_AGE_DAYS=$(( (_now - _oldest) / 86400 ))
  fi
fi

# -----------------------------------------------------------------------------
# 7. Doc-Sessions
# -----------------------------------------------------------------------------
DOC_SESSION_TODAY=false
if [ -f ".agency/memory/doc_sessions/${DATE}.md" ]; then
  DOC_SESSION_TODAY=true
fi

# -----------------------------------------------------------------------------
# 8. Cadence-Hinweise (Tage seit letztem Weekly)
# -----------------------------------------------------------------------------
DAYS_SINCE_LAST_WEEKLY="null"
CADENCE_FILE=".agency/memory/_meta/cadence.json"
if [ -f "$CADENCE_FILE" ] && _has jq; then
  _last_weekly=$(jq -r '.weekly.last_run // empty' "$CADENCE_FILE")
  if [ -n "$_last_weekly" ]; then
    _last_ts=$(date -j -f "%Y-%m-%d" "$_last_weekly" +%s 2>/dev/null || date -d "$_last_weekly" +%s 2>/dev/null || echo "")
    _today_ts=$(date -j -f "%Y-%m-%d" "$DATE" +%s 2>/dev/null || date -d "$DATE" +%s 2>/dev/null || echo "")
    if [ -n "$_last_ts" ] && [ -n "$_today_ts" ]; then
      DAYS_SINCE_LAST_WEEKLY=$(( (_today_ts - _last_ts) / 86400 ))
    fi
  fi
fi

# -----------------------------------------------------------------------------
# 9. JSON schreiben
# -----------------------------------------------------------------------------
cat > "$OUT_FILE" <<EOF
{
  "date": "${DATE}",
  "iso_week": "${ISO_WEEK}",
  "generated_by": "scripts/daily-harvest.sh",
  "git": {
    "commits_today": ${GIT_COMMITS_TODAY},
    "types": ${GIT_TYPES_JSON},
    "authors": ${GIT_AUTHORS_JSON},
    "hotfix_merged_today": ${HOTFIX_MERGED},
    "phase_tag_pushed_today": ${PHASE_TAG_PUSHED},
    "sprint_end_tag_today": ${SPRINT_END_TAG},
    "adr_added_today": ${ADR_ADDED}
  },
  "ci": {
    "main_status": "${CI_MAIN_STATUS}"
  },
  "sonar": {
    "quality_gate": "${SONAR_QUALITY_GATE}",
    "red_streak_days": ${QUALITY_GATE_RED_STREAK}
  },
  "coverage": {
    "backend_pct": ${COVERAGE_BACKEND},
    "frontend_pct": ${COVERAGE_FRONTEND}
  },
  "security": {
    "cve_backend_high": ${CVE_BACKEND_HIGH},
    "cve_backend_critical": ${CVE_BACKEND_CRITICAL},
    "cve_frontend_high": ${CVE_FRONTEND_HIGH},
    "cve_frontend_critical": ${CVE_FRONTEND_CRITICAL},
    "cve_high_age_days": ${CVE_HIGH_AGE_DAYS}
  },
  "inbox": {
    "pending_count": ${INBOX_PENDING_COUNT},
    "oldest_pending_age_days": ${INBOX_OLDEST_PENDING_AGE_DAYS}
  },
  "docs": {
    "doc_session_today": ${DOC_SESSION_TODAY}
  },
  "cadence_hints": {
    "days_since_last_weekly": ${DAYS_SINCE_LAST_WEEKLY}
  }
}
EOF

echo "[daily-harvest] wrote ${OUT_FILE}"
echo "[daily-harvest] next step: run workflow .agency/workflows/daily_close_out.md with this file as input"
