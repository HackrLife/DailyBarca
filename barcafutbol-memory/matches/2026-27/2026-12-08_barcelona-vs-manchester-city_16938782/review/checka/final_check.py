"""Checker A (final): final.md vs the verified draft.md: every number token, image line, caption and heading must match;
then re-run the raw recompute (draft_check.py / charts_check.py)."""
import re, collections, subprocess, os
H = os.path.dirname(os.path.abspath(__file__))
def vis(p):
    s = open(os.path.join(H, "..", p)).read()
    if s.startswith("---\n"): s = s.split("\n---\n", 1)[1]
    return re.sub(r"<!--.*?-->", "", s, flags=re.S)
d, f = vis("draft.md"), vis("final.md")
num = lambda t: collections.Counter(re.findall(r"[-+]?\d+(?:\.\d+)?'?", re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)))
nd, nf = num(d), num(f)
print("numbers only in draft:", dict(nd - nf)); print("numbers only in final:", dict(nf - nd))
imgs = lambda t: re.findall(r"!\[[^\]]*\]\([^)]*\)\n\*[^\n]*\*", t)
print("image+caption blocks identical:", imgs(d) == imgs(f), len(imgs(f)))
hd = lambda t: re.findall(r"^#{1,2} .*$", t, re.M)
print("headings identical:", hd(d) == hd(f), len(hd(f)))
names = ["Raphinha","Haaland","Olmo","Adeyemi","Rodri","Fermín","Gordon","Bernal","Semenyo","Cherki","Lewis","Doku","Nunes","Enzo","O'Reilly","Anderson","Donnarumma","Joan García","Bouaddi","Khusanov","Ndiaye","Lamine Yamal","Pedri","Frenkie de Jong","Maresca","Flick","Goal","EFE","Málaga","Spotify Camp Nou"]
print("name count diffs:", {n: (d.count(n), f.count(n)) for n in names if (d.count(n) > 0) != (f.count(n) > 0)})
print("sofascore:", f.lower().count("sofascore"), "| quotes marks around speech:", len(re.findall(r'(said|told)[^.]*"', f)))
for s in ("draft_check.py", "charts_check.py"):
    print(subprocess.run(["python3", os.path.join(H, s)], capture_output=True, text=True).stdout.strip().splitlines()[-1])
