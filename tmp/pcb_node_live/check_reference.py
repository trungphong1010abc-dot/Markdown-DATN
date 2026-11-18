import json,math,collections
from pathlib import Path
j=json.loads((Path(__file__).parent/'reference.json').read_text())
def pointseg(p,a,b):
 dx=b[0]-a[0];dy=b[1]-a[1];den=dx*dx+dy*dy
 if den==0:return math.dist(p,a)
 t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/den))
 return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def segdist(a,b,c,d):
 if cross(a,b,c)*cross(a,b,d)<-1e-10 and cross(c,d,a)*cross(c,d,b)<-1e-10:return 0
 return min(pointseg(a,c,d),pointseg(b,c,d),pointseg(c,a,b),pointseg(d,a,b))
def rectdist(a,b,p):
 x=p['x'];y=p['y'];hw=p['hw'];hh=p['hh'];vs=[(x-hw,y-hh),(x+hw,y-hh),(x+hw,y+hh),(x-hw,y+hh)]
 if x-hw<=a[0]<=x+hw and y-hh<=a[1]<=y+hh:return 0
 if x-hw<=b[0]<=x+hw and y-hh<=b[1]<=y+hh:return 0
 return min(segdist(a,b,c,d) for c,d in zip(vs,vs[1:]+vs[:1]))
def local(a,b):return all(35<x<51.6 and 23.5<y<40.6 for x,y in [a,b])
segs=[];angles=[]
for r in j['routes']:
 for a,b in zip(r['points'],r['points'][1:]):
  if math.dist(a,b)<1e-7:continue
  dx=abs(b[0]-a[0]);dy=abs(b[1]-a[1])
  if min(dx,dy)>1e-5 and abs(dx-dy)>1e-5:angles.append((a,b))
  segs.append(dict(a=a,b=b,net=r['net'],layer=r['layer'],w=r['w']))
viol=[];shorts=[];padviol=[];via_viol=[];drill_viol=[]
for i,s in enumerate(segs):
 for t in segs[i+1:]:
  if s['layer']!=t['layer'] or s['net']==t['net']:continue
  if max(min(s['a'][0],s['b'][0]),min(t['a'][0],t['b'][0]))>min(max(s['a'][0],s['b'][0]),max(t['a'][0],t['b'][0]))+1:continue
  if max(min(s['a'][1],s['b'][1]),min(t['a'][1],t['b'][1]))>min(max(s['a'][1],s['b'][1]),max(t['a'][1],t['b'][1]))+1:continue
  gap=segdist(s['a'],s['b'],t['a'],t['b'])-(s['w']+t['w'])/2
  req=.22 if local(s['a'],s['b']) and local(t['a'],t['b']) else .254
  if gap<req-.002:viol.append((j['netnames'][s['net']],j['netnames'][t['net']],round(gap,4),s['a'],s['b'],t['a'],t['b']))
  if gap<-.001:shorts.append(viol[-1])
 for p in j['pads']:
  if p['net']==s['net'] or (s['layer']==1 and not p['hole']):continue
  gap=rectdist(s['a'],s['b'],p)-s['w']/2
  req=.22 if p['ref']=='U2' else .254
  if gap<req-.003:padviol.append((j['netnames'][s['net']],p['ref']+'.'+p['pin'],round(gap,4),s['a'],s['b']))
for v in j['vias']:
 for p in j['pads']:
  d=rectdist((v['x'],v['y']),(v['x'],v['y']),p)-v['d']/2
  if d<.254-.003:drill_viol.append(('via-pad',v['x'],v['y'],p['ref']+'.'+p['pin'],round(d,4)))
 for u in j['vias']:
  if u is v:continue
  d=math.hypot(u['x']-v['x'],u['y']-v['y'])-(u['hole']+v['hole'])/2
  if d<.254-.003:drill_viol.append(('via-hole',v['x'],v['y'],u['x'],u['y'],round(d,4)))
 for s in segs:
  if s['net']==v['net']:continue
  gap=pointseg((v['x'],v['y']),s['a'],s['b'])-v['d']/2-s['w']/2
  if gap<.254-.003:via_viol.append((j['netnames'][v['net']],j['netnames'][s['net']],round(gap,4),(v['x'],v['y'])))
print('Segments',len(segs),'angles not axis/45',len(angles),'trace clearance',len(viol),'shorts',len(shorts),'pad clearance',len(padviol),'via clearance',len(via_viol),'drill',len(drill_viol))
for title,v in [('TRACE',viol),('SHORT',shorts),('PAD',padviol),('VIA',via_viol),('DRILL',drill_viol)]:
 print(title, v[:12])
(Path(__file__).parent/'geometric_check.json').write_text(json.dumps(dict(angles=angles,traces=viol,shorts=shorts,pads=padviol,vias=via_viol,drills=drill_viol),indent=2))
