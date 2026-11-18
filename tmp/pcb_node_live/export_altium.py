import json, math, runpy
from pathlib import Path
W=Path(__file__).parent
j=json.loads((W/'reference.json').read_text())
assert not j['fail']
check=runpy.run_path(str(W/'check_reference.py'))
segdist=check['segdist']; rectdist=check['rectdist']; pointseg=check['pointseg']; local=check['local']
segs=[]
for r in j['routes']:
 for a,b in zip(r['points'],r['points'][1:]):
  if math.dist(a,b)>1e-5: segs.append(dict(a=a,b=b,layer=r['layer'],net=r['net'],w=r['w']))
grown=0
for s in segs:
 if j['netnames'][s['net']] not in ['+5V','+3V3'] or s['w']<.254: continue
 nw=.508; ok=True
 for t in segs:
  if s is t or s['layer']!=t['layer'] or s['net']==t['net']:continue
  req=.22 if local(s['a'],s['b']) and local(t['a'],t['b']) else .254
  if segdist(s['a'],s['b'],t['a'],t['b'])-(nw+t['w'])/2 < req+.003:ok=False;break
 if not ok:continue
 for p in j['pads']:
  if p['net']==s['net'] or (s['layer']==1 and not p['hole']):continue
  req=.22 if p['ref']=='U2' else .254
  if rectdist(s['a'],s['b'],p)-nw/2<req+.003:ok=False;break
 if not ok:continue
 for v in j['vias']:
  if v['net']==s['net']:continue
  if pointseg((v['x'],v['y']),s['a'],s['b'])-(v['d']+nw)/2<.257:ok=False;break
 if ok:s['w']=nw;grown+=1
j['routes']=[dict(net=s['net'],layer=s['layer'],w=s['w'],points=[s['a'],s['b']]) for s in segs]
(W/'design.json').write_text(json.dumps(j,indent=2))
def q(s):return "'"+s.replace("'","''")+"'"
out=["var B, It, P, NextP, T, V, C, R, Poly;", "    Nets : array[0..23] of IPCB_Net;", "    Segment : TPolySegment;", "function MM(V : Double) : Integer; begin Result := MMsToCoord(V); end;",
"procedure AddLine(X1,Y1,X2,Y2,W : Double; L, N : Integer);",
"begin T := PCBServer.PCBObjectFactory(eTrackObject,eNoDimension,eCreate_Default); T.X1:=MM(X1); T.Y1:=MM(Y1); T.X2:=MM(X2); T.Y2:=MM(Y2); T.Width:=MM(W); T.Layer:=L; if N>=0 then T.Net:=Nets[N]; B.AddPCBObject(T); end;",
"procedure MovePart(Ref : String; X,Y,A : Double);",
"var I,Part; begin I:=B.BoardIterator_Create; I.AddFilter_ObjectSet(MkSet(eComponentObject)); I.AddFilter_LayerSet(AllLayers); I.AddFilter_Method(eProcessAll); Part:=I.FirstPCBObject; while Part<>nil do begin if Part.Name.Text=Ref then begin Part.RotateAroundXY(Part.X,Part.Y,A-Part.Rotation); Part.MoveByXY(MM(X)-Part.X,MM(Y)-Part.Y); Part.Name.Size:=MM(1); Part.Name.Width:=MM(0.15); Part.Name.Rotation:=0; Part.CommentOn:=False; end; Part:=I.NextPCBObject; end; B.BoardIterator_Destroy(I); end;",
"procedure LayoutAndRoutes;", "var I; begin B:=PCBServer.GetCurrentPCBBoard; if B=nil then exit; if ExtractFileName(B.FileName)<>'NODE_Phong_Ha.PcbDoc' then begin ShowMessage('Wrong board. Open NODE_Phong_Ha.PcbDoc');exit;end;",
"It:=B.BoardIterator_Create; It.AddFilter_ObjectSet(MkSet(eNetObject)); It.AddFilter_LayerSet(AllLayers); It.AddFilter_Method(eProcessAll); P:=It.FirstPCBObject; while P<>nil do begin"]
for i,name in enumerate(j['netnames']):out.append(f"if P.Name={q(name)} then Nets[{i}]:=P;")
out += ["P:=It.NextPCBObject; end; B.BoardIterator_Destroy(It);", "for I:=0 to 23 do if Nets[I]=nil then begin ShowMessage('Missing net');exit;end;", "PCBServer.PreProcess; try"]
for ref,(x,y,a) in j['placement'].items():out.append(f'MovePart({q(ref)},{x},{y},{a});')
out += ["It:=B.BoardIterator_Create; It.AddFilter_ObjectSet(MkSet(eTrackObject,eViaObject,ePolyObject)); It.AddFilter_LayerSet(AllLayers); It.AddFilter_Method(eProcessAll); P:=It.FirstPCBObject; while P<>nil do begin NextP:=It.NextPCBObject; if P.IsFreePrimitive and ((P.Layer=eTopLayer) or (P.Layer=eBottomLayer) or (P.ObjectId=eViaObject)) then B.RemovePCBObject(P); P:=NextP; end; B.BoardIterator_Destroy(It);"]
for s in segs:
 a,b=s['a'],s['b']; layer='eTopLayer' if s['layer']==0 else 'eBottomLayer'
 out.append(f"AddLine({a[0]:.7f},{a[1]:.7f},{b[0]:.7f},{b[1]:.7f},{s['w']},{layer},{s['net']});")
for v in j['vias']:
 out.append(f"V:=PCBServer.PCBObjectFactory(eViaObject,eNoDimension,eCreate_Default); V.X:=MM({v['x']}); V.Y:=MM({v['y']}); V.Size:=MM({v['d']}); V.HoleSize:=MM({v['hole']}); V.LowLayer:=eTopLayer; V.HighLayer:=eBottomLayer; V.Net:=Nets[{v['net']}]; B.AddPCBObject(V);")
out += ["finally PCBServer.PostProcess; end; B.ViewManager_FullUpdate; Client.SendMessage('PCB:Zoom','Action=All',255,Client.CurrentView); ShowMessage('Layout and routing applied. Save the PCB. DRC not run.'); end;"]
(Path('output/pcb_node_design')/'NodeDesign.pas').write_text('\n'.join(out),encoding='ascii')
print('Exported',len(segs),'segments;',grown,'power segments widened to .508 mm')
