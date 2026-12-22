import csv
import sys
from datetime import datetime

REQUIRED_COLUMNS = [
    "edition",
    "brand",
    "maker",
    "status",
    "program",
    "form",
    "strength",
    "supply_days",
    "pack_quantity",
    "offer_type",
    "price_usd",
    "per",
    "valid_through",
    "conditions",
    "source_url",
    "checked_date",
    "ledger_id",
]

ALLOWED_STATUS = {"listed", "not listed"}

ALLOWED_OFFER_TYPES = {
    "regular",
    "conditional",
    "temporary",
    "introductory",
    "",
}


def fail(message):
    print(f"FAIL: {message}")
    sys.exit(1)


def main():
    if len(sys.argv) != 2:
        fail("Usage: python scripts/validate_data.py <csv-file>")

    path = sys.argv[1]

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            fail("CSV has no header row.")

        missing = [
            column
            for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing:
            fail(
                "Missing required columns: "
                + ", ".join(missing)
            )

        rows = list(reader)

    if not rows:
        fail("CSV contains no data rows.")

    errors = []

    for row_num, row in enumerate(rows, start=2):
        brand = (row["brand"] or "").strip()
        status = (row["status"] or "").strip().lower()
        offer_type = (row["offer_type"] or "").strip().lower()
        price = (row["price_usd"] or "").strip()
        source_url = (row["source_url"] or "").strip()
        checked_date = (row["checked_date"] or "").strip()
        ledger_id = (row["ledger_id"] or "").strip()

        if not brand:
            errors.append(
                f"Row {row_num}: brand is blank"
            )

        if status not in ALLOWED_STATUS:
            errors.append(
                f"Row {row_num}: invalid status "
                f"'{row['status']}'"
            )

        if offer_type not in ALLOWED_OFFER_TYPES:
            errors.append(
                f"Row {row_num}: invalid offer_type "
                f"'{row['offer_type']}'"
            )

        if status == "listed":
            if not price:
                errors.append(
                    f"Row {row_num}: listed package "
                    "has blank price_usd"
                )
            else:
                try:
                    if float(price) < 0:
                        errors.append(
                            f"Row {row_num}: "
                            "price_usd cannot be negative"
                        )
                except ValueError:
                    errors.append(
                        f"Row {row_num}: price_usd "
                        f"'{price}' is not numeric"
                    )

        elif status == "not listed":
            if price:
                errors.append(
                    f"Row {row_num}: not-listed row "
                    "should have blank price_usd"
                )

        if not source_url:
            errors.append(
                f"Row {row_num}: source_url is blank"
            )

        if checked_date:
            try:
                datetime.strptime(
                    checked_date,
                    "%Y-%m-%d"
                )
            except ValueError:
                errors.append(
                    f"Row {row_num}: checked_date "
                    "must use YYYY-MM-DD"
                )
        else:
            errors.append(
                f"Row {row_num}: checked_date is blank"
            )

        if not ledger_id:
            errors.append(
                f"Row {row_num}: ledger_id is blank"
            )

    if errors:
        print("FAIL: Data validation errors found:")

        for error in errors:
            print(f"  - {error}")

        sys.exit(1)

    print(f"PASS: {path}")
    print(f"  Rows checked: {len(rows)}")
    print("  Required columns present")
    print("  Status values valid")
    print("  Listed prices numeric")
    print("  Not-listed prices blank")
    print("  Source URLs present")
    print("  Checked dates valid")
    print("  Ledger IDs present")


if __name__ == "__main__":
    main()
