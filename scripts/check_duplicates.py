import csv
import sys
from pathlib import Path

KEY_FIELDS = [
    "brand",
    "program",
    "form",
    "strength",
    "supply_length",
    "pack_quantity",
    "offer_type",
]


def build_package_key(row: dict) -> tuple:
    return tuple((row.get(field) or "").strip() for field in KEY_FIELDS)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/check_duplicates.py <path-to-csv>", file=sys.stderr)
        return 1

    csv_path = Path(sys.argv[1])
    if not csv_path.exists():
        print(f"Error: file not found: {csv_path}", file=sys.stderr)
        return 1

    seen: dict[tuple, list[tuple[int, dict]]] = {}

    with csv_path.open(mode="r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing_cols = [col for col in KEY_FIELDS if col not in (reader.fieldnames or [])]
        if missing_cols:
            print(f"Error: missing required columns: {', '.join(missing_cols)}", file=sys.stderr)
            return 1

        for row_num, row in enumerate(reader, start=2):
            key = build_package_key(row)
            seen.setdefault(key, []).append((row_num, row))

    duplicates = {key: entries for key, entries in seen.items() if len(entries) > 1}

    if duplicates:
        print(f"FAIL: Found {len(duplicates)} duplicate package key(s) in {csv_path}:", file=sys.stderr)
        for key, entries in duplicates.items():
            print(f"\nPackage key: {' | '.join(key)}", file=sys.stderr)
            for row_num, row in entries:
                print(
                    f"  Row {row_num}: brand={row.get('brand')} | program={row.get('program')} | "
                    f"status={row.get('status')} | price_usd={row.get('price_usd')}",
                    file=sys.stderr,
                )
        return 1

    print(f"PASS: No duplicate package keys found in {csv_path}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
