import csv
import sys
from collections import defaultdict


KEY_COLUMNS = [
    "brand",
    "program",
    "form",
    "strength",
    "supply_days",
    "pack_quantity",
    "offer_type",
]


def normalize(value):
    return (value or "").strip().lower()


def fail(message):
    print(f"FAIL: {message}")
    sys.exit(1)


def main():
    if len(sys.argv) != 2:
        fail(
            "Usage: python "
            "scripts/check_duplicates.py <csv-file>"
        )

    path = sys.argv[1]

    with open(
        path,
        newline="",
        encoding="utf-8-sig"
    ) as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            fail("CSV has no header row.")

        missing = [
            column
            for column in KEY_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing:
            fail(
                "Missing required columns: "
                + ", ".join(missing)
            )

        rows = list(reader)

    groups = defaultdict(list)

    for row_num, row in enumerate(
        rows,
        start=2
    ):
        key = tuple(
            normalize(row[column])
            for column in KEY_COLUMNS
        )

        groups[key].append(
            (row_num, row)
        )

    duplicates = {
        key: items
        for key, items in groups.items()
        if len(items) > 1
    }

    if duplicates:
        print(
            f"FAIL: Found "
            f"{len(duplicates)} duplicate "
            f"package key(s) in {path}:"
        )

        for key, items in duplicates.items():
            print("\nPackage key:")

            for column, value in zip(
                KEY_COLUMNS,
                key
            ):
                print(
                    f"  {column}: "
                    f"{value or '(blank)'}"
                )

            for row_num, row in items:
                print(
                    f"  Row {row_num}: "
                    f"brand={row['brand']} | "
                    f"price_usd={row['price_usd']} | "
                    f"ledger_id={row['ledger_id']}"
                )

        sys.exit(1)

    print(
        f"PASS: No duplicate package keys "
        f"found in {path}"
    )

    print(
        f"  Rows checked: {len(rows)}"
    )

    print(
        "  Package key: "
        + " + ".join(KEY_COLUMNS)
    )


if __name__ == "__main__":
    main()
