import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from matcher import reconcile  # noqa: E402


def row(ref, amount, d):
    return {"reference": ref, "amount": amount, "date": d}


class MatcherTests(unittest.TestCase):
    def test_clean_match(self):
        m, e = reconcile([row("A", 100.0, date(2026, 1, 1))], [row("A", 100.0, date(2026, 1, 2))])
        self.assertEqual((len(m), len(e)), (1, 0))

    def test_amount_mismatch_reports_difference(self):
        m, e = reconcile([row("A", 100.0, date(2026, 1, 1))], [row("A", 97.5, date(2026, 1, 2))])
        self.assertEqual(e[0]["reason"], "amount_mismatch")
        self.assertEqual(e[0]["difference"], 2.5)

    def test_missing_in_bank(self):
        _, e = reconcile([row("A", 100.0, date(2026, 1, 1))], [])
        self.assertEqual(e[0]["reason"], "missing_in_bank")

    def test_missing_in_ledger(self):
        _, e = reconcile([], [row("A", 100.0, date(2026, 1, 2))])
        self.assertEqual(e[0]["reason"], "missing_in_ledger")

    def test_duplicate_in_bank(self):
        b = row("A", 100.0, date(2026, 1, 2))
        _, e = reconcile([row("A", 100.0, date(2026, 1, 1))], [b, dict(b)])
        self.assertEqual(e[0]["reason"], "duplicate_in_bank")

    def test_fallback_match_without_reference(self):
        m, e = reconcile([row("A", 100.0, date(2026, 1, 1))], [row("", 100.0, date(2026, 1, 2))])
        self.assertEqual((len(m), len(e)), (1, 0))

    def test_fallback_is_ambiguous_when_two_candidates(self):
        ledger = [row("A", 100.0, date(2026, 1, 1)), row("B", 100.0, date(2026, 1, 1))]
        _, e = reconcile(ledger, [row("", 100.0, date(2026, 1, 2))])
        reasons = {x["reason"] for x in e}
        self.assertIn("ambiguous_fallback_match", reasons)


if __name__ == "__main__":
    unittest.main()
