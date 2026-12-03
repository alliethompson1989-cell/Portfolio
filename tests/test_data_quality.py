import csv
import importlib.util
from pathlib import Path
import sqlite3
import tempfile
import unittest
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "tickets", ROOT / "projects/ticket-trend-analysis/analyze_tickets.py"
)
tickets = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tickets)


class TicketValidation(unittest.TestCase):
    def load(self, rows):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "tickets.csv"
            with source.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(["id", "opened_date", "status", "severity", "product_area", "symptom"])
                writer.writerows(rows)
            return tickets.load_tickets(source)

    def test_duplicate_after_normalization(self):
        row = ["T1", "2026-10-01", "Open", "High", "API", "Timeout"]
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.load([row, [" T1 ", *row[1:]]])

    def test_invalid_resolved_date(self):
        with self.assertRaisesRegex(ValueError, "Invalid opened_date"):
            self.load([["T1", "invalid", "Resolved", "High", "API", "Timeout"]])

    def test_blank_symptom(self):
        with self.assertRaises(ValueError):
            self.load([["T1", "2026-10-01", "Open", "High", "API", "   "]])

    def test_custom_threshold_in_report(self):
        rows = self.load([["T1", "2026-10-01", "Open", "High", "API", "Timeout"]])
        report = tickets.render(tickets.summarize(rows, date(2026, 10, 31), 7))
        self.assertIn("at least 7 days", report)


class SQLValidation(unittest.TestCase):
    def test_blank_references_and_null_status(self):
        with sqlite3.connect(":memory:") as db:
            db.executescript("""
                CREATE TABLE providers(provider_id INTEGER);
                CREATE TABLE appointments(appointment_id INTEGER, provider_id INTEGER,
                    external_reference TEXT, appointment_status TEXT);
                CREATE TABLE external_events(external_reference TEXT, event_status TEXT);
                INSERT INTO providers VALUES (1);
                INSERT INTO appointments VALUES
                    (1, 1, '', 'scheduled'), (2, 1, '', 'scheduled'),
                    (3, 1, 'A', 'scheduled'), (4, 1, 'A', 'scheduled');
                INSERT INTO external_events VALUES ('A', NULL);
            """)
            sql = (ROOT / "projects/sql-validation/checks.sql").read_text()
            queries = [query.strip() for query in sql.split(";") if query.strip()]
            self.assertEqual(db.execute(queries[1]).fetchall(), [("A", 2)])
            self.assertEqual({row[0] for row in db.execute(queries[2])}, {3, 4})
            self.assertEqual({row[0] for row in db.execute(queries[3])}, {1, 2})
