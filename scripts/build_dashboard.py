#!/usr/bin/env python3
"""Build the self-contained spend dashboard HTML.

Usage:
  python build_dashboard.py --receipts receipts.csv [--items items.csv] --config config.json --out Spend_Dashboard.html

receipts.csv  columns: date (YYYY-MM-DD), store, amount, ref [, discount]
items.csv     columns: date, store, item, qty, paid [, shelf_price, category, group]
              (category/group are filled in with categorize.py / families.py when missing)
config.json   see ../assets/config.example.json
"""
import argparse, csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from categorize import categorize
from families import family

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--receipts', required=True); ap.add_argument('--items')
    ap.add_argument('--config', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--template', default=os.path.join(HERE, '..', 'assets', 'dashboard_template.html'))
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding='utf-8'))
    stores = [s['name'] for s in cfg['stores']]
    rec = []
    for r in csv.DictReader(open(a.receipts, encoding='utf-8')):
        if r['store'] not in stores: sys.exit(f"store {r['store']!r} is not in config.stores")
        rec.append({'d': r['date'], 's': r['store'], 'a': round(float(r['amount']), 2),
                    'disc': float(r.get('discount') or 0), 'ref': r.get('ref', '')})
    rec.sort(key=lambda z: z['d'])
    rows = []
    if a.items:
        for r in csv.DictReader(open(a.items, encoding='utf-8')):
            rows.append({'d': r['date'], 's': r['store'], 'item': r['item'], 'qty': int(float(r.get('qty') or 1)),
                         'paid': float(r['paid']), 'shelf': float(r.get('shelf_price') or r['paid']),
                         'cat': r.get('category') or categorize(r['item']), 'fam': r.get('group') or family(r['item'])})
        # reconcile: items must add up to receipts per (date, store)
        from collections import defaultdict
        ti, tr = defaultdict(float), defaultdict(float)
        for x in rows: ti[(x['d'], x['s'])] += x['paid']
        for x in rec: tr[(x['d'], x['s'])] += x['a']
        bad = [(k, round(ti[k], 2), round(tr[k], 2)) for k in tr if k in ti and abs(ti[k] - tr[k]) > 0.02]
        if bad: print('WARNING items do not match receipts for:', bad[:10], file=sys.stderr)
    cats = sorted({x['cat'] for x in rows}); fams = sorted({x['fam'] for x in rows}); names = sorted({x['item'] for x in rows})
    packed = [[x['d'], stores.index(x['s']), fams.index(x['fam']), cats.index(x['cat']), x['qty'],
               round(x['paid'], 4), round(x['shelf'] / max(x['qty'], 1), 2), names.index(x['item'])] for x in rows]
    items_json = json.dumps({'cats': cats, 'fams': fams, 'names': names, 'rows': packed}, ensure_ascii=False, separators=(',', ':'))
    html = open(a.template, encoding='utf-8').read()
    html = html.replace('__CONFIG__', json.dumps(cfg, ensure_ascii=False)).replace('__DATA__', json.dumps(rec, ensure_ascii=False)).replace('__ITEMS__', items_json)
    open(a.out, 'w', encoding='utf-8').write(html)
    print(f"wrote {a.out}: {len(rec)} receipts, {len(rows)} item lines, total €{sum(r['a'] for r in rec):,.2f}")

if __name__ == '__main__':
    main()
