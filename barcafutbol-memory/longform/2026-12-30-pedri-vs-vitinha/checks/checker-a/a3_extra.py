import json
h=json.load(open('raw/pedri-lastmatches-heatmap.json'))['items'][0]['seasonHeatmap']['points']
v=json.load(open('raw/vitinha-ligue1-2627-heatmap-full.json'))['items'][0]['seasonHeatmap']['points']
import math
for n,pt in(('P',h),('V',v)):
  for s in(3,5,8):
    f=lambda x,y:sum(q['count']*math.exp(-(((q['x']-x)*1.05)**2+((q['y']-y)*.68)**2)/(2*s*s)) for q in pt)
    print(n,'sigma m',s,'densest x,y (y>66.7=left lane)',max((f(x,y),x,y) for x in range(20,90,2) for y in range(4,98,2))[1:])
# points per 5-minute: percentiles, exact
for f,name in((7,'07-percentiles'),(10,'10-two-meetings')):print(json.load(open(f'chart-data/{name}.json')))
# PSG league table / possession fields
d=json.load(open('raw/ligue1-teams-standings.json'))
print(str(d)[:300])
