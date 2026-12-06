#!/usr/bin/env bash
# check_matomo_retention.sh — daily retention watchdog (added 2026-12-06).
#
# Guards the all-time blog badge counters against Matomo's built-in
# "delete old data" purge. Between 2026-11-10 and 2026-12-01 a 30-day
# retention window ran every Tuesday 00:00 UTC and silently deleted raw
# tracking history, collapsing the published counter 924->279 over four
# weeks before anyone noticed (the Matomo UI still looked normal — archive
# tables survive raw purges, only log_link_visit_action/log_visit shrink).
#
# Policy: retention must be OFF, or keep at least 1830 days (5+ years) so
# the raw floor the counters count never ages out. If a short window is
# found enabled, restore the 1830-day floor and log RETENTION ERROR.
# Runs daily from crontab at 06:00 AEDT (before the Tue 11:00 purge window).
set -euo pipefail

FLOOR=1830
ENVF=/home/terry/projects/matomo-src/.env
# shellcheck disable=SC1090
set -a; . "$ENVF"; set +a

q() {
  docker exec -e MYSQL_PWD="$MATOMO_DB_PASSWORD" matomo-mariadb \
    mariadb -u "$MATOMO_DB_USER" "$MATOMO_DB_NAME" -N -B -e "$1" 2>/dev/null
}

ts="$(date -u +'%Y-%m-%dT%H:%M:%SZ')"
enable="$(q "SELECT option_value FROM option WHERE option_name='delete_logs_enable'")"
older="$(q "SELECT option_value FROM option WHERE option_name='delete_logs_older_than'")"

if [ "$enable" = "1" ]; then
  if ! [[ "$older" =~ ^[0-9]+$ ]] || [ "$older" -lt "$FLOOR" ]; then
    q "UPDATE option SET option_value='$FLOOR' WHERE option_name='delete_logs_older_than'"
    echo "RETENTION ERROR $ts: delete_logs_older_than was '${older:-unset}' (< ${FLOOR}d) — restored to $FLOOR. Short windows purge the raw history the badge counters count."
  else
    echo "retention watchdog $ts: ok (enable=1, older_than=$older >= $FLOOR)"
  fi
else
  echo "retention watchdog $ts: delete_logs disabled — safe for counters"
fi