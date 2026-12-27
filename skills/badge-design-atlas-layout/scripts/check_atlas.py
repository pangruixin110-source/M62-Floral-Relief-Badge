"""Check rendered-PDF page text against an independent TSV of page, figure ID, title."""
import argparse
import csv
from pathlib import Path
import subprocess
import unicodedata


def normalize(value):
    return ''.join(unicodedata.normalize('NFKC', value).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('manifest', type=Path, help='UTF-8 TSV, no header: page, stable ID, expected phrase')
    args = parser.parse_args()
    raw = subprocess.check_output(['pdftotext', '-layout', str(args.pdf), '-']).decode()
    pages = [normalize(p) for p in raw.rstrip('\f').split('\f')]
    with args.manifest.open(encoding='utf-8-sig') as source:
        rows = list(csv.reader(source, delimiter='\t'))
    if not rows:
        parser.error('Empty manifest')
    failures = []
    checked = set()
    for row in rows:
        if len(row) != 3 or not row[0].isdigit() or not all(v.strip() for v in row):
            parser.error(f'Invalid manifest row: {row!r}')
        page, figure, phrase = row
        index = int(page) - 1
        if (page, figure) in checked:
            parser.error(f'Duplicate entry: {page} / {figure}')
        checked.add((page, figure))
        if not 0 <= index < len(pages) or normalize(phrase) not in pages[index]:
            failures.append(f'{figure}: expected on page {page}: {phrase}')
    if failures:
        raise SystemExit('\n'.join(failures))
    print(f'{len(rows)} manifest entries matched across {len(pages)} PDF pages.')


if __name__ == '__main__':
    main()
