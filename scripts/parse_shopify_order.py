#!/usr/bin/env python3
"""Parse Shopify order-confirmation emails (plain-text body) into item lines.

Usage:  python parse_shopify_order.py <folder-with-.txt-bodies> --store "My Shop" --items items.csv [--receipts receipts.csv]

Save each email's plain-text body (Gmail get_message PLAIN_TEXT -> plaintextBody) as <YYYY-MM-DD>_<order>.txt.
Reads the "Order summary" block: "<name> × <qty>" followed by the line price (€1,39 or €1.39).
A "Discount" line is spread across items in proportion to price, so items add up to the order Total.
"""
import argparse, csv, glob, os, re, sys

MONEY = r'-?€\s?(\d{1,3}(?:[.,]\d{3})*[.,]\d\d)'
def num(s):
    s = s.replace('€', '').strip()
    if re.search(r',\d\d$', s): s = s.replace('.', '').replace(',', '.')
    else: s = s.replace(',', '')
    return float(s)

def parse(text):
    body = text.split('Order summary', 1)[-1]
    body = body.split('Subtotal', 1)[0] if 'Subtotal' in body else body
    lines = [l.strip() for l in body.splitlines()]
    items, prev = [], ''
    for i, l in enumerate(lines):
        m = re.search(r'^(.*?)\s*×\s*(\d+)$', l)
        if m:
            name = m.group(1)
            if prev and not re.match(MONEY, prev) and not prev.startswith('-'): name = prev + ' ' + name  # wrapped name
            price = next((num(x) for x in lines[i + 1:i + 4] if re.fullmatch(MONEY, x)), None)
            items.append([re.sub(r'\s+', ' ', name).strip(), int(m.group(2)), price])
            prev = ''; continue
        prev = l if l and not re.fullmatch(MONEY + r'(/\w+)?', l) and '/' not in l else ''
    disc = re.search(r'Discount\s+\S+\s+-€\s?([\d.,]+)', text)
    total = re.search(r'\nTotal\s+€\s?([\d.,]+)', text)
    return items, (num(disc.group(1)) if disc else 0.0), (num(total.group(1)) if total else None)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--store', required=True)
    ap.add_argument('--items', required=True); ap.add_argument('--receipts'); a = ap.parse_args()
    out_i, out_r = [], []
    for f in sorted(glob.glob(os.path.join(a.folder, '*.txt'))):
        base = os.path.basename(f)[:-4]; date = base[:10]; ref = base[11:] or base
        items, disc, total = parse(open(f, encoding='utf-8').read())
        s = sum(p for *_, p in items)
        if total is None: total = round(s - disc, 2)
        if abs(s - disc - total) > 0.02: print(f'CHECK {base}: items {s:.2f} - discount {disc:.2f} != total {total:.2f}', file=sys.stderr)
        k = total / s if s else 1
        out_i += [[date, a.store, n, q, round(p * k, 4), p, '', ''] for n, q, p in items]
        out_r.append([date, a.store, total, ref, disc])
    w = csv.writer(open(a.items, 'w', newline='', encoding='utf-8'))
    w.writerow(['date', 'store', 'item', 'qty', 'paid', 'shelf_price', 'category', 'group']); w.writerows(out_i)
    if a.receipts:
        w = csv.writer(open(a.receipts, 'w', newline='', encoding='utf-8'))
        w.writerow(['date', 'store', 'amount', 'ref', 'discount']); w.writerows(out_r)
    print(f'{len(out_r)} orders, {len(out_i)} item lines')

if __name__ == '__main__': main()
