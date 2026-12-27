"""Checks index.html before it goes live. Run it from anywhere: python tools/check_page.py"""

import json
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LARGEST_PICTURE = 130 * 1024


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.pictures, self.headings = [], [], [], []
        self.data, self.in_data = "", False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag in ("a", "link"):
            self.links.append(attrs.get("href", ""))
        if tag == "img":
            self.pictures.append(attrs)
        if len(tag) == 2 and tag[0] == "h" and tag[1].isdigit():
            self.headings.append(int(tag[1]))
        self.in_data = attrs.get("type") == "application/ld+json"

    def handle_endtag(self, tag):
        self.in_data = False

    def handle_data(self, data):
        if self.in_data:
            self.data += data


def problems():
    text = (ROOT / "index.html").read_text(encoding="utf-8")
    page = Page()
    page.feed(text)

    for name in sorted({name for name in page.ids if page.ids.count(name) > 1}):
        yield f"the id {name} is used more than once"

    for link in page.links:
        if not link:
            yield "a link without an address"
        elif link.startswith("#") and link[1:] not in page.ids:
            yield f"{link} leads nowhere"
        elif link.startswith("http:"):
            yield f"{link} is not encrypted"
        elif ":" not in link and link[0] != "#" and not (ROOT / link).is_file():
            yield f"{link} does not exist"

    for picture in page.pictures:
        source = picture.get("src", "")
        file = ROOT / source
        if not file.is_file():
            yield f"{source} does not exist"
        elif file.stat().st_size > LARGEST_PICTURE:
            yield f"{source} is larger than {LARGEST_PICTURE // 1024} KB"
        if not picture.get("alt"):
            yield f"{source} has no description"
        if not (picture.get("width") and picture.get("height")):
            yield f"{source} has no size, so the page jumps while it loads"

    used = {picture.get("src") for picture in page.pictures} | set(page.links)
    for file in sorted((ROOT / "img").iterdir()):
        name = f"img/{file.name}"
        if name not in used and name not in text:
            yield f"{name} is not used"

    if page.headings.count(1) != 1:
        yield "the page needs exactly one h1"
    for before, after in zip(page.headings, page.headings[1:]):
        if after > before + 1:
            yield f"an h{after} follows an h{before}"

    try:
        json.loads(page.data)
    except ValueError as error:
        yield f"the data for search engines cannot be read: {error}"


if __name__ == "__main__":
    found = list(problems())
    print("\n".join(found) or "The page is fine.")
    sys.exit(bool(found))
