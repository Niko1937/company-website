#!/usr/bin/env python3
"""Writes sitemap.xml and robots.txt at the site root, so search engines find every page.

Every page has a Japanese and an English copy (/ja/... and /en/...); each is listed with its pair
(hreflang), and English is the default as on the pages themselves. The pages without a language
(/, /apps/...) only send visitors on to one of the two, so they are left out.
The last-modified date is the page's last commit (today when it has changes not committed yet).

    python3 scripts/sitemap.py .
"""
import os
import subprocess
import sys
from datetime import date

SITE = 'https://quests.it.com'
LANGS = ('ja', 'en')


def pages(root):
    """Paths without the language ('', 'apps/', 'apps/pickle-up/privacy/' ...) that exist in both languages."""
    found = []
    base = os.path.join(root, 'ja')
    for d, _, files in os.walk(base):
        if 'index.html' in files:
            rel = os.path.relpath(d, base)
            path = '' if rel == '.' else rel.replace(os.sep, '/') + '/'
            if os.path.exists(os.path.join(root, 'en', path, 'index.html')):
                found.append(path)
    # The home page first, then shallow pages before deeper ones.
    return sorted(found, key=lambda p: (p.count('/'), p))


def modified(root, file):
    rel = os.path.relpath(file, root)
    changed = subprocess.run(['git', '-C', root, 'status', '--porcelain', '--', rel], capture_output=True, text=True).stdout
    if changed.strip():
        return date.today().isoformat()
    day = subprocess.run(['git', '-C', root, 'log', '-1', '--format=%cs', '--', rel], capture_output=True, text=True).stdout.strip()
    return day or date.today().isoformat()


def main(root):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path in pages(root):
        links = [f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}/{l}/{path}"/>' for l in LANGS]
        links.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/en/{path}"/>')
        for lang in LANGS:
            lastmod = modified(root, os.path.join(root, lang, path, 'index.html'))
            out += ['  <url>', f'    <loc>{SITE}/{lang}/{path}</loc>', f'    <lastmod>{lastmod}</lastmod>', *links, '  </url>']
    out.append('</urlset>')
    with open(os.path.join(root, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    # Every crawler, AI search included, may read the whole site.
    with open(os.path.join(root, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    print(f'sitemap.xml: {len(pages(root)) * len(LANGS)} pages')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
