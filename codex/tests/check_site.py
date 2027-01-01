import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(source.read_text())
    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "meta" and (attrs.get("property") or attrs.get("name")) in {
            "og:image", "twitter:image", "og:url"
        }:
            self.links.append(attrs["content"])
        self.links.extend(attrs[key] for key in ("href", "src", "poster", "action") if attrs.get(key))

parser = argparse.ArgumentParser(description="Check the rebuilt site's local HTML references.")
parser.add_argument("root", type=Path)
args = parser.parse_args()
root = args.root
assert (root / "index.html").is_file(), f"No homepage in {root}"
pages = {p: Page(p) for p in root.rglob("*.html")}
missing = set()
for page, parsed in pages.items():
    for link in parsed.links:
        url = urlsplit(urljoin(f"https://freesyrians.ca/{page.relative_to(root).as_posix()}", link))
        if url.hostname != "freesyrians.ca" or url.scheme not in {"http", "https"}:
            continue
        target = root / unquote(url.path).lstrip("/")
        if target.is_dir():
            target /= "index.html"
        if not target.is_file() or (url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids):
            missing.add((str(page.relative_to(root)), link))
for item in sorted(missing):
    print(*item)
print(len(pages), "HTML pages;", len(missing), "unresolved references")
raise SystemExit(bool(missing))
