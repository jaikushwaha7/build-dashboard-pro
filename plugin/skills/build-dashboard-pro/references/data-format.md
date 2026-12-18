# Data format

Two CSV files, UTF-8, comma-separated, one header row. Dates are the user's local `YYYY-MM-DD`; amounts are decimals in the receipt currency (no currency sign).

## receipts.csv: one row per purchase

| Column | Meaning |
|---|---|
| `date` | Purchase date |
| `store` | Store name, exactly as in the dashboard's store list |
| `amount` | Amount actually paid, after discounts |
| `ref` | Receipt or order number, or the email thread id |
| `discount` | Total discount on the receipt, `0` if none |

```csv
date,store,amount,ref,discount
2026-01-03,Corner Market,22.11,CM0103,0
```

## items.csv: one row per article line

| Column | Meaning |
|---|---|
| `date`, `store` | Same as the receipt the item belongs to |
| `item` | Item name as printed |
| `qty` | Quantity (pieces, or weight in kg for weighed items) |
| `paid` | What was paid for this line after its share of any discount. **Sums to the receipt's `amount`** |
| `shelf_price` | Line price before discount |
| `category` | One of ~16 categories (may be filled in later) |
| `group` | Product group that merges name variants (may be filled in later) |

```csv
date,store,item,qty,paid,shelf_price,category,group
2026-01-03,Corner Market,CHICKEN BREAST,1,6.49,6.49,Meat & fish,Chicken breast fillet
```

## Checks before building

- For every receipt, `sum(items.paid)` equals `receipts.amount` within 0.01. List every mismatch and fix it before building.
- No duplicate `ref` in `receipts.csv`.
- Every `store` appears in the dashboard's store list with a colour.
