import sys, os, json, math, struct, heapq, time, collections
from pathlib import Path

WORK=Path(__file__).parent
CACHE=Path(os.environ['TEMP'])/'codex_altium_reference'
sys.path.insert(0,str(CACHE))
from read_cfb import read_cfb
SOURCE=Path(r'D:\OBSIDIAN\Obsidian_Embedded\ĐATN\File_Codex\output\pcb_node_design\NODE_Phong_Ha.PcbDoc')
streams=read_cfb(SOURCE)
UNIT=.0254/10000
def props(data):
    pos=0; result=[]
    while pos<len(data):
        n=struct.unpack_from('<I',data,pos)[0];pos+=4
        result.append(dict(x.split('=',1) for x in data[pos:pos+n].decode('cp1252',errors='replace').rstrip('\0').split('|') if '=' in x));pos+=n
    return result
components=props(streams['Components6/Data']); nets=props(streams['Nets6/Data'])
netnames=[n['NAME'] for n in nets]; GND=netnames.index('GND')
placement={
 'J1':(8,49,90),'U1':(22,48,0),'C1':(15.5,54,0),'C19':(17,43,0),'C2':(29,48,0),
 'P1':(6,32,90),'R2':(11,29.5,180),'U3':(17,32,0),'C13':(22,36,0),
 'R4':(24,27,0),'R5':(24,24,0),'R3':(24,32,0),'C12':(29,24,0),
 'D1':(6,12,90),'U4':(12.5,12,0),'R6':(9,15,0),'C15':(9,17,0),'C14':(18,16,0),
 'R11':(22,14,0),'C17':(26,11,90),'R12':(29,14,0),'C18':(35,26,0),
 'U2':(43.05,32.05,0),'Y1':(29,33,0),'C8':(25.3,35,0),'C11':(29.4,28.5,90),
 'C3':(49,22,90),'C4':(55,36,0),'C5':(39,43,90),'C9':(49,42,0),
 'C6':(36.8,23,270),'C10':(32,23,270),'R1':(44,40,90),'C7':(35,40,0),
 'BT1':(45,49,0),'H1':(58,49,0),
 'U5':(64,24,0),'J2':(74,24,90),'C16':(69,29,0),'R7':(59,21,90),
 'R9':(70,21.5,270),'R8':(69,16,90),'R10':(74,14,90),
}
assert set(placement)=={c['SOURCEDESIGNATOR'] for c in components}
def origin(c):return float(c['X'].replace('mil',''))*.0254,float(c['Y'].replace('mil',''))*.0254,float(c['ROTATION'])
def transform(c,x,y):
    ox,oy,old=origin(c);nx,ny,ang=placement[c['SOURCEDESIGNATOR']]
    a=math.radians(ang-old);dx=x-ox;dy=y-oy
    return nx+dx*math.cos(a)-dy*math.sin(a),ny+dx*math.sin(a)+dy*math.cos(a)
pads=[];data=streams['Pads6/Data'];pos=0
while pos<len(data):
    assert data[pos]==2;pos+=1;subs=[]
    for k in range(6):
        n=struct.unpack_from('<I',data,pos)[0];pos+=4;subs.append(data[pos:pos+n]);pos+=n
    d=subs[4];ci=struct.unpack_from('<H',d,7)[0];ni=struct.unpack_from('<H',d,3)[0]
    x,y=struct.unpack_from('<ii',d,13);sx,sy=struct.unpack_from('<ii',d,21)
    x,y=transform(components[ci],x*UNIT,y*UNIT)
    angle=(struct.unpack_from('<d',d,52)[0]+placement[components[ci]['SOURCEDESIGNATOR']][2]-origin(components[ci])[2])%360
    pads.append(dict(id=len(pads),pin=subs[0][1:1+subs[0][0]].decode('cp1252'),comp=ci,ref=components[ci]['SOURCEDESIGNATOR'],net=ni,netname=netnames[ni] if ni<len(nets) else 'NC',x=x,y=y,w=sx*UNIT,h=sy*UNIT,hole=struct.unpack_from('<i',d,45)[0]*UNIT,angle=angle,layer=d[0],shape=d[49]))
silk=[];data=streams['Tracks6/Data'];pos=0
while pos<len(data):
    assert data[pos]==4;pos+=1;n=struct.unpack_from('<I',data,pos)[0];pos+=4;d=data[pos:pos+n];pos+=n
    ci=struct.unpack_from('<H',d,7)[0]
    if ci>=len(components) or d[0] not in [33,34]:continue
    x,y,xx,yy,w=struct.unpack_from('<iiiii',d,13)
    a=transform(components[ci],x*UNIT,y*UNIT);b=transform(components[ci],xx*UNIT,yy*UNIT)
    silk.append(dict(ref=components[ci]['SOURCEDESIGNATOR'],a=a,b=b,w=w*UNIT))

# The reference preserves every pad's geometry and pin-to-net assignment.
# Only placement and routing are new. Original Altium files are read-only.
for p in pads:
    a=math.radians(p['angle']);p['hw']=abs(math.cos(a))*p['w']/2+abs(math.sin(a))*p['h']/2;p['hh']=abs(math.sin(a))*p['w']/2+abs(math.cos(a))*p['h']/2
assert all(.5<p['x']-p['hw'] and p['x']+p['hw']<79.5 and .5<p['y']-p['hh'] and p['y']+p['hh']<59.5 for p in pads)

GRID=.1; NX=801;NY=601;N=NX*NY;WIDTH=.254;CLEAR=.254;VD=1.27;VH=.7112
occ=[bytearray(N),bytearray(N)]; via_static=bytearray(N)
def idx(x,y):return int(round(y/GRID))*NX+int(round(x/GRID))
def xy(i):return (i%NX)*GRID,(i//NX)*GRID
def mark_disk(arr,x,y,r,value):
    x0=max(0,int((x-r)/GRID)-1);x1=min(NX-1,int((x+r)/GRID)+1);y0=max(0,int((y-r)/GRID)-1);y1=min(NY-1,int((y+r)/GRID)+1)
    for yy in range(y0,y1+1):
        dy=yy*GRID-y
        for xx in range(x0,x1+1):
            if (xx*GRID-x)**2+dy*dy<=r*r:
                ii=yy*NX+xx; old=arr[ii]
                arr[ii]=value if old in (0,value) else 255
def mark_rect(arr,p,r,value):
    cx=p['x'];cy=p['y'];hw=p['hw'];hh=p['hh'];x0=max(0,int((cx-hw-r)/GRID)-1);x1=min(NX-1,int((cx+hw+r)/GRID)+1);y0=max(0,int((cy-hh-r)/GRID)-1);y1=min(NY-1,int((cy+hh+r)/GRID)+1)
    for yy in range(y0,y1+1):
        dy=max(abs(yy*GRID-cy)-hh,0)
        for xx in range(x0,x1+1):
            dx=max(abs(xx*GRID-cx)-hw,0)
            if dx*dx+dy*dy<=r*r:
                ii=yy*NX+xx;old=arr[ii];arr[ii]=value if old in (0,value) else 255
for layer in range(2):
    for yy in range(NY):
        for xx in range(NX):
            if xx<7 or xx>793 or yy<7 or yy>593:occ[layer][yy*NX+xx]=255
for p in pads:
    val=p['net']+1 if p['net']<len(nets) else 254
    margin=(.22+WIDTH/2 if p['ref']=='U2' else CLEAR+WIDTH/2+.015)
    layers=[0,1] if p['hole'] else [0]
    for l in layers:mark_rect(occ[l],p,margin,val)
    mark_rect(via_static,p,VD/2+CLEAR+.02,255)

routes=[];vias=[];fail=[];dirs=[(1,0,10),(-1,0,10),(0,1,10),(0,-1,10),(1,1,14),(1,-1,14),(-1,1,14),(-1,-1,14)]
def free(l,i,net):return occ[l][i] in (0,net+1)
def step_free(l,a,b,net):
    if not free(l,b,net):return False
    dx=b%NX-a%NX;dy=b//NX-a//NX
    if dx and dy:
        if not free(l,a+dx,net) or not free(l,a+dy*NX,net):return False
    return True
def route_radius(x,y):
    return WIDTH+.22 if 35.0<x<51.6 and 23.5<y<40.6 else WIDTH+CLEAR+.025
def mark_segment(layer,a,b,net,rad=None):
    length=math.dist(a,b);steps=max(1,int(length/(GRID*.7)))
    for k in range(steps+1):
        f=k/steps;x=a[0]+f*(b[0]-a[0]);y=a[1]+f*(b[1]-a[1]);mark_disk(occ[layer],x,y,route_radius(x,y) if rad is None else rad,net+1)
def add_path(path,net):
    # path is layer/grid-index pairs.
    via_points=[];seg=[];lastdir=None
    for k,(l,i) in enumerate(path):
        point=xy(i)
        if not seg:seg=[point];oldl=l
        if l!=oldl:
            if len(seg)>1:routes.append(dict(net=net,layer=oldl,points=seg,w=WIDTH))
            via_points.append(point);seg=[point];oldl=l;lastdir=None
        else:
            if point!=seg[-1]:
                d=(round(point[0]-seg[-1][0],5),round(point[1]-seg[-1][1],5));d=(0 if not d[0] else (1 if d[0]>0 else -1),0 if not d[1] else (1 if d[1]>0 else -1))
                if d==lastdir and len(seg)>1:seg[-1]=point
                else:seg.append(point)
                lastdir=d
    if len(seg)>1:routes.append(dict(net=net,layer=oldl,points=seg,w=WIDTH))
    for l,i in path:
        x,y=xy(i);mark_disk(occ[l],x,y,route_radius(x,y),net+1)
    for x,y in via_points:
        if not any(v['net']==net and math.hypot(v['x']-x,v['y']-y)<.01 for v in vias):vias.append(dict(x=x,y=y,net=net,d=VD,hole=VH))
        for l in range(2):mark_disk(occ[l],x,y,VD/2+CLEAR+WIDTH/2+.02,net+1)
        mark_disk(via_static,x,y,VD+CLEAR+.02,255)

def heuristic(i,t):
    dx=abs(i%NX-t%NX);dy=abs(i//NX-t//NX);return 10*max(dx,dy)+4*min(dx,dy)
def findpath(s,t,net,sl=0,tl=0,allowvia=True,maxnodes=450000):
    starts=[l for l in ([0,1] if sl is None else [sl]) if free(l,s,net)];ends=[l for l in ([0,1] if tl is None else [tl]) if free(l,t,net)]
    if not starts or not ends:return None,'endpoint blocked'
    heap=[(heuristic(s,t),0,l*N+s,-1) for l in starts];heapq.heapify(heap);best={l*N+s:0 for l in starts};parent={l*N+s:-1 for l in starts};vcache={};count=0
    existing_vias={idx(v['x'],v['y']) for v in vias if v['net']==net}
    while heap:
        f,g,key,prevdir=heapq.heappop(heap)
        if g!=best.get(key):continue
        count+=1
        if key%N==t and key//N in ends:
            path=[]
            while key!=-1:path.append(divmod(key,N));key=parent[key]
            path.reverse();return path,count
        if count>maxnodes:return None,'search limit'
        l,i=divmod(key,N);x=i%NX;y=i//NX
        for dd,(dx,dy,cost) in enumerate(dirs):
            xx=x+dx;yy=y+dy
            if not (0<=xx<NX and 0<=yy<NY):continue
            ni=yy*NX+xx
            if not step_free(l,i,ni,net):continue
            nk=l*N+ni;ng=g+cost+(0 if prevdir in (-1,dd) else 2)
            if ng<best.get(nk,1e20):best[nk]=ng;parent[nk]=key;heapq.heappush(heap,(ng+heuristic(ni,t),ng,nk,dd))
        if allowvia and free(1-l,i,net) and (via_static[i]==0 or i in existing_vias) and 12<x<NX-12 and 12<y<NY-12:
            if i not in vcache:
                ok=True;rr=int(math.ceil((VD/2+CLEAR+WIDTH/2+.02)/GRID))
                for yy in range(y-rr,y+rr+1):
                    if not ok:break
                    for xx in range(x-rr,x+rr+1):
                        if (xx-x)**2+(yy-y)**2>rr*rr:continue
                        ii=yy*NX+xx
                        if not free(0,ii,net) or not free(1,ii,net):ok=False;break
                vcache[i]=ok
            if vcache[i]:
                nk=(1-l)*N+i;ng=g+(60 if netnames[net] in ['+3V3','+5V'] else 180)
                if ng<best.get(nk,1e20):best[nk]=ng;parent[nk]=key;heapq.heappush(heap,(ng+heuristic(i,t),ng,nk,-1))
    return None,'no path'

def endpoint_stub(p,net):
    # Exact pad center to grid endpoint, two axis/45-degree segments.
    if 'route_xy' in p:return
    a=(p['x'],p['y']);b=xy(idx(*a));dx=b[0]-a[0];dy=b[1]-a[1];dd=min(abs(dx),abs(dy));c=(a[0]+math.copysign(dd,dx),a[1]+math.copysign(dd,dy))
    points=[a]
    if math.dist(a,c)>1e-6:points.append(c)
    if math.dist(points[-1],b)>1e-6:points.append(b)
    if len(points)>1:routes.append(dict(net=net,layer=0,points=points,w=WIDTH,stub=True))

def point(p):return p.get('route_xy',(p['x'],p['y']))
# Reserve precise escape traces for all connected MCU pads before global routing.
for p in pads:
    if p['ref']!='U2' or p['net']>=len(nets) or p['netname']=='+3V3':continue
    cx,cy,_=placement['U2'];dx=p['x']-cx;dy=p['y']-cy
    ex=p['x'];ey=p['y'];a=(p['x'],p['y'])
    if abs(dx)>abs(dy):
        ex+=math.copysign(3.6,dx);ey=cy+dy*1.6;first=(a[0]+math.copysign(1.2,dx),a[1])
    else:
        ey+=math.copysign(3.6,dy);ex=cx+dx*1.6;first=(a[0],a[1]+math.copysign(1.2,dy))
    ex,ey=xy(idx(ex,ey));b=(ex,ey);dx=ex-first[0];dy=ey-first[1];dd=min(abs(dx),abs(dy));c=(first[0]+math.copysign(dd,dx),first[1]+math.copysign(dd,dy));pp=[a,first]
    if math.dist(first,c)>1e-5:pp.append(c)
    if math.dist(pp[-1],b)>1e-5:pp.append(b)
    routes.append(dict(net=p['net'],layer=0,points=pp,w=.127,fanout=True))
    for a,b in zip(pp,pp[1:]):mark_segment(0,a,b,p['net'],rad=.127/2+WIDTH/2+.22)
    p['route_xy']=(ex,ey)

# Ground SMD pads connect through local top traces to a continuous Bottom plane.
ground_pads=[p for p in pads if p['net']==GND and not p['hole']]
for p in ground_pads:
    sx,sy=point(p);s=idx(sx,sy);candidate=[]
    for radius in [1.5,2,2.5,3,4,5]:
        for k in range(16):
            ang=math.tau*k/16;x=sx+radius*math.cos(ang);y=sy+radius*math.sin(ang)
            if not(1.1<x<78.9 and 1.1<y<58.9):continue
            i=idx(x,y)
            if via_static[i]!=0:continue
            rr=10;ix=i%NX;iy=i//NX;ok=True
            for yy in range(iy-rr,iy+rr+1):
                if not ok:break
                for xx in range(ix-rr,ix+rr+1):
                    if (xx-ix)**2+(yy-iy)**2>rr*rr:continue
                    ii=yy*NX+xx
                    if not free(0,ii,GND) or not free(1,ii,GND):ok=False;break
            if ok:candidate.append(i)
        if candidate:break
    found=False
    for target in candidate[:8]:
        path,why=findpath(s,target,GND,allowvia=False,maxnodes=15000)
        if path:
            endpoint_stub(p,GND);add_path(path,GND);x,y=xy(target);vias.append(dict(x=x,y=y,net=GND,d=VD,hole=VH))
            for l in range(2):mark_disk(occ[l],x,y,VD/2+CLEAR+WIDTH/2+.02,GND+1)
            mark_disk(via_static,x,y,VD+CLEAR+.02,255);found=True;break
    if not found:fail.append(dict(net='GND',a=f"{p['ref']}.{p['pin']}",b='Bottom plane',why='no local via escape'))

# Route shorter/critical nets first, then long signals, finally the supply tree.
priority=['NetC15_1','NetC15_2','NetU4_6','NetC8_2','NetC11_2','NetBT1_2','NetR3_1','NetR4_2','NetP1_1','ADC_CURRENT','BIAS_1V65','+3V3','+5V','ADC_LIGHT','UART_TX','UART_RX','NetH1_3','NetH1_4','NetR1_2','RS485_DIR','NetC17_2','NetJ2_1','NetJ2_2']
started=time.time()
for name in priority:
    net=netnames.index(name);pp=[p for p in pads if p['net']==net]
    if len(pp)<2:continue
    done=[pp[0]];todo=pp[1:]
    for p in pp:endpoint_stub(p,net)
    while todo:
        a,b=min(((a,b) for a in done for b in todo),key=lambda ab:math.dist((ab[0]['x'],ab[0]['y']),(ab[1]['x'],ab[1]['y'])))
        path,why=findpath(idx(*point(a)),idx(*point(b)),net,sl=None if a['hole'] else 0,tl=None if b['hole'] else 0,allowvia=name not in ['NetC15_1','NetC15_2','NetC8_2','NetC11_2'])
        if path:add_path(path,net)
        else:fail.append(dict(net=name,a=f"{a['ref']}.{a['pin']}",b=f"{b['ref']}.{b['pin']}",why=why))
        done.append(b);todo.remove(b)
    print(name,'pads',len(pp),'fails',sum(x['net']==name for x in fail),'time',round(time.time()-started,1),flush=True)
    (WORK/'progress.json').write_text(json.dumps(dict(routes=routes,vias=vias,fail=fail,pads=pads,placement=placement,netnames=netnames,silk=silk)),encoding='utf-8')

print('TOTAL',len(routes),'route objects',len(vias),'vias',len(fail),'unresolved',round(time.time()-started,1),flush=True)
result=dict(routes=routes,vias=vias,fail=fail,pads=pads,placement=placement,netnames=netnames,silk=silk,source=str(SOURCE),source_mtime=SOURCE.stat().st_mtime,board=[80,60],width=WIDTH,clearance=CLEAR,local_u2_clearance=.22)
(WORK/'reference.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(fail,indent=2),flush=True)
