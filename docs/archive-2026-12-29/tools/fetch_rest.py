#!/usr/bin/env python3
"""Polite fetch of all public WordPress REST API pages from theinternetfoundation.net.
Pretty permalinks are disabled on the site, so the REST API is reached via /index.php?rest_route=.
Saves exact response bodies to raw/ and response headers to raw/headers/. Records every request in raw/fetch-log.tsv.
"""
import json, os, sys, time, hashlib, urllib.request, urllib.error, datetime

BASE = "https://theinternetfoundation.net"
UA = "Mozilla/5.0 (archival copy for site owner Richard Collins; Grok Bot)"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "raw")
DELAY = 1.0
log = []

def get(url):
    time.sleep(DELAY)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read(); status = r.status; hdrs = dict(r.headers.items()); ctype = r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        body = e.read(); status = e.code; hdrs = dict(e.headers.items()); ctype = e.headers.get("Content-Type", "")
    log.append((url, status, ctype, len(body), hashlib.sha256(body).hexdigest(), t))
    return status, hdrs, body, t

def save(rel, body, hdrs=None):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f: f.write(body)
    if hdrs is not None:
        hp = os.path.join(OUT, "headers", rel + ".headers.txt")
        os.makedirs(os.path.dirname(hp), exist_ok=True)
        with open(hp, "w", encoding="utf-8") as f:
            for k, v in hdrs.items(): f.write(f"{k}: {v}\n")

def hget(hdrs, name):
    for k, v in hdrs.items():
        if k.lower() == name.lower(): return v
    return None

os.makedirs(OUT, exist_ok=True)
# index and discovery files
for rel, url in [("index.json", BASE + "/index.php?rest_route=/"),
                 ("discovery/wp-json.html", BASE + "/wp-json/"),
                 ("discovery/robots.txt", BASE + "/robots.txt"),
                 ("discovery/sitemap.xml", BASE + "/sitemap.xml"),
                 ("discovery/wp-sitemap.xml", BASE + "/wp-sitemap.xml"),
                 ("discovery/feed-pretty.xml", BASE + "/feed/"),
                 ("discovery/feed-rss2.xml", BASE + "/?feed=rss2"),
                 ("discovery/feed-comments.xml", BASE + "/?feed=comments-rss2"),
                 ("types.json", BASE + "/index.php?rest_route=/wp/v2/types&context=view"),
                 ("taxonomies.json", BASE + "/index.php?rest_route=/wp/v2/taxonomies&context=view"),
                 ("statuses.json", BASE + "/index.php?rest_route=/wp/v2/statuses&context=view"),
                 ("ppt_viewer-page-001.json", BASE + "/index.php?rest_route=/wp/v2/ppt_viewer&per_page=100&context=view")]:
    s, h, b, t = get(url)
    save(rel, b, h)
    print(rel, s, len(b), flush=True)

summary = {}
for ep in ["posts", "pages", "media", "categories", "tags", "users", "comments"]:
    page = 1; got = 0; total = None; pages = None
    while True:
        url = f"{BASE}/index.php?rest_route=/wp/v2/{ep}&per_page=100&context=view&page={page}"
        s, h, b, t = get(url)
        save(f"{ep}/{ep}-page-{page:03d}.json", b, h)
        if total is None:
            total = hget(h, "X-WP-Total"); pages = hget(h, "X-WP-TotalPages")
        try: n = len(json.loads(b))
        except Exception: n = -1
        got += max(n, 0)
        print(ep, page, s, n, "total", total, "pages", pages, flush=True)
        if s != 200 or n <= 0: break
        if pages and page >= int(pages): break
        page += 1
    summary[ep] = {"x_wp_total": total, "x_wp_totalpages": pages, "items_returned": got, "pages_fetched": page}

with open(os.path.join(OUT, "rest-summary.json"), "w") as f: json.dump(summary, f, indent=2)
with open(os.path.join(OUT, "fetch-log.tsv"), "w", encoding="utf-8") as f:
    f.write("# url\thttp_status\tcontent_type\tbytes\tsha256\tcaptured_at_utc\n")
    for row in log: f.write("\t".join(str(x) for x in row) + "\n")
print(json.dumps(summary, indent=2))
