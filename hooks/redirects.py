"""Redirect pages that were removed from the docs.

Each entry below writes a small HTML page at the old address that sends
visitors (and search engines) to the new one, so old links and search
results do not end on the 404 page. GitHub Pages cannot send real HTTP
redirects, so this is the usual meta-refresh page with a canonical link (search
engines treat an instant meta refresh as a permanent redirect).

mkdocs-static-i18n builds the site once per language into the same folder
(BG first, then EN). This hook runs after each of those builds and writes
only the entries of the language just built, after checking that the
target page of that build exists. A missing target or a real page at the
old address stops the build, so a renamed page cannot leave a broken
redirect behind.
"""

import html
import os
from urllib.parse import quote, urljoin

from mkdocs.exceptions import PluginError

# language -> {old folder: new page with optional #anchor}, relative to the site root
REDIRECTS = {
    "bg": {"notice/": "status/#регистрация-на-профил"},
    "en": {"en/notice/": "en/status/#account-registrations"},
}

MARKER = "<!-- redirect page written by hooks/redirects.py -->"

PAGE = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
{marker}
<title>Redirecting…</title>
<link rel="canonical" href="{canonical}">
<meta http-equiv="refresh" content="0; url={url}">
</head>
<body><a href="{url}">{url}</a></body>
</html>
"""


def on_post_build(config):
    site_dir = config.site_dir
    for old, new in REDIRECTS.get(config.theme["language"], {}).items():
        page, _, anchor = new.partition("#")
        if not os.path.isfile(os.path.join(site_dir, page, "index.html")):
            raise PluginError(f"redirects.py: target page {page} of {old} does not exist")
        old_file = os.path.join(site_dir, old, "index.html")
        if os.path.exists(old_file):
            with open(old_file, encoding="utf-8") as f:
                if MARKER not in f.read():
                    raise PluginError(f"redirects.py: a real page exists at {old}; remove the redirect")
        canonical = urljoin(config.site_url, quote(page))
        url = canonical + ("#" + quote(anchor) if anchor else "")
        os.makedirs(os.path.dirname(old_file), exist_ok=True)
        with open(old_file, "w", encoding="utf-8") as f:
            f.write(PAGE.format(marker=MARKER, canonical=html.escape(canonical, quote=True),
                                url=html.escape(url, quote=True)))
