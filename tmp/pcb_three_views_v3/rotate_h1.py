import json, math
from pathlib import Path
p=Path(__file__).with_name('reference.json')
j=json.loads(p.read_text(encoding='utf-8'))
assert j['placement']['H1']==[58,49,0], 'H1 already rotated or changed'
cx,cy=63.08,49
for pad in j['pads']:
    if pad['ref']=='H1':
        pad['x']=round(2*cx-pad['x'],8)
        pad['y']=round(2*cy-pad['y'],8)
        pad['angle']=(pad['angle']+180)%360
for line in j['silk']:
    if line['ref']=='H1':
        for key in ['a','b']:
            x,y=line[key];line[key]=[2*cx-x,2*cy-y]
j['placement']['H1']=[68.16,49,180]
def close(a,b):return math.dist(a,b)<.001
for r in j['routes']:
    if r.get('stub') and any(close(r['points'][0],[x,49]) for x in [68.16,65.62]):
        if r['net']==17:r['points']=[[58,49],[58,49]]
        if r['net']==10:r['points']=[[60.54,49],[60.54,49]]
    elif r['net']==17 and r['layer']==0 and close(r['points'][0],[48.5,49]):
        r['points']=[[48.5,49],[58,49]]
    elif r['net']==23 and r['layer']==1 and close(r['points'][0],[53.2,47.3]):
        # Reuse this existing through via; only the H1 branch changes layer.
        r['layer']=0
        r['points']=[[53.2,47.3],[55.5,45],[64.16,45],[68.16,49]]
    elif r['net']==10 and r['layer']==1 and close(r['points'][0],[50.9,47.3]):
        r['points']=[[50.9,47.3],[51.6,47.3],[54.5,50.2],[59.34,50.2],[60.54,49]]
p.write_text(json.dumps(j,ensure_ascii=False),encoding='utf-8')
