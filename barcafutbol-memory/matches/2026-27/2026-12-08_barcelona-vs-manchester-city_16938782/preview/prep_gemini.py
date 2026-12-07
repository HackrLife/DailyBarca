import re,json,sys
s=open('draft.md').read()
fm,body=re.match(r'^---\n(.*?)\n---\n(.*)$',s,re.S).groups()
body=re.sub(r'\s*<!--.*?-->','',body,flags=re.S)
blocks=[b.strip() for b in body.split('\n\n') if b.strip()]
out=[];charts={}
i=0
while i<len(blocks):
    b=blocks[i]
    m=re.match(r'!\[.*?\]\(charts/(\d\d)-[^)]*\.png\)',b)
    if m:
        charts[m.group(1)]=b
        out.append(f'[[CHART {m.group(1)}]]')
    else: out.append(b)
    i+=1
json.dump({'fm':fm,'blocks':out,'charts':charts},open('verified_blocks.json','w'),ensure_ascii=False,indent=1)
open('gemini_in.md','w').write('\n\n'.join(out)+'\n')
print(len(out),len(charts),len(' '.join(out).split()))
