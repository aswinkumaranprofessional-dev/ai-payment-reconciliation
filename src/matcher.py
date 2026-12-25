"""Deterministic reconciliation matcher.

Pass 1: match on reference, then compare amounts.
Pass 2: for bank rows with no reference, match unmatched ledger rows on
        exact amount and a settlement date one day after the ledger date.
Anything left over becomes an exception with a machine-readable reason.
"""
import csv
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

AMOUNT_TOLERANCE = 0.005


def _read(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["amount"] = float(r["amount"])
        r["date"] = date.fromisoformat(r["date"])
    return rows


def reconcile(ledger, bank):
    """Return (matched, exceptions). Each exception is a dict with a 'reason'."""
    matched, exceptions = [], []
    ledger_by_ref = {r["reference"]: r for r in ledger}
    bank_by_ref = defaultdict(list)
    bank_no_ref = []
    for b in bank:
        if b["reference"]:
            bank_by_ref[b["reference"]].append(b)
        else:
            bank_no_ref.append(b)

    matched_ledger = set()
    for ref, rows in bank_by_ref.items():
        ledger_row = ledger_by_ref.get(ref)
        if ledger_row is None:
            for b in rows:
                exceptions.append({"reason": "missing_in_ledger", "reference": ref, "bank": b})
            continue
        if len(rows) > 1:
            exceptions.append({"reason": "duplicate_in_bank", "reference": ref, "bank": rows[0], "ledger": ledger_row})
            matched_ledger.add(ref)
            continue
        b = rows[0]
        matched_ledger.add(ref)
        if abs(b["amount"] - ledger_row["amount"]) > AMOUNT_TOLERANCE:
            exceptions.append({
                "reason": "amount_mismatch", "reference": ref, "bank": b, "ledger": ledger_row,
                "difference": round(ledger_row["amount"] - b["amount"], 2),
            })
        else:
            matched.append((ledger_row, b))

    # Pass 2: reference-less bank rows against still-unmatched ledger rows.
    unmatched_ledger = [r for r in ledger if r["reference"] not in matched_ledger]
    for b in bank_no_ref:
        candidates = [
            l for l in unmatched_ledger
            if abs(l["amount"] - b["amount"]) <= AMOUNT_TOLERANCE
            and b["date"] - l["date"] == timedelta(days=1)
        ]
        if len(candidates) == 1:
            matched.append((candidates[0], b))
            unmatched_ledger.remove(candidates[0])
        else:
            reason = "ambiguous_fallback_match" if candidates else "missing_in_ledger"
            exceptions.append({"reason": reason, "reference": "", "bank": b})

    for l in unmatched_ledger:
        exceptions.append({"reason": "missing_in_bank", "reference": l["reference"], "ledger": l})

    return matched, exceptions


def main(data_dir=Path("data")):
    ledger = _read(data_dir / "ledger.csv")
    bank = _read(data_dir / "bank.csv")
    matched, exceptions = reconcile(ledger, bank)

    counts = defaultdict(int)
    for e in exceptions:
        counts[e["reason"]] += 1
    print(f"Ledger rows: {len(ledger)}   Bank rows: {len(bank)}")
    print(f"Matched: {len(matched)}   Exceptions: {len(exceptions)}")
    for reason, n in sorted(counts.items()):
        print(f"  {reason}: {n}")

    with open(data_dir / "exceptions.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["reason", "reference", "ledger_amount", "bank_amount", "difference"])
        for e in exceptions:
            writer.writerow([
                e["reason"], e["reference"],
                e.get("ledger", {}).get("amount", ""), e.get("bank", {}).get("amount", ""),
                e.get("difference", ""),
            ])


if __name__ == "__main__":
    main()
