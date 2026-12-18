---
name: build-dashboard-pro
description: Build a self-contained HTML spend dashboard from email receipts (Gmail eBons, order confirmations), down to item level, in a modern event/landing-page style (dark hero, big headline number, chip filters). Use instead of a plain dashboard skill for expense, grocery or receipt analysis.
---

# Build Dashboard Pro: receipts to an item-level spend dashboard

Turns receipts sitting in an inbox into one HTML file: KPIs, monthly spend by store, every purchase over time, spend by category, a price watch for staples, and a searchable product table.

You write the code for each step yourself (Python with pandas is a good default), following the specs in `references/`. If the user has cloned this plugin's GitHub repository, its ready-made parsers and template can be used instead; see *Optional: the repository's scripts* at the end.

**The rule for numbers:** every total, average and monthly sum is computed in code, never in your head, and items must add up to their receipts.

## 1. Scope
- Ask which merchants to include, unless the user already said. Default to the **last 12 months** if no period is given, and state that choice in the dashboard and in your reply.
- Use the user's local time zone for dates: a late-evening UTC timestamp can fall on the next local day.
- Decide the output folder. If the user's computer is connected, save next to their other files.

## 2. Find the receipts (Gmail)
1. Search **per merchant**, with a sender filter and a date window, for example `from:ebon@mailing.rewe.de after:YYYY/MM/DD` or `from:shopifyemail.com subject:"Order" after:YYYY/MM/DD`. Paging can repeat results, so **split long periods into date ranges**.
2. **Exclude non-purchases**: marketing opt-ins, password resets, one-time codes, and "delivery today" notices. They would double-count orders.
3. **Find where the total lives** by checking one email per sender: in the snippet (cheap, e.g. REWE "Einkauf in Höhe von 70,76 €") or only in the body (read the plain text and its `Total` line, e.g. Shopify). Templates change over time; when older snippets stop showing the amount, read those bodies.
4. Write `receipts.csv` **as you go**, in the format in `references/data-format.md`.

## 3. Item lines
Extract item lines into `items.csv` (`references/data-format.md`):
- **Receipt PDFs** (e.g. REWE eBons): download the attachment, extract the text, and parse one row per article line, handling quantity lines, weight lines, deposit (Pfand) and discount lines. Check each receipt's items against its printed total (SUMME) and list every receipt that doesn't match.
- **Order-confirmation emails** (e.g. Shopify): parse item, quantity and price from the plain-text body, and spread any order discount across the items in proportion to price.
- **Other formats**: write rows directly.
- Combine everything into one `receipts.csv` and one `items.csv`, and verify in code that `paid` sums to each receipt's amount.

## 4. Categories and product groups
- Assign each item a `category` (about 16, e.g. vegetables, fruit, dairy, meat & fish, bakery, spices, snacks, drinks, household, Pfand) with ordered keyword rules: the first match wins. Cover German, English and other languages the receipts use.
- Assign a `group` that merges name variants (every chicken-breast SKU → "Chicken breast fillet") so the price watch and product table compare like with like.
- **Always review the result**: print the top items per category and look for misfiles. Typical traps: "HALDI" (turmeric) also matches *Haldiram*; "BEER" matches *HeidelBEERE*. Fix the rules, not the data.
- Keep Pfand as its own category and leave it out of the category charts.

## 5. Build the dashboard
Follow `references/dashboard-spec.md` for the layout, the design tokens and the charts. Inject the data as JSON into one self-contained HTML file. Chart.js 4.5.1 comes from jsDelivr with its SRI hash; say so in the footer.

Captions state the **takeaway** ("Store A baskets are about twice the size of Store B's"), not what the chart is.

## 6. Verify
- Open the page (e.g. Playwright), take a full-page screenshot, click one store chip, screenshot again, and check the console for errors. Look at the screenshots.
- Check that the hero total equals the code-computed total.
- "Per month" divides by the months actually covered, clipped to the period (11 Dec to 10 Dec is 12 months, not 13 calendar buckets).

## 7. Deliver
- Deliver the HTML with `receipts.csv` and `items.csv`. File names use letters, digits and `_` only.
- In the reply: the total per store and the period, 3–4 item-level findings (biggest category, top product, a price change, a cheaper-elsewhere tip), and caveats (loyalty credit not deducted, keyword-based categories, unknown product codes).

## Optional: the repository's scripts
If the user has a local clone of `github.com/jaikushwaha7/build-dashboard-pro`, its `scripts/` folder has tested versions of steps 3–5 (parse_rewe_ebon.py, parse_shopify_order.py, categorize.py, build_dashboard.py) and the HTML template in its assets folder. Use them only from the user's own clone, and tell the user before running them.
