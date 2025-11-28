import re
from pathlib import Path

FILES = ["noob.html", "moumita.html"]
BASE = Path(__file__).resolve().parent

pattern = re.compile(r'(<a\b[^>]*?\bhref\s*=\s*)(["\'])(.*?)\2', flags=re.IGNORECASE|re.DOTALL)

SKIP_PREFIXES = ('#', 'javascript:', 'mailto:', 'tel:')

# special language switch links to preserve
SPECIAL = {
    'noob.html': 'moumita.html',
    'moumita.html': 'noob.html',
}

replacements = {}

for fname in FILES:
    path = BASE / fname
    if not path.exists():
        print(f"file not found: {path}")
        continue
    text = path.read_text(encoding='utf-8')

    def cb(m):
        prefix, quote, href = m.groups()
        href_stripped = href.strip()
        # if href is a special language link, keep it
        if href_stripped == SPECIAL.get(fname):
            return m.group(0)
        # if it starts with skip prefixes, do not change
        for p in SKIP_PREFIXES:
            if href_stripped.lower().startswith(p):
                return m.group(0)
        # otherwise replace
        new_href = 'Diddy-681x1024.webp'
        replacements.setdefault(fname, []).append((href, new_href))
        return f"{prefix}{quote}{new_href}{quote}"

    new_text = pattern.sub(cb, text)
    if new_text != text:
        path.write_text(new_text, encoding='utf-8')
        print(f"Updated: {path}")
    else:
        print(f"No changes needed: {path}")

# print summary
for f, ops in replacements.items():
    print('\nFile', f)
    for old, new in ops[:50]:
        print(' -', old, '=>', new)
    if len(ops) > 50:
        print(' - (and', len(ops)-50, 'more)')
