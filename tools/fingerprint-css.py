"""Give each style file link in index.html a ?v=<fingerprint> of the file's contents.

Browsers (and GitHub Pages' cache) can keep an old stylist-theme.css while loading a new index.html; after a
restyle that renames tokens, that mix leaves panels without a background. A changed fingerprint makes the
browser fetch the matching file. Run after every restyle, upgrade or brand change: python3 tools/fingerprint-css.py
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["stylist-theme.css", "app-tokens.css", "stylist-icons.css", "brand/brand.css"]

page = ROOT / "index.html"
text = page.read_text(encoding="utf-8")
for name in FILES:
    path = ROOT / name
    if not path.exists():
        continue
    fp = hashlib.sha1(path.read_bytes()).hexdigest()[:8]
    text, n = re.subn(r'href="' + re.escape(name) + r'(\?v=\w+)?"', f'href="{name}?v={fp}"', text)
    print(f"{name}: {fp}" + ("" if n else " (no link in index.html)"))
page.write_text(text, encoding="utf-8")
