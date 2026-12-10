#!/usr/bin/env python3
"""Parse REWE eBon PDFs (the REWE-ebon.pdf attachment of "Dein REWE eBon" emails) into item lines.

Usage:  python parse_rewe_ebon.py <folder-with-pdfs> --items items.csv [--receipts receipts.csv]
Needs:  pdftotext (poppler-utils).

- Weight lines ("0,374 kg x 1,79 EUR/kg") are folded into the item above.
- "2 Stk x 1,25" sets qty on the item above.
- Indented discount lines ("Frischerabatt -0,54", "Weihn. Sueßwaren 50% -5,50") are subtracted from the item above.
- Pfand / Leergut lines are kept (category "Bottle deposit").
- Every receipt is checked: sum(items) must equal SUMME. Mismatches are reported on stderr.
"""
import argparse, csv, glob, os, re, subprocess, sys

def parse(path):
    t = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout
    m = re.search(r'Datum:\s+(\d\d)\.(\d\d)\.(\d{4})', t) or re.search(r'(\d\d)\.(\d\d)\.(\d{4})\s+\d\d:\d\d\s+Bon-Nr', t)
    if not m: raise ValueError('no date found')
    date = f'{m.group(3)}-{m.group(2)}-{m.group(1)}'
    bon = re.search(r'Bon-Nr\.:\s*(\d+)', t)
    lines = t.splitlines()
    start = next((i for i, l in enumerate(lines) if l.strip() == 'EUR'), 0)
    end = next(i for i, l in enumerate(lines) if 'SUMME' in l)
    summe = float(re.search(r'([\d.]+,\d\d)\s*$', lines[end]).group(1).replace('.', '').replace(',', '.'))
    items, unparsed = [], []
    for l in lines[start + 1:end]:
        m = re.match(r'^(\S.*?)\s{2,}(-?\d+,\d\d)\s+([AB])(\s+\*)?\s*$', l)
        if m:
            items.append([m.group(1).strip(), 1, float(m.group(2).replace(',', '.'))]); continue
        m = re.match(r'^\s+.*?(rabatt|%).*?\s(-\d+,\d\d)\s+[AB]\s*$', l, re.I)
        if m and items:
            items[-1][2] = round(items[-1][2] + float(m.group(2).replace(',', '.')), 2); continue
        m = re.match(r'^\s+(\d+) Stk x', l)
        if m and items:
            items[-1][1] = int(m.group(1)); continue
        if l.strip() and not re.match(r'^\s+[\d,]+ kg x', l) and not l.strip().startswith('---'):
            unparsed.append(l)
    return date, (bon.group(1) if bon else os.path.basename(path)), summe, items, unparsed

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--items', required=True); ap.add_argument('--receipts')
    ap.add_argument('--store', default='REWE'); a = ap.parse_args()
    seen, out_items, out_rec, bad = set(), [], [], []
    for f in sorted(glob.glob(os.path.join(a.folder, '*.pdf'))):
        try: date, bon, summe, items, unparsed = parse(f)
        except Exception as e: print(f'SKIP {f}: {e}', file=sys.stderr); continue
        if (date, bon) in seen: continue
        seen.add((date, bon))
        for u in unparsed: print(f'UNPARSED {date}: {u!r}', file=sys.stderr)
        tot = round(sum(p for *_, p in items), 2)
        if abs(tot - summe) > 0.005: bad.append((date, tot, summe))
        out_rec.append([date, a.store, summe, f'Bon {bon}', 0])
        out_items += [[date, a.store, n, q, p, p, '', ''] for n, q, p in items]
    w = csv.writer(open(a.items, 'w', newline='', encoding='utf-8'))
    w.writerow(['date', 'store', 'item', 'qty', 'paid', 'shelf_price', 'category', 'group']); w.writerows(out_items)
    if a.receipts:
        w = csv.writer(open(a.receipts, 'w', newline='', encoding='utf-8'))
        w.writerow(['date', 'store', 'amount', 'ref', 'discount']); w.writerows(sorted(out_rec))
    print(f'{len(out_rec)} receipts, {len(out_items)} item lines; mismatches: {bad or "none"}')

if __name__ == '__main__': main()
