"""Read-only IAM audit and HR reconciliation using fictional records."""
import argparse
import json
from collections import Counter
from datetime import date

ROLES = {"Support": {"helpdesk"}, "Finance": {"finance-read"}, "IT": {"it-support"}}

def index(records):
    result = {}
    for record in records:
        key = record["id"].strip()
        if not key or key in result:
            raise ValueError("Missing or duplicate employee ID: " + key)
        result[key] = record
    return result

def audit(directory, as_of, max_idle=90):
    index(directory)
    names = Counter(r["username"].casefold() for r in directory)
    findings = []
    for r in directory:
        groups = set(r["groups"])
        permitted = ROLES.get(r["department"], set())
        flags = []
        if r["enabled"] and (as_of - date.fromisoformat(r["last_signin"])).days > max_idle:
            flags.append("inactive_enabled_account")
        if groups - permitted:
            flags.append("review_excess_groups")
        if names[r["username"].casefold()] > 1:
            flags.append("duplicate_username")
        if r["enabled"] and not r["mfa_registered"]:
            flags.append("mfa_registration_missing")
        if flags:
            findings.append({"id": r["id"], "flags": flags,
                             "unexpected_groups": sorted(groups - permitted)})
    return findings

def reconcile(hr, directory):
    employees, accounts = index(hr), index(directory)
    actions = []
    for key in sorted(employees.keys() | accounts.keys()):
        h, a = employees.get(key), accounts.get(key)
        if h is None:
            action = "review_orphan_account"
        elif h["status"] not in {"active", "terminated"}:
            raise ValueError("Unknown HR status: " + h["status"])
        elif h["status"] == "terminated":
            if not a or not a["enabled"]:
                continue
            action = "review_disable_account"
        elif a is None:
            action = "review_create_account"
        elif not a["enabled"]:
            action = "review_reactivate_account"
        elif h["department"] != a["department"] or set(a["groups"]) != ROLES.get(h["department"], set()):
            action = "review_role_alignment"
        else:
            continue
        actions.append({"id": key, "action": action})
    return actions

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["audit", "reconcile"])
    parser.add_argument("--input", default="sample.json")
    parser.add_argument("--as-of", type=date.fromisoformat, default=date(2026, 12, 15))
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as source:
        data = json.load(source)
    result = audit(data["directory"], args.as_of) if args.mode == "audit" else reconcile(data["hr"], data["directory"])
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
