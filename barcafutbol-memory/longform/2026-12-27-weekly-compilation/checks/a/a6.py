import re,collections
C=collections.Counter
d=re.sub(r' *<!--.*?-->','',open('draft.md').read(),flags=re.S); f=open('final.md').read()
for n,p in dict(numbers=r"\d[\d.,:-]*\d|\d",quotes=r'"[^"]+"',urls=r'https?://\S+',images=r'!\[.*?\]\(.*?\)',headings=r'(?m)^#+ .*$',captions=r'(?m)^\*[^*].*\*$',numberwords=r'(?i)\b(?:two|three|four|five|six|seven|eight|nine|ten|half|third|fifth|tenth|once|every|only|most|lowest)\b',names=r"\b[A-ZÀ-Ý][\wÀ-ÿ'’]+").items():
    a,b=C(re.findall(p,d)),C(re.findall(p,f)); print(n,sum(a.values()),sum(b.values()),'removed',dict(a-b),'added',dict(b-a))
print('dash',re.findall('[—–]',f),'provider',re.findall('(?i)sofascore|according to|opta',f),'comments',f.count('<!--'))
