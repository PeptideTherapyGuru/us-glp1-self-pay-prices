# Example: Comparing Manufacturer Self-Pay Packages

## 1. Worked Example — Zepbound Packages (December 10, 2026)

Question: *What manufacturer-listed Zepbound self-pay packages were available on December 10, 2026?*

```python
import pandas as pd

df = pd.read_csv("data/2026-12.csv")
zepbound = df[
    (df["brand"] == "Zepbound") &
    (df["status"] == "listed")
]

print(
    zepbound[
        [
            "strength",
            "form",
            "supply_length",
            "price_usd",
            "offer_type",
            "source_url",
        ]
    ]
)
