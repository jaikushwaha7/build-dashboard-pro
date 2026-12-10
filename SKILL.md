---
name: build-dashboard-pro
description: Build a self-contained HTML spend dashboard from email receipts (Gmail eBons, order confirmations), down to item level, in a modern event/landing-page style (dark hero, big headline number, chip filters). Use instead of a plain dashboard skill for expense, grocery or receipt analysis.
---

# Build Dashboard Pro: receipts to an item-level spend dashboard

This skill turns receipts sitting in an inbox into a single HTML file that works offline once loaded (it fetches the Chart.js library from a CDN). The dashboard has KPIs, monthly trends, a split by store, spend by category, a price watch, and a searchable product table. Everything is in this folder:

| Path | What it is |
|---|---|
| `assets/dashboard_template.html` | The dashboard. It is filled with `__CONFIG__`, `__DATA__` and `__ITEMS__`. Do not hand-edit data into it. |
| `assets/config.example.json` | Title, period, stores and their colours, captions, a third insight card, and the price-watch items |
| `scripts/build_dashboard.py` | Builds the HTML from `receipts.csv`, `items.csv` and `config.json`, and checks that the items add up to the receipts |
| `scripts/parse_rewe_ebon.py` | Turns REWE eBon PDFs into item lines, with a sum check against SUMME |
| `scripts/parse_shopify_order.py` | Turns Shopify order-confirmation emails (plain text) into item lines, spreading any discount across the items |
| `scripts/categorize.py` | Keyword rules (German, English and Indian grocery names) that assign each item to one of about 16 categories |
| `scripts/families.py` | Groups name variants together, e.g. every chicken-breast SKU becomes "Chicken breast fillet" |
| `examples/` | A demo with made-up data and a screenshot |

## Workflow

### 1. Scope
- Ask which merchants to include, unless the user already said. Default to the **last 12 months** if no period is given, and state that choice in the dashboard eyebrow and in your reply.
- Work out the output folder. If the user's computer is connected, save the files next to their other files.

### 2. Find the receipts (Gmail)
1. Search **per merchant**, with a sender filter and a date window, for example:
   - `from:ebon@mailing.rewe.de after:YYYY/MM/DD`
   - `from:shopifyemail.com subject:"Order" after:YYYY/MM/DD`
   - Use `THREAD_VIEW_IDS_ONLY`. Previews do not include snippets, and `pageToken` paging can return the same page again, so **split long periods into date ranges**.
2. **Exclude non-purchases**: marketing opt-ins, password resets, one-time codes, and "delivery today" notices. These would double-count orders.
3. **Find where the total lives** by checking one email per sender:
   - In the snippet: use `get_thread` with `messageFormat: MINIMAL` (cheap). Example, REWE: "Einkauf in Höhe von 70,76 €".
   - Only in the body: use `get_message` (PLAIN_TEXT) and read the `Total` line (Shopify).
   - Templates change over time. When older snippets stop showing the amount, read the body for those emails only.
4. Write `receipts.csv` (`date,store,amount,ref,discount`) **as you go**. Use the user's local date.

### 3. Item lines
- **REWE**: download each `REWE-ebon.pdf` with `download_gmail_attachment` (`messageId` + `attachmentIndex: 0` is enough). Put the PDFs in one folder, then run:
  `python scripts/parse_rewe_ebon.py pdfs/ --items rewe_items.csv --receipts rewe_receipts.csv`
  The script checks each receipt's items against SUMME, and the run must report `mismatches: none`. Investigate any line it prints as `UNPARSED`. These are usually a new kind of discount line, which needs adding to the discount regex.
- **Shopify stores**: save each plain-text body as `YYYY-MM-DD_<order>.txt`, then run:
  `python scripts/parse_shopify_order.py bodies/ --store "Shop" --items shop_items.csv --receipts shop_receipts.csv`
- **Other formats**: write rows straight into `items.csv` (`date,store,item,qty,paid,shelf_price[,category,group]`). The `paid` values must add up to each receipt's amount. Check this in code; never do the totals in your head.
- Combine all the CSVs into one `receipts.csv` and one `items.csv`.

### 4. Categories and product groups
- `build_dashboard.py` fills in `category` and `group` automatically when those columns are empty.
- **Always review the result.** Print the top items in each category and look for misfiles. Typical traps:
  - "HALDI" (turmeric) also matches every *Haldiram* product.
  - "BEER" matches *HeidelBEERE* (blueberries).
  - Snacks matching spice rules.
  Fix the rules, not the data. Rule order matters: the first matching rule wins.
- Bottle deposits (Pfand) are kept as their own category and left out of the category charts.

### 5. Config and build
1. Copy `assets/config.example.json` and set:
   - `start` and `end`
   - `stores` (name, short label, colour)
   - the captions, written as **takeaways** ("X baskets are about twice the size of Y"), not as descriptions of the chart
   - `insight3`, with a finding you computed, e.g. "Coriander is half price at store A"
   - `price_watch`: 4 staples bought often, given as `[exact item name, label, store]`
2. Build:
   `python scripts/build_dashboard.py --receipts receipts.csv --items items.csv --config config.json --out Spend_Dashboard.html`
   Fix every `WARNING items do not match receipts` before you deliver.

### 6. Verify
- Take a Playwright screenshot of the full page. Click one store chip and screenshot again, and check the console for errors.
  - If `cdn.jsdelivr.net` is blocked in the sandbox, run `npm pack chart.js@4.5.1` and serve `package/dist/chart.umd.js` through `page.route('**/chart.js@4.5.1', …)`.
  - Remove the `integrity` attribute **in a test copy only**. The npm build's hash differs from the CDN's, so the delivered file keeps its SRI.
- Check that the hero total equals the pandas total.
- "Per month" divides by the months actually covered (the template clips the range to `start`/`end`). For example, 11 Dec to 10 Dec is 12 months, not 13 calendar buckets.

### 7. Deliver
- Deliver the HTML together with `receipts.csv` and `items.csv`. Use file names made only of letters, digits and `_`.
- In the reply, give:
  - the total for each store and the period covered
  - 3–4 item-level findings: the biggest category, the top product, a price change, and a cheaper-elsewhere tip
  - any caveats, such as loyalty credit not deducted, keyword-based categories, or unknown product codes

## Design notes (event / landing-page theme)
The template has these defaults:
- **Dark base**: `#0b0b12`, with panels in `#14141f` and a `#262638` border.
- **Hero**: radial glows in the store colours plus a violet accent, a faint grid overlay, and an eyebrow pill with a green dot.
- **Headline**: a sentence with the key number in gradient text.
- **Filters**: a sticky bar of pill chips.
- **Colours**: one fixed colour per store everywhere it appears. When a filter excludes a store, the template hides its series instead of removing it, so the colours stay stable.

If the user points to a reference page that can't be fetched, say so in one line and use these defaults.
