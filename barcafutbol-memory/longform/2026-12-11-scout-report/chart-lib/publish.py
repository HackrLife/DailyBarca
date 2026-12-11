"""draft.md -> <slug>.md (frontmatter, trace comments stripped) and <slug>.html (Ghost fragment)."""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "thom-van-bergen-scout-report"
src = open(os.path.join(ROOT, "final.md" if os.path.exists(os.path.join(ROOT, "final.md")) else "draft.md"), encoding="utf-8").read()

title = re.search(r"^# (.+)$", src, re.M).group(1).strip()
stand = re.search(r"^\*\*Standfirst:\*\* (.+)$", src, re.M).group(1).strip()
body = src.split("\n", 1)[1]
body = re.sub(r"^\*\*Standfirst:\*\*.*$", "", body, flags=re.M)
body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
body = re.sub(r"[ \t]+\n", "\n", body)
body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"

FM = f'''---
title: "{title}"
subtitle: "{stand}"
custom_excerpt: "Barça have one senior specialist No.9 and a winger turning 30 doing the scoring. A screen of 133 strikers in six feeder leagues finds Groningen's Thom van Bergen: elite pressing, 4.60 shots per 90, and a finishing record that keeps him one to watch."
meta_title: "Thom van Bergen scout report: the pressing No.9 Barça should watch"
meta_description: "133 strikers, six leagues, one name: Groningen's Thom van Bergen, 22. His pressing, shots, heatmap, finishing audit and fit next to Raphinha and Gabriel Jesus."
slug: {SLUG}
date: 2026-12-11
author: Dev Das
tags: [Scouting, Eredivisie, FC Groningen, Thom van Bergen, Gabriel Jesus, Raphinha, Oumar Diakité, Steve Ngoura, Artem Stepanov, Nicolò Tresoldi]
---

'''
open(os.path.join(ROOT, SLUG + ".md"), "w", encoding="utf-8").write(FM + body)


def inline(t):
    out, last = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\((https?://[^)]+)\)", t):
        out.append(html.escape(t[last:m.start()], quote=False))
        out.append(f'<a href="{html.escape(m.group(2))}">{html.escape(m.group(1), quote=False)}</a>')
        last = m.end()
    out.append(html.escape(t[last:], quote=False))
    s = "".join(out)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


blocks = [b.strip() for b in body.split("\n\n") if b.strip()]
H = []
for b in blocks:
    m = re.match(r"^!\[(.*?)\]\((.*?)\)\n\*(.*)\*$", b, re.S)
    if m:
        H.append(f'<figure>\n  <img src="{m.group(2)}" alt="{html.escape(m.group(1))}">\n'
                 f'  <figcaption>{inline(m.group(3))}</figcaption>\n</figure>')
    elif b.startswith("## "):
        H.append(f"<h2>{inline(b[3:])}</h2>")
    else:
        H.append(f"<p>{inline(' '.join(b.splitlines()))}</p>")
open(os.path.join(ROOT, SLUG + ".html"), "w", encoding="utf-8").write("\n".join(H) + "\n")
words = len(re.sub(r"!\[.*?\]\(.*?\)", "", body).split())
print("body words (incl. captions)", words, "| figures", sum(1 for h in H if h.startswith("<figure")))
