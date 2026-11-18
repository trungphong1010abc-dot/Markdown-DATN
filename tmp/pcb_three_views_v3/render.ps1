param([string]$InputJson = "$PSScriptRoot/reference.json")
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$j=Get-Content -LiteralPath $InputJson -Raw -Encoding UTF8 | ConvertFrom-Json
$out=Join-Path (Get-Location) 'output/pcb_three_views_v3'
$S=40.0; $BX=170.0; $BY=240.0; $BW=3200.0; $BH=2400.0
function Col([string]$hex) { [System.Drawing.ColorTranslator]::FromHtml($hex) }
function Brush([string]$hex) { [System.Drawing.SolidBrush]::new((Col $hex)) }
function Pen([string]$hex,[float]$w) { $p=[System.Drawing.Pen]::new((Col $hex),$w);$p.StartCap='Round';$p.EndCap='Round';$p.LineJoin='Round';return $p }
function PX([double]$x) { return [float]($BX+$x*$S) }
function PY([double]$y) { return [float]($BY+(60-$y)*$S) }
function T([string]$text,[float]$x,[float]$y,[float]$size=28,[string]$color='#d9e4ed',[bool]$bold=$false) {
 $style=if($bold){[System.Drawing.FontStyle]::Bold}else{[System.Drawing.FontStyle]::Regular}
 $font=[System.Drawing.Font]::new('Arial',$size,$style,[System.Drawing.GraphicsUnit]::Pixel);$b=Brush $color
 $g.DrawString($text,$font,$b,$x,$y);$b.Dispose();$font.Dispose()
}
function Wrap([string]$text,[float]$x,[float]$y,[float]$width,[float]$height,[float]$size=27,[string]$color='#b8cad7') {
 $f=[System.Drawing.Font]::new('Arial',$size,[System.Drawing.FontStyle]::Regular,[System.Drawing.GraphicsUnit]::Pixel);$b=Brush $color
 $g.DrawString($text,$f,$b,[System.Drawing.RectangleF]::new($x,$y,$width,$height));$f.Dispose();$b.Dispose()
}
function LineMM($a,$b,[string]$color,[double]$w) {
 $p=Pen $color ([float]($w*$S));$g.DrawLine($p,(PX $a[0]),(PY $a[1]),(PX $b[0]),(PY $b[1]));$p.Dispose()
}
function Route($r,[string]$color,[double]$width) { for($ii=0;$ii -lt $r.points.Count-1;$ii++){LineMM $r.points[$ii] $r.points[$ii+1] $color $width} }
function Disc([double]$x,[double]$y,[double]$d,[string]$color) { $b=Brush $color;$g.FillEllipse($b,[float]((PX $x)-$d*$S/2),[float]((PY $y)-$d*$S/2),[float]($d*$S),[float]($d*$S));$b.Dispose() }
function Pad($p,[string]$color,[double]$extra=0) {
 $state=$g.Save();$g.TranslateTransform((PX $p.x),(PY $p.y));$g.RotateTransform([float](-$p.angle));$b=Brush $color
 $w=[float](($p.w+2*$extra)*$S);$h=[float](($p.h+2*$extra)*$S)
 if($p.shape -eq 1){
  $path=[System.Drawing.Drawing2D.GraphicsPath]::new();$r=[math]::Min($w,$h);$x=-$w/2;$y=-$h/2
  $path.AddArc($x,$y,$r,$r,180,90);$path.AddArc($x+$w-$r,$y,$r,$r,270,90);$path.AddArc($x+$w-$r,$y+$h-$r,$r,$r,0,90);$path.AddArc($x,$y+$h-$r,$r,$r,90,90);$path.CloseFigure();$g.FillPath($b,$path);$path.Dispose()
 } else {$g.FillRectangle($b,-$w/2,-$h/2,$w,$h)}
 $b.Dispose();$g.Restore($state)
}
$friendly=@{'NetC15_1'='TIA_IN';'NetC15_2'='TIA_OUT';'NetC17_2'='RC1_OUT';'NetP1_1'='CT_IN';'NetR4_2'='DIV_1V65';'NetR3_1'='BUF_CURRENT';'NetC8_2'='OSC_IN';'NetC11_2'='OSC_OUT';'NetH1_3'='SWDIO';'NetH1_4'='SWCLK';'NetBT1_2'='NRST';'NetR1_2'='BOOT0';'NetJ2_1'='RS485_A';'NetJ2_2'='RS485_B'}
$netGnd=[array]::IndexOf($j.netnames,'GND')
for($layer=0;$layer -lt 2;$layer++) {
 $bmp=[System.Drawing.Bitmap]::new(4650,2920);$g=[System.Drawing.Graphics]::FromImage($bmp);$g.SmoothingMode='AntiAlias';$g.TextRenderingHint='AntiAliasGridFit';$g.Clear((Col '#101820'))
 $accent=if($layer -eq 0){'#ff6b61'}else{'#52bcff'}
 T ('NODE  /  '+$(if($layer -eq 0){'TOP LAYER'}else{'BOTTOM LAYER'})) 150 40 64 $accent $true
 T '80 × 60 mm  •  BẢN THAM KHẢO BỐ TRÍ + ĐI DÂY' 154 125 34 '#ffffff' $true
 T 'Cả hai ảnh nhìn từ mặt Top xuống — Bottom KHÔNG lật gương. Gốc (0,0) ở góc dưới trái.' 154 174 27 '#b8cad7'
 $boardBrush=Brush '#071116';$g.FillRectangle($boardBrush,[float]$BX,[float]$BY,[float]$BW,[float]$BH);$boardBrush.Dispose()
 if($layer -eq 1){$planeBrush=Brush '#123a54';$g.FillRectangle($planeBrush,[float]($BX+.5*$S),[float]($BY+.5*$S),[float]($BW-$S),[float]($BH-$S));$planeBrush.Dispose()}
 for($k=0;$k -le 80;$k+=5){$p=Pen '#203541' 1;$g.DrawLine($p,(PX $k),[float]$BY,(PX $k),[float]($BY+$BH));$p.Dispose();T "$k" ((PX $k)-14) ($BY+$BH+16) 22 '#9caeba'}
 for($k=0;$k -le 60;$k+=5){$p=Pen '#203541' 1;$g.DrawLine($p,[float]$BX,(PY $k),[float]($BX+$BW),(PY $k));$p.Dispose();T "$k" ($BX-55) ((PY $k)-14) 22 '#9caeba'}
 if($layer -eq 1){
  foreach($r in $j.routes){if($r.layer -eq 1 -and $r.net -ne $netGnd){Route $r '#071116' ($r.w+2*$j.clearance)}}
  foreach($p in $j.pads){if($p.hole -gt 0 -and $p.net -ne $netGnd){Pad $p '#071116' $j.clearance}}
  foreach($v in $j.vias){if($v.net -ne $netGnd){Disc $v.x $v.y ($v.d+2*$j.clearance) '#071116'}}
  foreach($p in $j.pads){if($p.hole -gt 0 -and $p.net -eq $netGnd){Pad $p '#071116' .254;for($k=0;$k -lt 4;$k++){$a=$k*[math]::PI/2;$r=[math]::Max($p.hw,$p.hh)+.4;LineMM @($p.x,$p.y) @(($p.x+$r*[math]::Cos($a)),($p.y+$r*[math]::Sin($a))) '#52a4d1' .254}}}
 }
 foreach($r in $j.routes){if($r.layer -eq $layer){Route $r $accent $r.w}}
 foreach($l in $j.silk){LineMM $l.a $l.b $(if($layer -eq 0){'#d3d7ba'}else{'#415d6d'}) ([math]::Max($l.w,.08))}
 foreach($p in $j.pads){
  if($layer -eq 0 -or $p.hole -gt 0){Pad $p '#eacb7e'}else{Pad $p '#224b61'}
  if($p.hole -gt 0){Disc $p.x $p.y $p.hole '#071116'}
 }
 foreach($v in $j.vias){Disc $v.x $v.y $v.d $(if($v.net -eq $netGnd){'#5cce99'}else{'#eacb7e'});Disc $v.x $v.y $v.hole '#071116'}
 foreach($p in $j.pads){
  if($p.ref -eq 'U2'){
   $cx=$j.placement.U2[0];$cy=$j.placement.U2[1];$dx=$p.x-$cx;$dy=$p.y-$cy
   if([math]::Abs($dx) -gt [math]::Abs($dy)){$tx=$p.x+[math]::Sign($dx)*1.0;$ty=$p.y}else{$tx=$p.x;$ty=$p.y+[math]::Sign($dy)*1.0}
   T $p.pin ((PX $tx)-8) ((PY $ty)-9) 15 '#f7e9bc'
  }elseif($layer -eq 0 -or $p.hole -gt 0){
   T $p.pin ((PX $p.x)-8) ((PY $p.y)-10) 19 '#17212a' $true
  }
 }
 foreach($prop in $j.placement.PSObject.Properties){
  $ref=$prop.Name;$x=[double]$prop.Value[0];$y=[double]$prop.Value[1]
  $cp=@($j.pads | Where-Object ref -eq $ref);$maxy=($cp | ForEach-Object {$_.y+$_.hh} | Measure-Object -Maximum).Maximum
  $ly=$maxy+.55
  if($ref -match '^U[1-5]$'){$ly=$y+.2}
  if($ref -eq 'J1'){$ly=55.8};if($ref -eq 'H1'){$ly=53.2};if($ref -eq 'P1'){$ly=38.2};if($ref -eq 'J2'){$ly=32.5}
  $str=$ref;$sz=30;if($ref -match '^U'){$sz=35}
  $f=[System.Drawing.Font]::new('Arial',$sz,[System.Drawing.FontStyle]::Bold,[System.Drawing.GraphicsUnit]::Pixel);$ms=$g.MeasureString($str,$f);$f.Dispose()
  $bb=Brush '#101820';$g.FillRectangle($bb,[float]((PX $x)-$ms.Width/2-5),[float]((PY $ly)-3),[float]($ms.Width+10),[float]($ms.Height+1));$bb.Dispose()
  T $str ((PX $x)-$ms.Width/2) (PY $ly) $sz $(if($layer -eq 0){'#fff0ad'}else{'#a5bdca'}) $true
 }
 $seen=@{}
 foreach($r in ($j.routes | Sort-Object { -($_.points.Count) })){
  $name=$j.netnames[$r.net];if($r.layer -ne $layer -or $seen.ContainsKey($name) -or $name -eq 'GND'){continue}
  for($k=0;$k -lt $r.points.Count-1;$k++){
   $a=$r.points[$k];$b=$r.points[$k+1];$dx=$a[0]-$b[0];$dy=$a[1]-$b[1];$len=[math]::Sqrt($dx*$dx+$dy*$dy)
   if($len -gt 6){$label=if($friendly.ContainsKey($name)){$friendly[$name]}else{$name};$mx=($a[0]+$b[0])/2;$my=($a[1]+$b[1])/2;T $label ((PX $mx)+10) ((PY $my)-30) 21 '#a4e9f1';$seen[$name]=$true;break}
  }
 }
 $border=Pen '#e9eff2' 3;$g.DrawRectangle($border,[float]$BX,[float]$BY,[float]$BW,[float]$BH);$border.Dispose()
 $labelColor=if($layer -eq 0){'#fff0ad'}else{'#637b8a'}
 $lp=Pen $labelColor 5
 $g.DrawRectangle($lp,(PX 4),(PY 7),[float](72*$S),[float](5*$S));$lp.Dispose()
 $labelText='Designed by: Nguyễn Trung Phong - Lương Thị Ngọc Hà'
 $lf=[System.Drawing.Font]::new('Arial',64,[System.Drawing.FontStyle]::Bold,[System.Drawing.GraphicsUnit]::Pixel)
 $lw=$g.MeasureString($labelText,$lf).Width;$lf.Dispose()
 T $labelText ([float]((PX 40)-$lw/2)) (PY 5.5) 64 $labelColor $true
 T '80 mm' ($BX+$BW/2-60) ($BY+$BH+62) 32 '#ffffff' $true
 T 'X →' ($BX+$BW-85) ($BY+$BH+63) 28 '#9caeba';T 'Y ↑' ($BX-110) ($BY-50) 28 '#9caeba'
 $panelX=3490
 $notes=@(
  @('1. PHẠM VI BẢN THAM KHẢO', 'Bo 80 × 60 mm; J1/P1 có phía vạch hướng mép trái. Vị trí linh kiện là bố trí tham khảo. Script đã kiểm góc, khoảng cách đồng và kết nối theo dữ liệu pad/net; chưa chạy DRC Altium, chưa xác nhận vòng dòng, thạch anh, tản nhiệt và không gian lắp.'),
  @('2. DÂY THƯỜNG VÀ DÂY NGUỒN', 'Dây ngoài đoạn thoát U2: rộng 0,254 mm (10 mil). Width chung: Min = Preferred = Max = 0,254 mm; scope All. Ba số bằng nhau khóa một bề rộng. +5V/+3V3 trong ảnh cũng rộng 0,254 mm: đây là số đang vẽ, chưa chốt theo dòng tải, chiều dài và mức sụt áp/nhiệt. GND chủ yếu nối polygon Bottom.'),
  @('3. THOÁT CHÂN U2 LÀ ĐOẠN NÀO?', 'Đó là đoạn ngắn từ pad U2 ra khỏi vùng chân sát nhau; sau đó tăng lên 0,254 mm để đi tới linh kiện khác. Không áp 0,127 mm cho toàn tuyến nối U2. Trong ảnh Top, các đoạn này rộng 0,127 mm (5 mil), dài khoảng 3,61–4,23 mm theo tim dây; đây là chiều dài hình đang vẽ, không phải giới hạn thiết kế.'),
  @('4. RULE RIÊNG CHO VÙNG U2', 'Tạo Width U2_ESCAPE ở Top: Min 0,127; Preferred 0,254; Max 0,254 mm, ưu tiên cao hơn Width chung. Khi thoát chân chọn 0,127, ra ngoài chọn lại 0,254. Clearance chung All–All = 0,254 mm. Clearance riêng = 0,22 mm cho cặp đối tượng cùng trong vùng Top: 35 < X < 51,6; 23,5 < Y < 40,6 mm; ưu tiên cao hơn rule chung. Pad U2 bước 0,50, rộng 0,28 → khe 0,22 mm.'),
  @('5. BẺ GÓC VÀ CHIỀU DÀI', 'Đi ngang/dọc và chéo 45°. Đang Route > Interactive Routing: nhấn Shift+Space đến chế độ 45°; Space đổi hướng đoạn gấp. Ngang → chéo → dọc tạo hai lần đổi hướng 45°, góc trong 135°. Đoạn chéo có |ΔX| = |ΔY|. Bản này chưa chốt Length/Matched Length. Đo L theo tim dây; ưu tiên tuyến trực tiếp, đặt tụ sát chân nguồn và rút ngắn vòng thạch anh theo yêu cầu IC.'),
  @('6. VIA VÀ LỚP ĐI DÂY', 'Routing Layers: Top + Bottom. Routing Via Style: via xuyên Top–Bottom; Diameter Min/Preferred/Max đều 1,27 mm; Hole Size cả ba đều 0,7112 mm. Đây là hai kích thước của MỘT via: vành đồng mỗi bên (1,27 − 0,7112)/2 = 0,2794 mm. Via GND và tín hiệu cùng cỡ. Lỗ chân J1/P1/J2/H1 theo footprint riêng.'),
  @('7. ĐỔ ĐỒNG BOTTOM — NET GND', 'Polygon Pour: Layer Bottom; Net GND; Fill Solid. Biên polygon lùi 0,5 mm từ mép bo; clearance với đồng khác net 0,254 mm. Plane > Polygon Connect Style: pad GND xuyên lỗ dùng Relief Connect, 4 nhánh; Conductor Width 0,254 mm; Air Gap 0,254 mm; nhánh 90°. Via GND trong hình nối trực tiếp polygon; dùng Direct Connect riêng cho via. Repour sau khi đổi dây; rà đảo đồng và tính liên tục GND.'),
  @('8. CÁCH ÁP DỤNG VÀ ĐỌC ẢNH', 'Mở Design > Rules; nhập đúng phạm vi và thứ tự ưu tiên trước khi đi dây. Các rule khác giữ giá trị hiện có; chỉ thay khi có căn cứ từ footprint, IC hoặc nhà gia công. Vàng: pad; tâm tối: lỗ; via xanh lá: GND. Hai ảnh cùng nhìn từ Top, Bottom chưa lật gương. Khung tên nằm trên Top Overlay. Ảnh không thay thế PCB/Gerber hay kiểm DRC.')
 )
 $ny=250
 foreach($note in $notes){
  T $note[0] $panelX $ny 32 '#ffffff' $true
  $ny+=48
  $nf=[System.Drawing.Font]::new('Arial',28,[System.Drawing.FontStyle]::Regular,[System.Drawing.GraphicsUnit]::Pixel)
  $nh=[math]::Ceiling($g.MeasureString([string]$note[1],$nf,1050).Height)+8;$nf.Dispose()
  Wrap $note[1] $panelX $ny 1050 $nh 28
  $ny+=$nh+28
 }
 Wrap 'Nguồn thao tác: Altium Documentation — Interactive Routing; Routing Rule Types; Polygon Connect Style. Các số liệu trên mô tả bản ảnh hiện tại; bề rộng nguồn còn cần xác định theo tải.' $panelX $ny 1050 180 25 '#ffd28b'
 <# Previous panel replaced by the requested routing notes.
 T 'V3 — J1 / P1 HƯỚNG RA MÉP TRÁI' $panelX 250 38 '#ffffff' $true
 Wrap "Đường chính: 0,254 mm (10 mil). Đoạn thoát chân U2: 0,127 mm (5 mil). Đường nguồn 0,254 mm hiện chưa kiểm theo dòng tải." $panelX 310 1050 130 29
 Wrap "Góc chuyển hướng: 45°. Đoạn chạy ngang/dọc: 0° / 90°. Via: pad Ø1,27 mm; lỗ Ø0,7112 mm." $panelX 455 1050 120 29
 Wrap "Clearance chung: 0,254 mm. Vùng thoát U2: 0,22 mm. Bước 0,50 mm khi bẻ 45° còn 0,354 mm theo phương vuông góc: 0,127 + 0,22 = 0,347 mm." $panelX 595 1050 140 29
 Wrap "Bottom: polygon GND cách mép bo 0,5 mm; khe 0,254 mm quanh đồng khác net. Pad GND xuyên lỗ: thermal 4 nhánh, rộng/khe 0,254 mm." $panelX 745 1050 150 29
 T 'VỊ TRÍ LINH KIỆN — mm / độ' $panelX 935 33 '#ffffff' $true
 T 'Mã        X       Y      Rot' $panelX 990 25 '#81a3b9' $true
 T 'Mã        X       Y      Rot' ($panelX+540) 990 25 '#81a3b9' $true
 $ordered=@('J1','U1','C1','C19','C2','P1','U3','R2','R4','R5','C13','R3','C12','D1','U4','R6','C15','C14','R11','C17','R12','C18','U2','Y1','C8','C11','C3','C4','C5','C6','C9','C10','R1','C7','BT1','H1','U5','J2','R7','R8','R9','R10','C16')
 for($i=0;$i -lt $ordered.Count;$i++){
  $ref=$ordered[$i];$v=$j.placement.$ref;$col=[math]::Floor($i/22);$row=$i%22;$xx=$panelX+$col*540;$yy=1035+$row*48
  T $ref $xx $yy 26 '#fff0ad' $true;T ('{0:0.##}' -f $v[0]) ($xx+115) $yy 25;T ('{0:0.##}' -f $v[1]) ($xx+230) $yy 25;T ('{0:0}°' -f $v[2]) ($xx+350) $yy 25
 }
 T 'CÁCH ĐỌC ẢNH' $panelX 2155 33 '#ffffff' $true
 Wrap "Vàng: pad đồng; tâm tối: lỗ khoan. Via xanh lá: nối GND. Tên linh kiện trên ảnh Bottom là vị trí chiếu của linh kiện ở Top." $panelX 2210 1050 150 28
 $unresolved=@($j.fail).Count
 Wrap "43 linh kiện / 159 pad / 24 net. Các tuyến dùng kết nối pin–net lấy từ PCB đã lưu. Tuyến chưa hoàn tất: $unresolved. Chưa chạy DRC trong Altium." $panelX 2380 1050 160 28 '#ffd28b'
 Wrap 'Dùng để tham khảo bố trí và thứ tự đi dây. Rà chiều chân, cửa sổ hàn, mặt phẳng GND và bề rộng nguồn trước chế tạo.' $panelX 2560 1050 150 28 '#ffd28b'
 #>
 T 'BẢN THAM KHẢO — KHÔNG DÙNG ẢNH ĐỂ XUẤT GERBER / CHẾ TẠO' 170 2790 30 '#ffd28b' $true
 $file=Join-Path $out $(if($layer -eq 0){'node_top_reference.png'}else{'node_bottom_reference.png'})
 $bmp.Save($file,[System.Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$bmp.Dispose();Write-Output $file
}
