"""Notify IndexNow of explicitly selected, already-published page changes."""
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import argparse
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://falsalama.github.io/TeddyMountain-Support/"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("pages", nargs="+", help="Changed HTML filenames, e.g. index.html games.html")
args = parser.parse_args()
keys = [p for p in ROOT.glob("*.txt") if len(p.stem) == 32 and all(c in "0123456789abcdef" for c in p.stem)]
if len(keys) != 1:
    parser.error("Expected one website verification file.")
key_file = keys[0]
key = key_file.read_text().strip()
key_url = BASE + key_file.name
sitemap_urls = {n.text for n in ET.parse(ROOT / "sitemap.xml").getroot().findall("{*}url/{*}loc")}
urls = list(dict.fromkeys(BASE + ("" if p == "index.html" else p) for p in args.pages))
if any(url not in sitemap_urls for url in urls):
    parser.error("Only canonical public pages in this website's sitemap may be submitted.")
# The verification file must already be live at this project's path.
with urlopen(key_url, timeout=30) as response:
    if response.read().decode().strip() != key:
        raise SystemExit("The published verification file does not match; wait for deployment.")
payload = {"host": urlsplit(BASE).netloc, "key": key, "keyLocation": key_url, "urlList": urls}
request = Request("https://api.indexnow.org/indexnow", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
try:
    with urlopen(request, timeout=30) as response:
        status = response.status
except HTTPError as error:
    raise SystemExit(f"IndexNow did not accept the submission: HTTP {error.code}. Check https://www.indexnow.org/documentation before retrying.")
if status == 200:
    print(f"IndexNow received {len(urls)} URLs (HTTP 200). This does not prove indexing or ranking.")
elif status == 202:
    print(f"IndexNow received {len(urls)} URLs (HTTP 202); verification is pending. This does not prove indexing or ranking.")
else:
    raise SystemExit(f"Unexpected IndexNow status: {status}")
