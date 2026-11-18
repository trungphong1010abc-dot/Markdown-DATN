from pathlib import Path
import json,math,collections
work=Path(__file__).parent;j=json.loads((work/'reference.json').read_text());gnd=j['netnames'].index('GND');G=.1;NX=801;NY=601;N=NX*NY;blocked=bytearray(N)
def disk(x,y,r):
 for yy in range(max(0,int((y-r)/G)-1),min(NY,int((y+r)/G)+2)):
  for xx in range(max(0,int((x-r)/G)-1),min(NX,int((x+r)/G)+2)):
   if (xx*G-x)**2+(yy*G-y)**2<=r*r:blocked[yy*NX+xx]=1
for y in range(NY):
 for x in range(NX):
  if x<5 or x>795 or y<5 or y>595:blocked[y*NX+x]=1
for r in j['routes']:
 if r['layer']!=1 or r['net']==gnd:continue
 for a,b in zip(r['points'],r['points'][1:]):
  steps=max(1,int(math.dist(a,b)/.05))
  for n in range(steps+1):
   f=n/steps;disk(a[0]+f*(b[0]-a[0]),a[1]+f*(b[1]-a[1]),r['w']/2+.254)
for v in j['vias']:
 if v['net']!=gnd:disk(v['x'],v['y'],v['d']/2+.254)
for p in j['pads']:
 if not p['hole'] or p['net']==gnd:continue
 for yy in range(max(0,int((p['y']-p['hh']-.254)/G)-1),min(NY,int((p['y']+p['hh']+.254)/G)+2)):
  for xx in range(max(0,int((p['x']-p['hw']-.254)/G)-1),min(NX,int((p['x']+p['hw']+.254)/G)+2)):
   dx=max(abs(xx*G-p['x'])-p['hw'],0);dy=max(abs(yy*G-p['y'])-p['hh'],0)
   if dx*dx+dy*dy<=.254**2:blocked[yy*NX+xx]=1
seen=bytearray(N);seed=6*NX+6;q=collections.deque([seed]);seen[seed]=1;count=0
while q:
 i=q.popleft();count+=1;x=i%NX;y=i//NX
 for ni in [i-1 if x>0 else -1,i+1 if x<NX-1 else -1,i-NX if y>0 else -1,i+NX if y<NY-1 else -1]:
  if ni>=0 and not blocked[ni] and not seen[ni]:seen[ni]=1;q.append(ni)
missing=[]
for v in j['vias']+[p for p in j['pads'] if p['hole']]:
 if v['net']==gnd:
  i=round(v['y']/G)*NX+round(v['x']/G)
  if not seen[i]:missing.append((v.get('ref','via'),v['x'],v['y']))
print('Main ground plane sampled cells:',count,'ground contacts outside main plane:',missing)
(work/'plane_check.json').write_text(json.dumps(dict(main_cells=count,missing_ground=missing)))
