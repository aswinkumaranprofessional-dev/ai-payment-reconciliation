"""Generate a synthetic ledger and bank settlement file with known, injected faults.

All data is fabricated. Each fault type is recorded in the ground-truth column so
the matcher's output can be checked against it.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
N = 500
FAULT_RATES = {
    "amount_mismatch": 0.03,   # bank settled a different amount (e.g. fee deducted)
    "missing_in_bank": 0.02,   # ledger entry with no settlement
    "missing_in_ledger": 0.02, # settlement with no ledger entry
    "duplicate_in_bank": 0.01, # bank settled the same reference twice
    "reference_dropped": 0.03, # bank record lost its reference (fallback match possible)
}


def main(out_dir: Path = Path("data")) -> None:
    rng = random.Random(SEED)
    out_dir.mkdir(exist_ok=True)
    start = date(2026, 1, 1)
    ledger, bank = [], []

    for i in range(N):
        ref = f"TXN{i:06d}"
        amount = round(rng.uniform(50, 5000), 2)
        txn_date = start + timedelta(days=rng.randint(0, 27))
        settle_date = txn_date + timedelta(days=1)
        fault = "none"
        roll = rng.random()
        cumulative = 0.0
        for name, rate in FAULT_RATES.items():
            cumulative += rate
            if roll < cumulative:
                fault = name
                break

        ledger_row = {"reference": ref, "amount": amount, "date": txn_date.isoformat(), "truth": fault}
        bank_row = {"reference": ref, "amount": amount, "date": settle_date.isoformat(), "truth": fault}

        if fault == "amount_mismatch":
            bank_row["amount"] = round(amount - round(rng.uniform(1, 25), 2), 2)
        if fault == "reference_dropped":
            bank_row["reference"] = ""

        if fault != "missing_in_ledger":
            ledger.append(ledger_row)
        if fault != "missing_in_bank":
            bank.append(bank_row)
        if fault == "duplicate_in_bank":
            bank.append(dict(bank_row))

    for name, rows in (("ledger.csv", ledger), ("bank.csv", bank)):
        with open(out_dir / name, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["reference", "amount", "date", "truth"])
            writer.writeheader()
            writer.writerows(rows)
    print(f"Wrote {len(ledger)} ledger rows and {len(bank)} bank rows to {out_dir}/")


if __name__ == "__main__":
    main()
