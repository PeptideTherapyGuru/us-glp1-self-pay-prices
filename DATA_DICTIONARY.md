# Data Dictionary

This document defines every column used in the monthly U.S. GLP-1 manufacturer self-pay price CSV files (`data/2026-12.csv`, `data/latest.csv`).

| Field | Meaning | Example / Allowed Values |
| :--- | :--- | :--- |
| `edition` | Monthly dataset edition | `2026-12` |
| `check_date` | Date the official manufacturer page was checked | `2026-12-10` |
| `brand` | Medication brand name | `Zepbound` |
| `manufacturer` | Pharmaceutical manufacturer | `Eli Lilly` |
| `program` | Manufacturer self-pay program name | `LillyDirect` |
| `form` | Dosage format | `vial`, `pen`, `tablet` |
| `strength` | Manufacturer-listed strength | `2.5 mg` |
| `supply_length` | Days supplied, if stated | `28` |
| `pack_quantity` | Number of pens, vials, or tablets, if stated | `4` |
| `price_usd` | Manufacturer-listed self-pay price in USD; **leave blank** when `status` is `not_listed` (never `0` or estimated) | `349` or *(blank)* |
| `offer_type` | Pricing offer classification | `regular`, `conditional`, `limited_time` |
| `offer_end_date` | Expiration date if provided by the manufacturer | `2027-03-31` or *(blank)* |
| `source_url` | Official manufacturer source URL where the entry was checked | `https://...` |
| `status` | Listing status for the edition | `listed`, `not_listed` |
| `notes` | Brief structured clarification only (no medical interpretations) | `Single-dose vials` |

## Package Identity Rule

A unique package inside a monthly edition is defined by:

`brand` + `program` + `form` + `strength` + `supply_length` + `pack_quantity` + `offer_type`

Duplicate rows with the same package key inside a single monthly edition are not allowed.
