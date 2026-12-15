import unittest
import json
from pathlib import Path
from datetime import date
from identity_lab import audit, reconcile, index

class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("sample.json").read_text())

    def test_audit(self):
        findings = {r["id"]: r["flags"] for r in audit(self.data["directory"], date(2026,12,15))}
        self.assertIn("inactive_enabled_account", findings["E02"])
        self.assertIn("review_excess_groups", findings["E02"])
        self.assertIn("mfa_registration_missing", findings["E02"])
        self.assertIn("duplicate_username", findings["E01"])

    def test_reconciliation(self):
        actions = {r["id"]: r["action"] for r in reconcile(self.data["hr"], self.data["directory"])}
        self.assertEqual(actions, {"E02":"review_disable_account","E03":"review_role_alignment","E04":"review_create_account","E05":"review_orphan_account"})

    def test_duplicate_ids_rejected(self):
        with self.assertRaises(ValueError):
            index([{"id":"E01"},{"id":"E01"}])

    def test_no_changes_needed(self):
        self.assertEqual(reconcile(self.data["hr"][:1], self.data["directory"][:1]), [])

    def test_terminated_disabled(self):
        account = dict(self.data["directory"][1], enabled=False)
        self.assertEqual(reconcile(self.data["hr"][1:2], [account]), [])

if __name__ == "__main__":
    unittest.main()
