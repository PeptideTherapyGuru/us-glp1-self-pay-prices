# Methodology

This dataset documents manufacturer-listed U.S. self-pay prices for GLP-1 medications in dated monthly editions.

- **Full methodology:** [PeptideTherapy.guru Pricing Methodology](https://peptidetherapy.guru/reports/glp-1-prices/#methodology)
- **December 2026 report:** [US GLP-1 Self-Pay Price Report (2026-12)](https://peptidetherapy.guru/reports/glp-1-prices/2026-12/)

## Scope & Baseline (December 2026)

- **Edition:** `2026-12` (checked on official manufacturer pages on December 10, 2026).
- **Coverage:** 29 listed packages across 7 brands (including 4 limited-time offers; Rybelsus, Saxenda, and Victoza are recorded as `not_listed` rather than assigned estimated prices).
- **Provenance:** Every row records `check_date` and `source_url` pointing to the official manufacturer page observed.

## Sources Used

- Official manufacturer pages only (for example, LillyDirect, NovoCare, and manufacturer brand/savings pages).

## Sources Not Used

- Pharmacy discount sites
- Telehealth offers
- Reseller listings

## Excluded Data

- Insurance copays
- Savings cards
- Medicare benefit copays
- NADAC acquisition prices
- Compounded drugs
- Reseller prices
- Incidental costs not included in the manufacturer's quoted price

## Missing Values & Historical Editions

- **Missing prices:** Recorded as `status = not_listed` with a **blank** `price_usd`—never `0` and never estimated.
- **Immutability:** Historical monthly editions (`data/2026-12.csv`, etc.) are not silently overwritten; later editions are added as new files and `data/latest.csv` is updated.
- **Package identity:** A price change only applies to matching package keys (`brand` + `program` + `form` + `strength` + `supply_length` + `pack_quantity` + `offer_type`). Changes in strength, form, quantity, supply length, or offer type are package changes, not price changes.

Educational research only. Not medical advice.
