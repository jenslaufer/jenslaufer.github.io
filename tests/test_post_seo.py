"""German posts must declare lang="de", and every post needs BlogPosting
structured data. Until 2026-12-29 every page shipped <html lang="en">.
Run: python3 tests/test_post_seo.py
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DE = "entrepreneurship/deutsche-glasfaser-erfahrungen-kuendigung-umzug.html"
EN = "software/rebuilding-legacy-systems-with-ai-agents.html"


def read(rel):
    with open(os.path.join(ROOT, "dist", rel), encoding="utf-8") as f:
        return f.read()


def main():
    subprocess.run([sys.executable, "build.py"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    fails = []
    for rel, lang in [(DE, "de"), (EN, "en"), ("index.html", "en")]:
        if f'<html lang="{lang}">' not in read(rel):
            fails.append(f"{rel}: lang is not {lang}")
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', read(DE), re.S)
    data = json.loads(m.group(1)) if m else {}
    expected = {"@type": "BlogPosting", "inLanguage": "de", "datePublished": "2026-12-29"}
    for key, value in expected.items():
        if data.get(key) != value:
            fails.append(f"{DE}: JSON-LD {key} is {data.get(key)!r}, expected {value!r}")
    if "application/ld+json" in read("index.html"):
        fails.append("index.html: carries BlogPosting data")
    for f in fails:
        print("FAIL", f)
    print("OK" if not fails else f"{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
