#!/usr/bin/env bash
# Load the exported problem set into a database, replacing its "problems" collection.
# Users, submissions and everything else in the target database are left alone.
# Usage: ./scripts/restore-problems.sh <mongo-uri>
#   With the compose stack on the server:  ./scripts/restore-problems.sh mongodb://localhost:27017
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
URI="${1:?Usage: restore-problems.sh <mongo-uri>}"
ARCHIVE="${ROOT}/db_export/problems.archive.gz"
[ -f "${ARCHIVE}" ] || { echo "Missing ${ARCHIVE}. Run scripts/export-problems.sh first." >&2; exit 1; }
mongorestore --quiet --uri="${URI}" --gzip --archive="${ARCHIVE}" --nsInclude="${DB_NAME:-ifelse_db}.problems" --drop
echo "Restored problems into ${URI}"
