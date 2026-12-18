# Build Dashboard Pro

Striking HTML dashboards from Gmail receipts, with an event-page look and verified totals.

Version 2.1.0 · MIT · https://github.com/jaikushwaha7/build-dashboard-pro

## What it does

Turns receipts sitting in your inbox (REWE eBons, Shopify order confirmations and others) into a single-file HTML spend dashboard, down to item level: KPIs, monthly spend by store, every purchase over time, spend by category, a price watch for staples and a searchable product table. The plugin is pure instructions with precise data and design specs, so Claude builds everything itself; the repository also ships tested parsers, a builder and a template that run on their own, without Claude.

## Benefits

- **Spending insight from email you already have**: No bank export needed: receipts and order confirmations become a year of spend data.
- **Down to item level**: See spend by category and watch staple prices over time, not just totals per shop.
- **Numbers you can trust**: Parsers check item lines against each receipt total, and the builder checks items add up to receipts.
- **Looks presentation-ready**: Dark hero with a headline number, chip filters and consistent store colours across every chart.
- **Private by default**: Everything runs locally; the repository ships only synthetic demo data.
- **Works without Claude**: The parsers and builder are plain Python scripts you can run yourself.

## How to use it

- Search my Gmail for REWE receipts from the last 12 months and build a spend dashboard
- Build an item-level grocery dashboard from my order emails
- How much did I spend per category this year?

## Requirements

- Gmail connector (or receipts saved locally)
- Python 3.9+, no third-party packages; pdftotext for REWE PDFs only
- Internet on first open of the dashboard (Chart.js from jsDelivr, with an SRI hash)

## Install (Claude Code)

```
/plugin install build-dashboard-pro --marketplace jaikushwaha7/build-dashboard-pro
```
