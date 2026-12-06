#!/usr/bin/env bash
# Export the problem set (statements, starters, drivers, test cases, solutions) from the local database.
# Only the "problems" collection is exported: no users, submissions or coach history.
# Usage: ./scripts/export-problems.sh [mongo-uri]      (default: mongodb://localhost:27017)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
URI="${1:-mongodb://localhost:27017}"
DB="${DB_NAME:-ifelse_db}"
mkdir -p "${ROOT}/db_export"
mongodump --quiet --uri="${URI}" --db="${DB}" --collection=problems --gzip --archive="${ROOT}/db_export/problems.archive.gz"
echo "Wrote ${ROOT}/db_export/problems.archive.gz"
