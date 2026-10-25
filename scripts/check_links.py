#!/usr/bin/env python3
"""Fetch every external link in a markdown file and fail on any hard error."""

import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import requests

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-CA,en;q=0.9",
}
TIMEOUT = 30
RETRIES = 4
WORKERS = 8

LINK = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")


def extract(path):
    text = open(path, encoding="utf-8").read()
    urls = []
    for url in LINK.findall(text):
        url = url.split("#")[0].rstrip(".,")
        if url not in urls:
            urls.append(url)
    return urls


def check(url):
    last = "unknown error"
    for attempt in range(RETRIES):
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            if r.status_code < 400:
                return url, r.status_code, None
            last = "HTTP %s" % r.status_code
            if r.status_code in (403, 429):
                time.sleep(3 + attempt * 4)
                continue
            return url, r.status_code, last
        except Exception as exc:  # noqa: BLE001 - report any transport failure
            last = "%s: %s" % (type(exc).__name__, str(exc)[:160])
            time.sleep(1 + attempt * 2)
    return url, None, last


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    urls = extract(path)
    if not urls:
        print("No external links found in %s" % path)
        return 1

    print("Checking %d links from %s" % (len(urls), path))
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(check, urls))

    failures = [r for r in results if r[2]]
    for url, status, error in failures:
        print("FAIL  %-6s %s  (%s)" % (status or "-", url, error))

    print("\n%d checked, %d ok, %d failed" % (len(results), len(results) - len(failures), len(failures)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
