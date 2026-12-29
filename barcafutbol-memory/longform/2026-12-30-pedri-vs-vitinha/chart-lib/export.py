"""draft.md -> pedri-vs-vitinha-comparison.md (frontmatter) + pedri-vs-vitinha-comparison.html (Ghost fragment).
Strips trace comments; plain text identical in both."""
import re, os, html, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "final.md"), encoding="utf-8").read()
src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
lines = src.split("\n")
title = lines[0].lstrip("# ").strip()
stand = next(l for l in lines if l.startswith("**Standfirst:**")).replace("**Standfirst:**", "").strip()
body_lines = [l for l in lines[1:] if not l.startswith("**Standfirst:**")]
body = "\n".join(body_lines).strip()
body = re.sub(r"\n{3,}", "\n\n", body)
body = "\n".join(l.rstrip() for l in body.split("\n"))
meta_title = "Pedri vs Vitinha: who controls more of a match?"
meta_desc = "Vitinha completes 31 more passes per 90 than Pedri. Per 90 data on how each controls a match, and why Barça should not turn one into the other."
assert len(meta_title) <= 60 and len(meta_desc) <= 155, (len(meta_title), len(meta_desc))
fm = ["---", f"title: {json.dumps(title, ensure_ascii=False)}", f"subtitle: {json.dumps(stand, ensure_ascii=False)}",
      f"meta_title: {json.dumps(meta_title, ensure_ascii=False)}", f"meta_description: {json.dumps(meta_desc, ensure_ascii=False)}",
      "slug: pedri-vs-vitinha-comparison", "date: 2026-12-30", "author: Dev Das",
      'tags: ["Profile", "LaLiga", "Champions League", "Pedri", "Vitinha", "Rodri", "Hansi Flick", "Luis Enrique"]', "---", "", ""]
open(os.path.join(ROOT, "pedri-vs-vitinha-comparison.md"), "w", encoding="utf-8").write("\n".join(fm) + body + "\n")

def inline(t):
    out, pos = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", t):
        out.append(html.escape(t[pos:m.start()], quote=False))
        out.append(f'<a href="{html.escape(m.group(2))}">{html.escape(m.group(1), quote=False)}</a>')
        pos = m.end()
    out.append(html.escape(t[pos:], quote=False))
    return "".join(out)

blocks = [b.strip() for b in body.split("\n\n") if b.strip()]
H = []
for b in blocks:
    if b.startswith("## "):
        H.append(f"<h2>{inline(b[3:])}</h2>")
    elif b.startswith("!["):
        m = re.match(r"!\[(.*?)\]\((.*?)\)\n\*(.*)\*$", b, flags=re.S)
        assert m, b[:60]
        H.append(f'<figure>\n  <img src="{m.group(2)}" alt="{html.escape(m.group(1))}">\n  <figcaption>{inline(m.group(3))}</figcaption>\n</figure>')
    else:
        H.append(f"<p>{inline(b)}</p>")
open(os.path.join(ROOT, "pedri-vs-vitinha-comparison.html"), "w", encoding="utf-8").write("\n".join(H) + "\n")

# parity check: plain text
def md_plain(t):
    t = re.sub(r"!\[(.*?)\]\((.*?)\)\n\*(.*?)\*", r"\1 \3", t, flags=re.S)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"^## ", "", t, flags=re.M)
    return " ".join(t.split())
def html_plain(t):
    t = re.sub(r'<img src="[^"]*" alt="([^"]*)">', lambda m: html.unescape(m.group(1)) + " ", t)
    t = re.sub(r"</?a[^>]*>", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return " ".join(html.unescape(t).split())
a, b = md_plain(body), html_plain("\n".join(H))
print("parity", a == b)
words = [x for x in blocks if not x.startswith("## ") and not x.startswith("![")]
print("body words", len(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", " ".join(words)).split()))
print("title", title); print("stand", stand); print(len(meta_title), len(meta_desc))
if a != b:
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y: print(repr(a[i-60:i+60])); print(repr(b[i-60:i+60])); break
