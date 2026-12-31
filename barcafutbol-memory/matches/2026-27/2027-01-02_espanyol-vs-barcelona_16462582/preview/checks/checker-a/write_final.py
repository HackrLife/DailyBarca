import re
g=lambda p:[l for l in open(p).read().split('\n') if l.startswith('![') or re.match(r'\*[^*].*\*$',l)]
q=lambda p:set(re.findall(r'"([^"]{25,})"',re.sub(r'^---.*?\n---','',re.sub(r'<!--.*?-->','',open(p).read(),flags=re.S),flags=re.S)))
D=lambda f:'preview/'+f
print('alt+caption lines identical to round 1 draft:',g(D('draft.md'))==g(D('final.md')),len(g(D('final.md'))))
print('quotes identical to pre-Gemini:',q(D('checks/verified-pre-gemini.md'))==q(D('final.md')),len(q(D('final.md'))))
th="""P1 Saturday 21:00, matchday 18
P1 unbeaten in seven league games
P1 three conceded in them
P1 8 of 17 after the 75th minute
P1 Barça 16 of 71, their best block
P2 6 games and 10 games
P2 points 0.80 to 1.67
P2 goals conceded 1.40 to 0.50
P2 xG conceded 1.42 to 1.13
P2 possession 46% to 56%
P2 nearly two thirds (64.3%)
P2 a fifth (20.3%)
P3 gap mostly the goalkeeper: over Sarabia's six, goals prevented 2.18 of the 3.78 between xG conceded and goals conceded (58%)
P3 10 league games
P3 86.3% saved
P3 7 conceded from 11.1 xG on target
P3 5 clean sheets
P3 Roberto 9 of 19
P3 Expósito leads key passes, 29; injured
P4 Lamine back from hamstring injury
P4 Hartman left-back in the back three
P4 4.58 dribbles, 52.7%
P4 2.04 tackles, 43.5%
P5 Gerard Martín suspended
P5 De Jong, Christensen, Bardghji out
P5 Joan García, mask on Thursday, decision after Friday (AS)
P5 left-back between Cancelo, Espart, Balde
P5 predicted line-ups, FútbolFantasy, not confirmed
P6 last five won; last ten unbeaten, 7W 3D
P6 86th and 90th last January in Cornellà
P6 Real Madrid 90th, Atlético 89th this season
P6 Sporting Gijón, Copa, 7 January""".split('\n')
new="""Five of those eight came at home: home 76-90 conceded 5 of 8
Sarabia has met nobody above sixth: opponents 13th, 6th, 16th, 9th, 17th, 15th in the current table
LaLiga's top scorer: Raphinha 24, Mbappé next on 17 (28 Dec pool)
All ten of Fermín's goals from inside the box
Winner at Villarreal (60', 1-0) and opener at Valencia (9'), both Zaragoza assists
Barça kept winning without him: Lamine missed three league games; Barça lost only one all season; Real Sociedad 3-0 confirmed without him""".split('\n')
art=127;ae=1;au=2;n=796+art+len(th)
o=f"""# Check A, round 2: final.md, thread.md, chart-data

Checked {n} items: 796 chart-data comparisons with raw (01-14, including rebuilt 07, 09, 10, 11; all passed), {art} claims in final.md ({art-ae-au} passed, {ae} error, {au} unverifiable) and {len(th)} in thread.md (all passed).

No wrong number, name, minute or quote. All six round 1 errors are fixed. Alt text and captions are the same as in round 1, and the quotes are the same as in verified-pre-gemini.md. PNGs were not opened.

## Open errors

1. **“The five played in Cornellà have been tighter: three wins and two draws, both of them 2-2, though Barça have also struck after the 85th minute in both derbies of 2026.”**
   - The polish joined two sentences. It now reads as if both 2026 derbies were in Cornellà. Only 3 January was (86', 90'); 11 April was at Camp Nou (87', 89').
   - Fix: end the sentence at “both of them 2-2.” Then: “Barça have also scored after the 85th minute in both derbies of 2026, home and away.”

## Unverifiable

1. “a chorus of whistles” for Joan García: search snippet only (sweep #61).
2. Fermín “likes nothing better than arriving late into a gap like that one”: opinion; raw shows only that all ten goals came from inside the box.

## New or changed claims, all passed

"""+'\n'.join('- '+x for x in new)+"\n\n## Thread claims, all passed\n\n"+'\n'.join(f'{i}. {x}' for i,x in enumerate(th,1))+'\n'
open(D('check-a-final.md'),'w').write(o);print(n,len(th))
