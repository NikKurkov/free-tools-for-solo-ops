#!/usr/bin/env python3
"""Lint the list: sections present, entries sorted, counts in range, no duplicates."""

import re
import sys
from collections import Counter

REQUIRED = [
    "Infrastructure and hosting",
    "Monitoring and alerting",
    "Backups and restore",
    "Security and audit",
    "Automation and scripting",
    "AI tooling that is actually free",
    "Documentation and ticketing",
    "Invoicing and admin",
]
MIN_ENTRIES = 60
MAX_ENTRIES = 90

HEADING = re.compile(r"^## (.+?)\s*$")
ROW = re.compile(r"^\| \[([^\]]+)\]\((https?://[^)]+)\)")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    lines = open(path, encoding="utf-8").read().splitlines()

    section = None
    entries = []
    problems = []

    for number, line in enumerate(lines, start=1):
        heading = HEADING.match(line)
        if heading:
            section = heading.group(1)
            continue
        row = ROW.match(line)
        if row and section in REQUIRED:
            name, url = row.group(1), row.group(2)
            entries.append((section, name, url, number))
            if line.count("|") != 4:
                problems.append("line %d: table row does not have three columns" % number)

    counts = Counter(section for section, _, _, _ in entries)
    for required in REQUIRED:
        if counts[required] == 0:
            problems.append("missing section or empty: %s" % required)

    if not MIN_ENTRIES <= len(entries) <= MAX_ENTRIES:
        problems.append("entry count %d outside %d-%d" % (len(entries), MIN_ENTRIES, MAX_ENTRIES))

    for section in REQUIRED:
        names = [name for sec, name, _, _ in entries if sec == section]
        if names != sorted(names, key=str.lower):
            for a, b in zip(names, names[1:]):
                if a.lower() > b.lower():
                    problems.append("%s: %r should come after %r" % (section, a, b))

    urls = [url for _, _, url, _ in entries]
    for url, count in Counter(urls).items():
        if count > 1:
            problems.append("duplicate url: %s" % url)
    names = [name.lower() for _, name, _, _ in entries]
    for name, count in Counter(names).items():
        if count > 1:
            problems.append("duplicate entry: %s" % name)

    if "\u2014" in "\n".join(lines):
        problems.append("em dash found; use a comma or semicolon")

    for section in REQUIRED:
        print("%-38s %d" % (section, counts[section]))
    print("%-38s %d" % ("TOTAL", len(entries)))

    if problems:
        print("\nProblems:")
        for problem in problems:
            print("  - " + problem)
        return 1
    print("\nList structure OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
