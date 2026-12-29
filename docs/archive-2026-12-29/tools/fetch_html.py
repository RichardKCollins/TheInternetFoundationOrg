#!/usr/bin/env python3
"""Fetch the rendered public HTML of the home page and every published post and page.
Output: html/home.html, html/posts/<id>-<slug>.html, html/pages/<id>-<slug>.html
Log: html/fetch-log.tsv (url, status, content_type, bytes, sha256, captured_at_utc, wp_type, wp_id, path)
Polite: ~1 request per second, identifying User-Agent. Public pages only (no wp-admin, no login)."""
import json, glob, os, re, time, hashlib, urllib.request, urllib.error, datetime, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://theinternetfoundation.net"
UA = "Mozilla/5.0 (archival copy for site owner Richard Collins; Grok Bot)"
DELAY = 1.0

def load(ep):
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "raw", ep, f"{ep}-page-*.json"))):
        out += json.load(open(f, encoding="utf-8"))
    return out

def safe_slug(s, i):
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", s or "").strip("-")[:80]
    return s or f"id-{i}"

logf = open(os.path.join(ROOT, "html", "fetch-log.tsv"), "w", encoding="utf-8")
logf.write("# url\thttp_status\tcontent_type\tbytes\tsha256\tcaptured_at_utc\twp_type\twp_id\tpath\n")

def fetch(url, rel, wptype, wpid):
    time.sleep(DELAY)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read(); status = r.status; ctype = r.headers.get("Content-Type", ""); final = r.geturl()
    except urllib.error.HTTPError as e:
        body = e.read(); status = e.code; ctype = e.headers.get("Content-Type", ""); final = url
    except Exception as e:
        body = b""; status = "error:" + type(e).__name__; ctype = ""; final = url
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f: f.write(body)
    logf.write("\t".join(str(x) for x in (url, status, ctype, len(body), hashlib.sha256(body).hexdigest(), t, wptype, wpid, rel)) + "\n")
    logf.flush()
    return status

os.makedirs(os.path.join(ROOT, "html"), exist_ok=True)
print("home", fetch(BASE + "/", "html/home.html", "home", ""), flush=True)
n = 0
for ep, typ in (("pages", "page"), ("posts", "post")):
    for item in sorted(load(ep), key=lambda x: x["id"]):
        rel = f"html/{ep}/{item['id']}-{safe_slug(item['slug'], item['id'])}.html"
        link = item["link"]
        if link.startswith("/"): link = BASE + link
        st = fetch(link, rel, typ, item["id"])
        n += 1
        if n % 50 == 0: print(n, typ, item["id"], st, flush=True)
print("done", n, flush=True)
logf.close()
