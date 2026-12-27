"""Validate the skill catalog and run the bundled M62 model checks."""
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
paths = (root / 'skills.txt').read_text(encoding='utf8').splitlines()
files = sorted((root / 'skills').glob('*/SKILL.md'))
if not files or paths != [p.relative_to(root).as_posix() for p in files]:
    raise SystemExit('skills.txt differs from skills/*/SKILL.md')
guide = (root / 'skills/README.md').read_text(encoding='utf8')
for f in files:
    text = f.read_text(encoding='utf8')
    meta = re.match(r'---\nname: ([\w-]+)\ndescription: \S[^\n]*\n---', text)
    if not meta or meta[1] != f.parent.name or f'({meta[1]}/SKILL.md)' not in guide:
        raise SystemExit(f'Check metadata or catalog entry for {f}')
for f in [root / 'README.md', *(root / 'skills').rglob('*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)', f.read_text(encoding='utf8')):
        if '://' not in link and not (f.parent / link.split('#')[0]).exists():
            raise SystemExit(f'{f}: broken link {link}')
print(f'{len(files)} skills and Markdown links OK', flush=True)
subprocess.run([sys.executable, str(root / 'tools/check.py')], check=True)
