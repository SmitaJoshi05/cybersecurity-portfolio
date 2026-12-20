#!/usr/bin/env python3
"""Set the public base URL for sitemap, robots and the custom 404 page."""
import argparse
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from xml.sax.saxutils import escape
from html import escape as html_escape

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("url", help="Public HTTPS URL, including any repository subpath")
args = parser.parse_args()
parts = urlsplit(args.url)
if parts.scheme not in ("http", "https") or not parts.hostname or parts.username or parts.password or parts.query or parts.fragment or any(c.isspace() for c in args.url):
    parser.error("Provide a complete public HTTP(S) URL without credentials, query or fragment.")
url = urlunsplit((parts.scheme, parts.netloc, parts.path.rstrip("/") + "/", "", ""))
dist = Path(__file__).resolve().parents[1] / "dist"
(dist / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    f'<url><loc>{escape(url)}</loc></url></urlset>\n', encoding="utf-8"
)
# robots.txt applies to the whole host; on a project path GitHub Pages
# does not control the root robots.txt, but the file is harmless.
(dist / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {url}sitemap.xml\n", encoding="utf-8")
# Regenerate rather than replacing a prior domain, so the command is repeatable.
base = html_escape(url, quote=True)
(dist / "404.html").write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width">'
    '<title>Page not found | Smita Joshi</title>'
    f'<link rel="stylesheet" href="{base}style.css"></head>'
    '<body><main class="section wrap"><span class="eyebrow">404</span>'
    '<h1>Page not found.</h1><p>This page may have moved.</p>'
    f'<div class="actions"><a class="button primary" href="{base}">'
    'Return to portfolio</a></div></main></body></html>\n', encoding="utf-8"
)
print(f"Configured public URL: {url}")
