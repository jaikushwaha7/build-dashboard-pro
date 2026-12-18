# Dashboard specification

One self-contained HTML file: inline CSS and JavaScript, data embedded as JSON, and Chart.js 4.5.1 loaded from `https://cdn.jsdelivr.net/npm/chart.js@4.5.1` with its SRI `integrity` attribute. No other network requests.

## Settings (decide them first)

- `title`, `start`, `end` (the period, clipped to the data)
- `eyebrow`: source and period, e.g. "From email receipts · 1 Jan – 10 Dec 2026"
- Headline as a sentence around the total, e.g. "Your grocery year: **€3,949** at two stores"
- `stores`: name, short label and **one fixed colour each** (e.g. coral `#ff5a5f`, saffron `#ffb347`), used the same way in chips, charts, tags and bars
- Captions that state takeaways, one insight card with a finding you computed, and 4 price-watch staples bought often: `[exact item name, label, store]`

## Design tokens

| Token | Value |
|---|---|
| Background | `#0b0b12` |
| Panel / raised panel | `#14141f` / `#1b1b29` |
| Border | `#262638`, 1px, 18px radius, no drop shadows |
| Text / muted | `#f4f4f8` / `#9a9ab0` |
| Accent | violet `#8b7bff` |

- **Hero** instead of a title bar: radial-gradient glows in the store colours plus the violet accent, a faint 44px grid overlay that fades out, bottom corners rounded to 32px.
- **Eyebrow pill** with a green glowing dot.
- **Headline** with the key number in gradient text, sized `clamp(34px, 5.4vw, 64px)`, weight 800, letter-spacing −0.03em.
- **Three hero stats**: trips, average per month, average per week (large tabular numbers, small uppercase labels).
- Number formatting in the user's locale (e.g. `de-DE` → €3.948,66).

## Overview tab

1. **Sticky filter bar**: one pill chip per store (active chip inverted to white on dark) plus from/to month selects.
2. **Four KPI cards**: total; number of purchases; average basket (with each store's average in the subline); largest single purchase (store and date).
3. **Stacked monthly bar** by store (rounded bars), tooltip footer with the month total.
4. **Share bars per store**: amount, %, count, average basket, discounts.
5. **Scatter**: one dot per purchase over time, y = basket size.
6. **Cumulative area line** per store.

## Items tab

1. Item KPIs: item lines, distinct products, source note.
2. Insight cards: biggest category, top product by spend, and the computed insight.
3. **Spend by category** (horizontal bar, Pfand excluded) and **category by month** (stacked).
4. **Price watch**: the 4 staples' unit price over time.
5. **Product table**: searchable and sortable by spend, quantity, average price, store.

## Behaviour

- When a filter excludes a store, set `dataset.hidden = true` instead of removing the series, so colours stay stable; fade excluded share bars to 35% opacity.
- "Per month" and "per week" divide by the period actually covered.
- The footer names every source and its caveats (loyalty credit not deducted, order date vs delivery date, keyword-based categories) and says that Chart.js is loaded from jsDelivr.
