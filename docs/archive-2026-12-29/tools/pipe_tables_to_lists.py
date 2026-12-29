#!/usr/bin/env python3
"""Convert Markdown pipe tables that appear as literal text inside posts (pasted chat output)
into nested lists, so no .md file contains a Markdown pipe table. The original text stays in the .html sibling.
Handles pandoc escaping (\| \* \\ at line ends). A table is a header line containing '|', followed by a
separator line made of dashes or box-drawing lines and '|', followed by rows containing '|'.
Fenced code blocks are left alone. Usage: python3 tools/pipe_tables_to_lists.py [CONTENT_DIR]"""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "content")
SEP = re.compile(r"^\s*\|?[\s\-\u2010-\u2015\u2500-\u257F:|]+\|?\s*$")
ESC = re.compile(r"\\([\\`*_{}\[\]()#+\-.!|>~^])")

def unescape(s):
    return ESC.sub(lambda m: m.group(1), s)

def norm_line(line):
    s = line.strip()
    if s.endswith("\\"):
        s = s[:-1].strip()
    return unescape(s)

def cells(line):
    s = norm_line(line)
    if s.startswith("|"): s = s[1:]
    if s.endswith("|"): s = s[:-1]
    return [c.strip() for c in s.split("|")]

def is_row(line):
    return norm_line(line).count("|") >= 2

def is_fence(line):
    s = line.strip()
    return s.startswith(chr(96) * 3) or s.startswith("~~~")

def convert(text):
    lines = text.split("\n")
    out = []; i = 0; in_code = False; n = 0
    while i < len(lines):
        l = lines[i]
        if is_fence(l):
            in_code = not in_code; out.append(l); i += 1; continue
        if (not in_code and is_row(l) and i + 1 < len(lines) and "|" in lines[i+1]
                and SEP.match(norm_line(lines[i+1]))
                and re.search(r"[\-\u2010-\u2015\u2500-\u257F]", lines[i+1])):
            header = cells(l)
            j = i + 2; rows = []
            while j < len(lines) and is_row(lines[j]) and not is_fence(lines[j]):
                rows.append(cells(lines[j])); j += 1
            for r_i, row in enumerate(rows, 1):
                out.append(f"- Row {r_i}:")
                for c_i, c in enumerate(row):
                    h = header[c_i] if c_i < len(header) and header[c_i] else f"Column {c_i+1}"
                    out.append(f"    - {h}: {c}")
            n += 1
            i = j; continue
        out.append(l); i += 1
    return "\n".join(out), n

if __name__ == "__main__":
    total = 0
    for f in sorted(glob.glob(os.path.join(CONTENT, "**", "*.md"), recursive=True)):
        t = open(f, encoding="utf-8").read()
        t2, n = convert(t)
        if n:
            open(f, "w", encoding="utf-8").write(t2); total += n
            print("converted", n, os.path.relpath(f, ROOT))
    print("tables converted", total)
