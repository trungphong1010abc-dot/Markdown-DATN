import json,copy
from pathlib import Path
p=Path('tmp/pcb_three_views_v3/reference.json')
j=json.loads(p.read_text(encoding='utf-8'))
assert j['placement']['J2'][2]==90
before=copy.deepcopy(j)
j['placement']['J2'][2]=270
for pad in j['pads']:
 if pad['ref']=='J2':
  pad['x']=148-pad['x'];pad['y']=48-pad['y'];pad['angle']=(pad['angle']+180)%360
for s in j['silk']:
 if s['ref']=='J2':
  for k in ['a','b']:s[k]=[148-s[k][0],48-s[k][1]]
# Only replace the terminal branch to J2.1; all other routes stay identical.
assert j['routes'][234]['net']==9
j['routes'][234]['points']=[[70,20],[71.3,20],[72,19.3]]
j['vias'].append(dict(x=72,y=19.3,net=9,d=1.27,hole=.7112))
j['routes'].append(dict(net=9,layer=1,points=[[72,19.3],[72,27],[74,29]],w=.254))
assert all(a==b for a,b in zip(before['pads'],j['pads']) if a['ref']!='J2')
assert all(a==b for a,b in zip(before['silk'],j['silk']) if a['ref']!='J2')
assert all(a==b for i,(a,b) in enumerate(zip(before['routes'],j['routes'])) if i!=234)
p.write_text(json.dumps(j,ensure_ascii=False),encoding='utf-8')
print('Only J2 placement/pads/silk and its terminal branch changed.')
