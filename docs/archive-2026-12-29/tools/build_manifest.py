#!/usr/bin/env python3
"""Build manifest.tsv for a captured WordPress site folder.
Usage: python3 tools/build_manifest.py [ROOT_DIR] [SITE_URL]
Walks ROOT_DIR and writes ROOT_DIR/manifest.tsv with one row per file (except manifest.tsv itself and .git/).
Columns: path, source_url, http_status, content_type, bytes, sha256, captured_at_utc, wp_type, wp_id.
Source URLs and capture times come from the fetch logs written by the capture tools and from the wget log
(capture/wget.log) when present; derived files (content/, wordpress/) have empty source_url and are marked derived.
No GitHub-specific logic.
"""
import os, sys, hashlib, csv, re, mimetypes, json, glob, datetime
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE))
SITE = (sys.argv[2] if len(sys.argv) > 2 else "https://theinternetfoundation.net").rstrip("/")

info = {}  # relpath -> dict

def add(path, **kw):
    if path:
        info[path] = {**info.get(path, {}), **{k: v for k, v in kw.items() if v not in (None, "")}}

# REST fetch log: url, status, content_type, bytes, sha256, captured_at_utc
for log in glob.glob(os.path.join(ROOT, "capture", "rest-json", "fetch-log.tsv")):
    base = os.path.dirname(log)
    # map url to saved file by re-reading directory names is hard; use sha256 match instead
    bysha = {}
    for dp, dn, fn in os.walk(base):
        for f in fn:
            p = os.path.join(dp, f)
            bysha.setdefault(hashlib.sha256(open(p, "rb").read()).hexdigest(), []).append(os.path.relpath(p, ROOT))
    for line in open(log, encoding="utf-8"):
        if line.startswith("#"): continue
        url, status, ctype, nbytes, sha, t = line.rstrip("\n").split("\t")
        for rel in bysha.get(sha, []):
            add(rel, source_url=url, http_status=status, content_type=ctype, captured_at_utc=t, wp_type="rest-json")

# HTML / media logs from earlier custom fetchers, if kept
for log in glob.glob(os.path.join(ROOT, "html", "fetch-log.tsv")) + glob.glob(os.path.join(ROOT, "media", "fetch-log.tsv")):
    for line in open(log, encoding="utf-8"):
        if line.startswith("#"): continue
        parts = line.rstrip("\n").split("\t")
        url, status, ctype, nbytes, sha, t, wptype, wpid, path = parts[:9]
        add(path, source_url=url, http_status=status, content_type=ctype, captured_at_utc=t, wp_type=wptype, wp_id=wpid)

# media download log written by tools/fetch_media_wget.sh (url, status, content_type, bytes, captured_at_utc, path, kind)
for log in glob.glob(os.path.join(ROOT, "capture", "media-fetch-log.tsv")):
    for line in open(log, encoding="utf-8"):
        if line.startswith("#") or not line.strip(): continue
        parts = line.rstrip("\n").split("\t")
        url, status, ctype, nbytes, t, path = parts[:6]
        kind = parts[6] if len(parts) > 6 else "media"
        add(path, source_url=url, http_status=status, content_type=ctype, captured_at_utc=t, wp_type="media:" + kind)

# wget mirror log lines: 2026-12-29 15:39:39 URL:https://... [bytes] -> "wget-mirror/..." [1]
for wlog in [os.path.join(ROOT, "capture", "wget.log"), os.path.join(ROOT, "capture", "wget-media.log")]:
  if os.path.exists(wlog):
    for line in open(wlog, encoding="utf-8", errors="replace"):
        m = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) URL:(\S+) \[(\d+)(?:/\d+)?\] -> \"([^\"]+)\"", line)
        if m:
            t, url, n, dest = m.groups()
            rel = dest if dest.startswith("capture/") else os.path.join("capture", dest)
            moved = re.match(r"capture/wget-mirror/(index\.html\?page_id=\d+)$", rel)
            if moved:
                rel = "capture/wget-mirror/theinternetfoundation.net/" + moved.group(1) + ".html"
            add(rel, source_url=url, http_status="200", captured_at_utc=t.replace(" ", "T") + "Z")
            if rel.startswith("capture/wget-mirror/wp-content/"):
                add("content/media/" + rel[len("capture/wget-mirror/"):], source_url=url, http_status="200", captured_at_utc=t.replace(" ", "T") + "Z", wp_type="media")
            if rel.startswith("capture/wget-mirror/theinternetfoundation.net/wp-content/"):
                add("content/media/" + rel[len("capture/wget-mirror/theinternetfoundation.net/"):], source_url=url, http_status="200", captured_at_utc=t.replace(" ", "T") + "Z", wp_type="media")

# content mapping: content/{posts,pages}/<id>-<slug>.html|.md
id_re = re.compile(r"^content/(posts|pages)/(\d+)-.*\.(md|html)$")

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

rows = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != ".git"]
    for f in fn:
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, ROOT)
        if rel == "manifest.tsv": continue
        meta = info.get(rel, {})
        ctype = meta.get("content_type") or (mimetypes.guess_type(rel)[0] or "application/octet-stream")
        wptype = meta.get("wp_type", "")
        wpid = meta.get("wp_id", "")
        m = id_re.match(rel)
        if m:
            wptype = ("post" if m.group(1) == "posts" else "page") + ("-original-html-body" if m.group(3) == "html" else "-markdown")
            wpid = m.group(2)
        if not wptype:
            if rel.startswith("content/"): wptype = "derived-content"
            elif rel.startswith("wordpress/"): wptype = "platform-metadata"
            elif rel.startswith("capture/warc/"): wptype = "warc"
            elif rel.startswith("tools/"): wptype = "tool"
            elif rel.startswith("capture/wget-mirror/"): wptype = "wget-mirror"
            elif rel.startswith("capture/"): wptype = "capture-log"
            else: wptype = "documentation"
        rows.append([rel, meta.get("source_url", ""), meta.get("http_status", ""), ctype, str(os.path.getsize(p)), sha256(p),
                     meta.get("captured_at_utc", ""), wptype, str(wpid)])
rows.sort(key=lambda r: r[0])
created = datetime.datetime.now().strftime("%Y-%m-%d")
hdr = [
 "# format: TIF-Delimited-Inventory-v0.1 (tab-separated, UTF-8, # header lines)",
 f"# title: Manifest of the lossless archive of {SITE}",
 "# license: text and data CC BY 4.0; code (tools/) MIT; original site content is Richard Collins's own work; third-party embedded material remains with its owners",
 "# owner: Richard Collins, The Internet Foundation",
 "# prepared_by: Grok Bot (AI), prepared mostly by an AI, for Richard Collins",
 f"# created: {created} (America/Chicago, CT)",
 "# encoding: UTF-8",
 "# delimiter: tab",
 "# columns: path = file path relative to repository root; source_url = URL fetched (empty for derived files); http_status = HTTP status of the capture request; content_type = MIME type reported by the server or guessed from the name; bytes = file size; sha256 = SHA-256 of the file as stored; captured_at_utc = capture time in UTC (empty for derived files); wp_type = kind of item; wp_id = WordPress ID when applicable",
 "# warranty: provided as is, with no warranty or promises",
 f"# rows: {len(rows)}",
]
with open(os.path.join(ROOT, "manifest.tsv"), "w", encoding="utf-8") as f:
    f.write("\n".join(hdr) + "\n")
    f.write("path\tsource_url\thttp_status\tcontent_type\tbytes\tsha256\tcaptured_at_utc\twp_type\twp_id\n")
    for r in rows:
        f.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
print("manifest rows", len(rows))
