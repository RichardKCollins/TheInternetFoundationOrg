#!/usr/bin/env python3
"""Build content/ (neutral formats) from captured WordPress REST JSON.
Usage: python3 tools/build_content.py [SITE_URL] [ROOT_DIR]
Defaults: SITE_URL=https://theinternetfoundation.net, ROOT_DIR=parent of tools/.
Inputs:  ROOT/capture/rest-json/{posts,pages,comments,categories,tags,users}/*.json (or ROOT/raw/... if capture/ is absent)
Outputs: content/{posts,pages}/<id>-<slug>.md    YAML front matter + Markdown produced by pandoc
         content/{posts,pages}/<id>-<slug>.html  original content.rendered body from the REST API
         content/comments.md, content/comments-html/, content/index.tsv, categories.tsv, tags.tsv, users.tsv
Each .md holds the exact published HTML body verbatim (interface markup included) and, after it,
a Markdown reading copy derived by pandoc. Nothing is stripped from the body.
No GitHub-specific logic; output is plain files.
"""
import json, glob, os, re, sys, html as htmlmod, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = (sys.argv[1] if len(sys.argv) > 1 else "https://theinternetfoundation.net").rstrip("/")
ROOT = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(HERE)
RAW = os.path.join(ROOT, "capture", "rest-json")
if not os.path.isdir(RAW): RAW = os.path.join(ROOT, "raw")
HOST = re.sub(r"^https?://", "", SITE)
PANDOC_TO = "markdown-pipe_tables-grid_tables-multiline_tables-simple_tables-raw_html-native_divs-native_spans-bracketed_spans"

def load(ep):
    out = []
    for f in sorted(glob.glob(os.path.join(RAW, ep, f"{ep}-page-*.json"))):
        out += json.load(open(f, encoding="utf-8"))
    return out

posts = load("posts"); pages = load("pages"); comments = load("comments")
cats = {c["id"]: c for c in load("categories")}
tags = {t["id"]: t for t in load("tags")}
users = {u["id"]: u for u in load("users")}

def safe_slug(s, i):
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", s or "").strip("-")[:80]
    return s or f"id-{i}"

id_to_md = {}
for ep, items in (("posts", posts), ("pages", pages)):
    for it in items:
        id_to_md[it["id"]] = (ep, f"{it['id']}-{safe_slug(it['slug'], it['id'])}")

PANDOC_FIDELITY = "markdown+raw_html-native_divs-native_spans-pipe_tables-grid_tables-multiline_tables-simple_tables"
FENCE = chr(96) * 3

def pandoc_md(rendered):
    """Derived Markdown made by pandoc, keeping raw HTML. Pandoc rewrites <div>/<span> wrappers as
    fenced divs and drops some empty elements (e.g. empty <button>, <form>), so this is a reading aid only;
    the exact published body is the .html sibling."""
    p = subprocess.run(["pandoc", "-f", "html", "-t", PANDOC_FIDELITY, "--wrap=none"],
                       input=rendered, capture_output=True, text=True, encoding="utf-8", check=True)
    return p.stdout.strip() + "\n"

def fence_for(text):
    n = 3
    while chr(96) * n in text: n += 1
    return chr(96) * n

def yq(s):
    return json.dumps("" if s is None else str(s), ensure_ascii=False)

def text_of(h):
    return htmlmod.unescape(re.sub(r"<[^>]+>", "", h or "")).strip()

def full_url(link):
    return SITE + link if link.startswith("/") else link

for d in ("posts", "pages"):
    os.makedirs(os.path.join(ROOT, "content", d), exist_ok=True)
index = []
for ep, items, typ in (("posts", posts, "post"), ("pages", pages, "page")):
    for it in items:
        name = f"{it['id']}-{safe_slug(it['slug'], it['id'])}"
        rendered = it["content"]["rendered"]
        with open(os.path.join(ROOT, "content", ep, name + ".html"), "w", encoding="utf-8", newline="") as f:
            f.write(rendered)
        md = pandoc_md(rendered)
        title = text_of(it["title"]["rendered"])
        fm = ["---", f"title: {yq(title)}", f"date: {yq(it['date'])}", f"date_gmt: {yq(it['date_gmt'])}",
              f"modified: {yq(it['modified'])}", f"modified_gmt: {yq(it['modified_gmt'])}", f"slug: {yq(it['slug'])}",
              f"original_url: {yq(full_url(it['link']))}", f"wp_type: {typ}", f"wp_id: {it['id']}",
              f"author: {yq(users.get(it['author'], {}).get('name', str(it['author'])))}", f"status: {yq(it['status'])}"]
        if typ == "post":
            fm.append("categories:" + ("" if it.get("categories") else " []"))
            for c in it.get("categories", []): fm.append(f"  - {yq(cats[c]['name'] if c in cats else str(c))}")
            fm.append("tags:" + ("" if it.get("tags") else " []"))
            for t in it.get("tags", []): fm.append(f"  - {yq(tags[t]['name'] if t in tags else str(t))}")
        else:
            fm.append(f"parent: {it.get('parent', 0)}")
            fm.append(f"menu_order: {it.get('menu_order', 0)}")
        fm.append(f"comment_status: {yq(it.get('comment_status'))}")
        fm.append(f"original_html_body: {yq(name + '.html')}")
        fm.append("exact_body: " + yq("the published HTML body is kept unchanged in " + name + ".html and repeated verbatim below"))
        fm.append("---")
        with open(os.path.join(ROOT, "content", ep, name + ".md"), "w", encoding="utf-8") as f:
            f.write("\n".join(fm) + "\n\n# " + title + "\n\n"
                    + "## Published body (exact HTML as returned by the WordPress REST API, interface markup included)\n\n"
                    + fence_for(rendered) + "html\n" + rendered.rstrip("\n") + "\n" + fence_for(rendered) + "\n\n"
                    + "## Markdown reading copy (derived by pandoc; not exact, see the HTML body above)\n\n" + md)
        index.append((typ, it["id"], it["date"], it["modified"], it["slug"], title, full_url(it["link"]),
                      f"content/{ep}/{name}.md", f"content/{ep}/{name}.html",
                      "; ".join(cats[c]["name"] for c in it.get("categories", []) if c in cats),
                      "; ".join(tags[t]["name"] for t in it.get("tags", []) if t in tags),
                      users.get(it["author"], {}).get("name", str(it["author"])), len(rendered)))

index.sort(key=lambda r: (r[0], r[2]))
with open(os.path.join(ROOT, "content", "index.tsv"), "w", encoding="utf-8") as f:
    f.write("# format: TIF-Delimited-Inventory-v0.1 (tab-separated, UTF-8, # header lines)\n")
    f.write(f"# title: Index of captured posts and pages from {HOST}\n")
    f.write("# columns: wp_type, wp_id, date (site local time), modified, slug, title, original_url, markdown_path, original_html_body_path, categories, tags, author, html_body_chars\n")
    f.write(f"# rows: {len(index)}\n")
    f.write("wp_type\twp_id\tdate\tmodified\tslug\ttitle\toriginal_url\tmarkdown_path\toriginal_html_body_path\tcategories\ttags\tauthor\thtml_body_chars\n")
    for r in index:
        f.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")

cs = sorted(comments, key=lambda c: c["date"])
lines = [f"# Comments on {HOST}", "",
         f"Public approved comments returned by the WordPress REST API ({len(cs)}). Commenter email addresses and IP addresses are not exposed by the public API and are not included. Gravatar avatar URLs are omitted.", ""]
for c in cs:
    tgt = ""
    if c["post"] in id_to_md:
        ep, name = id_to_md[c["post"]]; tgt = f" ([{ep[:-1]} {c['post']}]({ep}/{name}.md))"
    lines += [f"## Comment {c['id']} by {c['author_name']} on {c['date']}{tgt}", ""]
    if c.get("parent"): lines += [f"In reply to comment {c['parent']}.", ""]
    if c.get("author_url"): lines += [f"Author URL: {c['author_url']}", ""]
    lines += [pandoc_md(c["content"]["rendered"]).strip(), ""]
os.makedirs(os.path.join(ROOT, "content", "comments-html"), exist_ok=True)
with open(os.path.join(ROOT, "content", "comments.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
for c in cs:
    with open(os.path.join(ROOT, "content", "comments-html", f"comment-{c['id']}.html"), "w", encoding="utf-8", newline="") as f:
        f.write(c["content"]["rendered"])

def tsv(path, title, cols, rows):
    with open(path, "w", encoding="utf-8") as f:
        f.write("# format: TIF-Delimited-Inventory-v0.1 (tab-separated, UTF-8, # header lines)\n")
        f.write(f"# title: {title}\n# rows: {len(rows)}\n")
        f.write("\t".join(cols) + "\n")
        for r in rows: f.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")

tsv(os.path.join(ROOT, "content", "categories.tsv"), f"Categories on {HOST}",
    ["id", "name", "slug", "parent", "count", "description", "link"],
    [[c["id"], c["name"], c["slug"], c["parent"], c["count"], text_of(c.get("description", "")), full_url(c["link"])] for c in sorted(cats.values(), key=lambda c: c["id"])])
tsv(os.path.join(ROOT, "content", "tags.tsv"), f"Tags on {HOST}",
    ["id", "name", "slug", "count", "description", "link"],
    [[t["id"], t["name"], t["slug"], t["count"], text_of(t.get("description", "")), full_url(t["link"])] for t in sorted(tags.values(), key=lambda t: t["id"])])
tsv(os.path.join(ROOT, "content", "users.tsv"), f"Public author display names on {HOST} (avatar URLs omitted)",
    ["id", "display_name", "slug", "url", "description"],
    [[u["id"], u["name"], u["slug"], u.get("url", ""), u.get("description", "")] for u in sorted(users.values(), key=lambda u: u["id"])])
print("built", len(index), "items and", len(cs), "comments")
