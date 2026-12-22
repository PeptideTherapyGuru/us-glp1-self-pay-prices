import csv
import sys
from datetime import datetime
from pathlib import Path

REQUIRED_COLUMNS = [
    "edition",
    "check_date",
    "brand",
    "manufacturer",
    "program",
    "form",
    "strength",
    "supply_length",
    "pack_quantity",
    "price_usd",
    "offer_type",
    "offer_end_date",
    "source_url",
    "status",
    "notes",
]

KEY_FIELDS = [
    "brand",
    "program",
    "form",
    "strength",
    "supply_length",
    "pack_quantity",
    "offer_type",
]

VALID_OFFER_TYPES = {"regular", "conditional", "limited_time"}
VALID_STATUSES = {"listed", "not_listed"}
EXPECTED_LISTED_BY_FILE = {"2026-12.csv": 29}


def is_valid_date(value: str) -> bool:
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate_data.py <path-to-csv>", file=sys.stderr)
        return 1

    csv_path = Path(sys.argv[1])
    if not csv_path.exists():
        print(f"Error: file not found: {csv_path}", file=sys.stderr)
        return 1

    errors: list[str] = []
    seen_keys: dict[tuple, int] = {}
    listed_count = 0

    with csv_path.open(mode="r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames or []
        missing_cols = [col for col in REQUIRED_COLUMNS if col not in fieldnames]
        if missing_cols:
            print(f"FAIL: Missing required columns: {', '.join(missing_cols)}", file=sys.stderr)
            return 1

        for row_num, row in enumerate(reader, start=2):
            brand = (row.get("brand") or "").strip()
            manufacturer = (row.get("manufacturer") or "").strip()
            check_date = (row.get("check_date") or "").strip()
            status = (row.get("status") or "").strip()
            price_raw = (row.get("price_usd") or "").strip()
            offer_type = (row.get("offer_type") or "").strip()
            offer_end_date = (row.get("offer_end_date") or "").strip()
            source_url = (row.get("source_url") or "").strip()

            if not brand:
                errors.append(f"Row {row_num}: brand is blank.")
            if not manufacturer:
                errors.append(f"Row {row_num}: manufacturer is blank.")
            if not is_valid_date(check_date):
                errors.append(f"Row {row_num}: invalid check_date '{check_date}' (expected YYYY-MM-DD).")
            if not source_url:
                errors.append(f"Row {row_num}: source_url is blank.")
            if status not in VALID_STATUSES:
                errors.append(f"Row {row_num}: invalid status '{status}'.")

            if status == "listed":
                listed_count += 1
                if price_raw == "":
                    errors.append(f"Row {row_num}: listed row is missing price_usd.")
                else:
                    try:
                        price = float(price_raw)
                        if price < 0:
                            errors.append(f"Row {row_num}: price_usd must be >= 0 (got {price_raw}).")
                    except ValueError:
                        errors.append(f"Row {row_num}: price_usd is not numeric ('{price_raw}').")
                if offer_type not in VALID_OFFER_TYPES:
                    errors.append(f"Row {row_num}: invalid offer_type '{offer_type}'.")
            elif status == "not_listed":
                if price_raw != "":
                    errors.append(
                        f"Row {row_num}: not_listed row must have blank price_usd (got '{price_raw}')."
                    )

            if offer_end_date and not is_valid_date(offer_end_date):
                errors.append(
                    f"Row {row_num}: invalid offer_end_date '{offer_end_date}' (expected YYYY-MM-DD)."
                )

            key = tuple((row.get(field) or "").strip() for field in KEY_FIELDS)
            if key in seen_keys:
                errors.append(
                    f"Row {row_num}: duplicate package key (first seen on row {seen_keys[key]}): {' | '.join(key)}"
                )
            else:
                seen_keys[key] = row_num

    expected_count = EXPECTED_LISTED_BY_FILE.get(csv_path.name)
    if expected_count is not None and listed_count != expected_count:
        errors.append(f"Expected {expected_count} listed packages in {csv_path.name}, found {listed_count}.")

    if errors:
        print(f"FAIL: Validation found {len(errors)} issue(s) in {csv_path}:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("✓ Required columns present")
    print("✓ Dates valid")
    print("✓ No duplicate packages")
    print("✓ Listed prices valid")
    print("✓ Missing prices not encoded as $0")
    print("✓ Source URLs present")
    print(f"✓ {listed_count} listed packages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
