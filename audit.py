"""Audit contact CSV files without printing personal details."""
import argparse
import csv
import json
import re
import sys


def audit(stream):
    rows = csv.DictReader(stream)
    headers = rows.fieldnames or []
    if len(headers) != len(set(headers)) or not {"name", "email"} <= set(headers):
        raise ValueError("Expected unique column names including name,email")
    seen = {}
    count = bad = 0
    for row in rows:
        count += 1
        issues = []
        if None in row or None in row.values():
            issues.append("wrong column count")
        if not (row.get("name") or "").strip():
            issues.append("missing name")
        email = (row.get("email") or "").strip().casefold()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            issues.append("invalid email format")
        elif email in seen:
            issues.append(f"duplicate of record {seen[email]}")
        else:
            seen[email] = count
        if issues:
            bad += 1
            yield {"record": count, "issues": issues}
    yield {"rows": count, "flagged": bad, "clean": count - bad}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as source:
            for event in audit(source):
                print(json.dumps(event))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    sys.exit(int(bool(event["flagged"])))
