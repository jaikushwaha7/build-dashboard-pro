<p align="center"><img src="assets/icon.png" width="128" alt="Build Dashboard Pro icon"></p>

# build-dashboard-pro: a Claude skill that turns receipts into a spend dashboard

A Claude skill that turns email receipts (REWE eBons, Shopify order confirmations and others) into a **single-file HTML dashboard**:
- **Overview**: KPIs, monthly spend by store, and every purchase plotted over time.
- **Items**: spend by category, a price watch for staples, and a searchable, sortable product table.

![Demo dashboard built from synthetic data](examples/screenshot.png)

Open [`examples/demo_dashboard.html`](examples/demo_dashboard.html) in a browser to try it live (download the file first).

## Benefits

| Benefit | Why it matters |
|---|---|
| **Spending insight from email you already have** | No bank export needed: receipts and order confirmations become a year of spend data. |
| **Down to item level** | See spend by category and watch staple prices over time, not just totals per shop. |
| **Numbers you can trust** | Parsers check item lines against each receipt total, and the builder checks items add up to receipts. |
| **Looks presentation-ready** | Dark hero with a headline number, chip filters and consistent store colours across every chart. |
| **Private by default** | Everything runs locally; the repository ships only synthetic demo data. |
| **Works without Claude** | The parsers and builder are plain Python scripts you can run yourself. |

## Install as a plugin

### Claude (claude.ai and desktop app)
1. Download [`build-dashboard-pro.plugin`](https://github.com/jaikushwaha7/build-dashboard-pro/raw/main/dist/build-dashboard-pro.plugin) or the skill alone, [`build-dashboard-pro.skill`](https://github.com/jaikushwaha7/build-dashboard-pro/raw/main/dist/build-dashboard-pro.skill).
2. Open **claude.ai/plugins**, select **Add › Upload plugin**, and choose the file.
3. Turn it on. Use it from **+ › Plugins**, the `/` menu, or just ask in plain language.

On Team and Enterprise plans, uploading depends on your organization's settings; an owner can make it available to everyone under **Organization settings › Library**.

### Claude Code
```
/plugin install build-dashboard-pro --marketplace jaikushwaha7/build-dashboard-pro
```
On older versions: `/plugin marketplace add jaikushwaha7/build-dashboard-pro`, then `/plugin install build-dashboard-pro@build-dashboard-pro`.

## Download

**[⬇ Download build-dashboard-pro.skill](https://github.com/jaikushwaha7/build-dashboard-pro/raw/main/dist/build-dashboard-pro.skill)** (a zip file, about 0.5 MB), or clone the repo; the skill folder is the repo itself.

## Install

- **Claude apps (claude.ai / desktop)**: add `build-dashboard-pro.skill` as a custom skill in Claude's Skills settings, if your plan or organization allows custom skills.
- **Claude Code**: unzip it into your skills folder:
  ```bash
  unzip build-dashboard-pro.skill -d ~/.claude/skills/
  ```

Then ask Claude something like:
> Search my Gmail for REWE and <shop> receipts from the last 12 months and build an item-level spend dashboard.

## Use the scripts without Claude

```bash
# 1. REWE eBon PDFs to item lines (needs poppler's pdftotext)
python scripts/parse_rewe_ebon.py pdfs/ --items rewe_items.csv --receipts rewe_receipts.csv

# 2. Shopify order emails (plain-text bodies saved as YYYY-MM-DD_<order>.txt) to item lines
python scripts/parse_shopify_order.py bodies/ --store "My Shop" --items shop_items.csv --receipts shop_receipts.csv

# 3. Merge the CSVs, copy assets/config.example.json, then build
python scripts/build_dashboard.py --receipts receipts.csv --items items.csv --config config.json --out Spend_Dashboard.html
```

Try the demo:
```bash
python scripts/build_dashboard.py --receipts examples/receipts.csv --items examples/items.csv \
  --config examples/config.json --out demo.html
```

## Notes

- **Requirements**: Python 3.9+, with no third-party packages for the scripts. `pdftotext` is needed for REWE PDFs only.
- **Internet**: the dashboard loads Chart.js 4.5.1 from jsDelivr, with an SRI hash, so it needs internet access the first time it opens.
- **Categories** come from keyword rules (German, English and Indian grocery names) in `scripts/categorize.py`. Extend them for your shops.
- **Privacy**: everything runs locally. The repo contains only synthetic example data.

## License
MIT

## What changed in v2.1.0

- Kept everything already in the repository
- Added an instructions-only plugin in plugin/ (the Claude directory doesn't accept bundled scripts from publishers that aren't Verified), with data-format and dashboard specs so Claude can build without the scripts
- The full skill with scripts remains downloadable as dist/build-dashboard-pro.skill
- Plugin manifest, marketplace file, icon, documentation and tests added; version 2.1.0

Full test results: [TEST_REPORT.md](TEST_REPORT.md) · Documentation page: [docs/documentation.html](docs/documentation.html)
