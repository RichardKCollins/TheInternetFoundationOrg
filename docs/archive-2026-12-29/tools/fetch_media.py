#!/usr/bin/env python3
"""Download media files hosted on theinternetfoundation.net under /wp-content/uploads/.
Collects: every media-library original (source_url), every generated size listed in media_details.sizes,
every /wp-content/uploads/ path referenced in post, page, or comment content (including thumbnails),
and the full-size original implied by any referenced thumbnail name.
Files are stored under media/ preserving the wp-content/uploads/YYYY/MM path.
External (third-party) files linked from posts are NOT downloaded.
Log: media/fetch-log.tsv. Polite ~1 request/second."""
import json, glob, os, re, time, hashlib, urllib.request, urllib.error, urllib.parse, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://theinternetfoundation.net"
UA = "Mozilla/5.0 (archival copy for site owner Richard Collins; Grok Bot)"
DELAY = 1.0

def load(ep):
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "raw", ep, f"{ep}-page-*.json"))):
        out += json.load(open(f, encoding="utf-8"))
    return out

media = load("media")
wanted = {}  # path -> (wp_id, kind)
for m in media:
    wanted[m["source_url"]] = (m["id"], "library-original")
    for k, v in (m.get("media_details", {}).get("sizes") or {}).items():
        su = v.get("source_url")
        if su:
            su = su.replace(BASE, "")
            wanted.setdefault(su, (m["id"], "library-generated-size"))
for ep in ("posts", "pages", "comments"):
    for p in load(ep):
        s = json.dumps(p, ensure_ascii=False).replace("\\/", "/")
        for a, b in re.findall(r"(?:https?:)?//(?:www\.)?theinternetfoundation\.net(/wp-content/uploads/[^\s\"'<>)\\]+)|(?<![\w./])(/wp-content/uploads/[^\s\"'<>)\\]+)", s):
            path = a or b
            path = path.rstrip(".,;")
            wanted.setdefault(path, ("", "referenced-in-content"))
            mm = re.search(r"-\d+x\d+(\.\w+)$", path)
            if mm:
                orig = re.sub(r"-\d+x\d+(\.\w+)$", r"\1", path)
                wanted.setdefault(orig, ("", "original-implied-by-thumbnail"))

paths = sorted(p for p in wanted if p.startswith("/wp-content/uploads/"))
print("to fetch", len(paths), flush=True)
os.makedirs(os.path.join(ROOT, "media"), exist_ok=True)
log = open(os.path.join(ROOT, "media", "fetch-log.tsv"), "w", encoding="utf-8")
log.write("# url\thttp_status\tcontent_type\tbytes\tsha256\tcaptured_at_utc\twp_type\twp_id\tpath\tkind\n")
ok = bad = 0
for i, path in enumerate(paths, 1):
    url = BASE + urllib.parse.quote(path, safe="/-_.~()")
    time.sleep(DELAY)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            body = r.read(); status = r.status; ctype = r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        body = e.read(); status = e.code; ctype = e.headers.get("Content-Type", "")
    except Exception as e:
        body = b""; status = "error:" + type(e).__name__; ctype = ""
    rel = "media" + path  # media/wp-content/uploads/...
    if status == 200:
        ok += 1
        fp = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "wb") as f: f.write(body)
    else:
        bad += 1
        rel = ""
    wid, kind = wanted[path]
    log.write("\t".join(str(x) for x in (url, status, ctype, len(body), hashlib.sha256(body).hexdigest(), t, "attachment", wid, rel, kind)) + "\n")
    log.flush()
    if i % 25 == 0: print(i, "ok", ok, "bad", bad, flush=True)
print("done ok", ok, "bad", bad, flush=True)
log.close()
