"""Insert or update every extra_problems spec in MongoDB (matched by title; ids are kept).

Usage (from backend/): python3 scripts/seed_extra_problems.py [--dry-run] [--module batch_00_pilot ...]
"""
import os
import sys
import uuid
from datetime import datetime, timezone

BACKEND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BACKEND)
os.chdir(BACKEND)

from dotenv import load_dotenv  # noqa: E402
from pymongo import MongoClient  # noqa: E402

import extra_problems  # noqa: E402
import language_contracts  # noqa: E402
from test_case_validation import validate_no_duplicates_within_problem  # noqa: E402

load_dotenv(os.path.join(BACKEND, ".env"))


def main():
    dry = "--dry-run" in sys.argv
    modules = [a for a in sys.argv[1:] if a.startswith("batch_")]
    if modules:
        import importlib
        extra_problems._LOADED = True
        for m in modules:
            importlib.import_module(f"extra_problems.{m}")
    db = MongoClient(os.environ.get("MONGO_URL", "mongodb://localhost:27017"))[os.environ.get("DB_NAME", "ifelse_db")]
    any_doc = db.problems.find_one({}, {"created_by": 1}) or {}
    added = updated = 0
    for title, spec in extra_problems.load_all().items():
        cases = extra_problems.build_test_cases(spec)
        ok, dups = validate_no_duplicates_within_problem(cases)
        if not ok:
            raise SystemExit(f"{title}: duplicate test cases {dups}")
        doc = {
            "title": title,
            "description": extra_problems.full_description(spec),
            "difficulty": spec["difficulty"],
            "tags": spec["tags"],
            "companies": spec["companies"],
            "test_cases": cases,
            "hints": spec["hints"],
            "solution": "",
        }
        for lang in language_contracts.contract_languages():
            s = language_contracts.starter(lang, title)
            if s:
                doc[f"starter_code_{lang}"] = s
        existing = db.problems.find_one({"title": title}, {"id": 1})
        if dry:
            print(("update " if existing else "add    ") + title, len(cases), "cases")
            continue
        if existing:
            db.problems.update_one({"title": title}, {"$set": doc})
            updated += 1
        else:
            doc.update({
                "id": str(uuid.uuid4()),
                "acceptance_rate": 0.0,
                "total_submissions": 0,
                "accepted_submissions": 0,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "created_by": any_doc.get("created_by", "system"),
            })
            db.problems.insert_one(doc)
            added += 1
    print(f"added {added}, updated {updated}, total problems {db.problems.count_documents({})}")


if __name__ == "__main__":
    main()
