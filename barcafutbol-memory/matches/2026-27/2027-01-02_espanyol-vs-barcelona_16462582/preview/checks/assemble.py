"""final body = Gemini parts (saved verbatim in gemini-raw.md) + reconciliation edits + chart blocks. Compares numbers, links, quotes with the verified text."""
import re, json, collections
g=open('preview/gemini-raw.md').read().strip(); v=open('preview/checks/verified-pre-gemini.md').read(); B=json.load(open('preview/checks/chart-blocks.json'))
R=[("Joan García, back at his old ground to a chorus of whistles, was","Joan García, back at his old ground, was"),("both of them 2-2, though Barça have also struck after the 85th minute in both derbies of 2026.","both of them 2-2. Barça have also struck after the 85th minute in both derbies of 2026, home and away."),
("on the opening day, before drawing four and losing three of the seven since","on the opening day, and have drawn four and lost three of the seven since"),
("a listed right winger expected to operate on the left","listed as a right winger but expected on the left"),("Cancelo brings nearly two","Cancelo offers nearly two"),("What has changed beyond doubt is","What has changed most clearly is"),
("Their winning run now stretches","Barça's winning run now stretches"),
("go to work.\n\nThen comes the clock.\n","go to work. There is a second kind of space too, the one that opens when legs go.\n"),
("desperate to play this one.\n\nSomeone still has to supply him, and that task has grown harder.\n","desperate to play this one. Someone still has to supply him, though, and that task has grown harder.\n"),
("excuses or whatever.\"\n\nLeft-back remains a genuine three-way choice.\n","excuses or whatever.\"\n\nLeft-back is the other open place, and three men have a case.\n"),
("So has he genuinely built a better defence, or has fortune lent a hand?","So has he really built a better defence, or has he been lucky?"),
("a sharp weapon to introduce in the 65th minute","a fine thing to bring on in the 65th minute"),("He logs 3.5","He makes 3.5"),("He accounts for nine","He has nine"),
("has struck in three","has scored in three"),("squeezes nine goals from so little","gets nine goals from so little"),
("the side that delivers the bill","the side that sends the bill"),("he relishes nothing more than","he likes nothing better than"),("which is precisely the territory where Lamine Yamal and Jules Koundé go to work","which is exactly where Lamine Yamal and Jules Koundé go to work")]
for a,b in R:
    if a not in g: print('MISS',a[:50])
    g=g.replace(a,b)
C=collections.Counter; f=lambda p,t:C(re.findall(p,re.sub(r'\]\(.*?\)',']',t)))
print('numbers',f(r'\d[\d.,-]*\d|\d',v)-f(r'\d[\d.,-]*\d|\d',g),f(r'\d[\d.,-]*\d|\d',g)-f(r'\d[\d.,-]*\d|\d',v))
print('links',C(re.findall(r'\]\((.*?)\)',v))==C(re.findall(r'\]\((.*?)\)',g)),'quotes',C(re.findall(r'"[^"]+"',v))==C(re.findall(r'"[^"]+"',g)),'charts',re.findall(r'CHART (\d\d)',g)==[f'{i:02d}' for i in range(1,15)])
nm=lambda t:C(re.findall(r'\b[A-ZÁÉÍÓÚÑ][\wáéíóúñçèàćš]+',t)); print('names lost',set(nm(v))-set(nm(g)),'new',set(nm(g))-set(nm(v)))
for k,b in B.items(): g=g.replace(k,b)
fm=open('preview/draft.md').read().split('---\n')[1]
open('preview/final.md','w').write('---\n'+fm+'---\n\n---\n\n'+g+'\n')
