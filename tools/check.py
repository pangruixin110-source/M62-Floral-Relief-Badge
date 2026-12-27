"""Check M62 R29 binary STL bounds and stone schedules. Python 3.9+."""
import csv
import struct
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'manufacturing'


def rows(name):
    with (DATA / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def verify(w, h):
    path = ROOT / 'models' / (w + 'mm') / ('Badge' + w + '.stl')
    data = path.read_bytes()
    count, = struct.unpack_from('<I', data, 80)
    check(len(data) == 84 + count * 50 and count > 0, path)
    lo, hi = [float('inf')] * 3, [float('-inf')] * 3
    for tri in struct.iter_unpack('<12x9f2x', memoryview(data)[84:]):
        for i, x in enumerate(tri):
            k = i % 3
            if x < lo[k]:
                lo[k] = x
            if x > hi[k]:
                hi[k] = x
    dims = [b - a for a, b in zip(lo, hi)]
    check(all(abs(a-b) < .001 for a, b in zip(dims, (float(w), h, .48))), dims)
    svg = ET.parse(DATA / ('Bore' + w + '.svg')).getroot()
    circles = svg.findall('{*}circle')
    points = {c.get('id'): c for c in circles}
    spec = [r for r in rows('Spec.csv') if r['宽'] == w]
    check(len(circles) == len(points) == len(spec) == 6, w)
    check({int(r['位号']) for r in spec} == set(range(1, 7)), w)
    used, bom = Counter(), Counter()
    for r in spec:
        c = points['P%02d' % int(r['位号'])]
        geo = float(c.get('cx')), h - float(c.get('cy')), 2 * float(c.get('r'))
        for val, col in zip(geo, ('左下X', '左下Y', '孔径')):
            check(abs(val - float(r[col])) < .001, (w, r['位号'], col))
        used[r['SS'], r['PP'], float(r['钻径下限']), float(r['钻径上限'])] += 1
    for r in rows('BOM.csv'):
        if r['徽章宽mm'] == w:
            bom[r['SS'], r['PP'], float(r['下限mm']), float(r['上限mm'])] += int(r['每枚数量'])
    check(used == bom, (used, bom))
    print(w, 'mm OK', count, 'triangles', [round(x, 5) for x in dims], '6 seats')


if __name__ == '__main__':
    verify('43', 60.44751)
    verify('55', 77.31658)
