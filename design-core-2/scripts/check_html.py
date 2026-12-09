#!/usr/bin/env python3
"""Static precheck for a self-contained preview; browser offline tests remain mandatory."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

CSS_URL = re.compile(r"url\(\s*['\"]?([^)'\"]+)", re.I)
CSS_IMPORT = re.compile(r"@import\s+['\"]([^'\"]+)", re.I)


def local_embedded(value):
    value = value.strip().lower()
    return not value or value.startswith(("data:", "#"))


class Checker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []
        self.style = False
        self.has_script = False

    def resource(self, value, context):
        if not local_embedded(value):
            self.errors.append(f"Non-embedded {context}: {value[:100]}")

    def css(self, content):
        for pattern in (CSS_URL, CSS_IMPORT):
            for match in pattern.finditer(content):
                self.resource(match.group(1), "CSS resource")

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            self.has_script = True
        if tag == "style":
            self.style = True
        for attr in ("src", "poster", "background"):
            if attrs.get(attr):
                self.resource(attrs[attr], f"{tag}.{attr}")
        if attrs.get("srcset"):
            self.errors.append("srcset requires manual inlining verification; prefer embedded src")
        if tag == "link" and attrs.get("href"):
            self.resource(attrs["href"], "link.href")
        if tag in ("use", "image", "object", "embed"):
            for attr in ("href", "xlink:href", "data"):
                if attrs.get(attr):
                    self.resource(attrs[attr], f"{tag}.{attr}")
        if tag == "base":
            self.errors.append("base element may break file:// navigation")
        if attrs.get("style"):
            self.css(attrs["style"])

    def handle_endtag(self, tag):
        if tag == "style":
            self.style = False

    def handle_data(self, data):
        if self.style:
            self.css(data)


def check(content):
    parser = Checker()
    parser.feed(content)
    parser.close()
    if not parser.has_script:
        parser.errors.append("No script found in interactive preview")
    return parser.errors


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("html", type=Path)
    args = p.parse_args()
    try:
        errors = check(args.html.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("Static check passed; still test file:// with network blocked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
