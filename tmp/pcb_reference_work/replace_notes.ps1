$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$dest=Join-Path (Get-Location) 'output/pcb_reference'
$null=New-Item -ItemType Directory -Path $dest -Force
function C($s){[System.Drawing.ColorTranslator]::FromHtml($s)}
function TextBlock($title,$body,[float]$y,[float]$height){
 $bold=[System.Drawing.Font]::new('Arial',35,[System.Drawing.FontStyle]::Bold,[System.Drawing.GraphicsUnit]::Pixel)
 $normal=[System.Drawing.Font]::new('Arial',30,[System.Drawing.FontStyle]::Regular,[System.Drawing.GraphicsUnit]::Pixel)
 $white=[System.Drawing.SolidBrush]::new((C '#ffffff'))
 $gray=[System.Drawing.SolidBrush]::new((C '#c3d3df'))
 $g.DrawString($title,$bold,$white,3490,$y)
 $r=[System.Drawing.RectangleF]::new(3490,($y+58),1050,$height)
 $measured=$g.MeasureString($body,$normal,1050)
 if($measured.Height -gt $height){throw "Text overflow: $title"}
 $g.DrawString($body,$normal,$gray,$r)
 $bold.Dispose();$normal.Dispose();$white.Dispose();$gray.Dispose()
}
function LeftHash($image){
 $crop=$image.Clone([System.Drawing.Rectangle]::new(0,0,3450,2920),$image.PixelFormat)
 $ms=[System.IO.MemoryStream]::new();$crop.Save($ms,[System.Drawing.Imaging.ImageFormat]::Png)
 $sha=[System.Security.Cryptography.SHA256]::Create()
 $hash=[Convert]::ToBase64String($sha.ComputeHash($ms.ToArray()))
 $sha.Dispose();$ms.Dispose();$crop.Dispose();return $hash
}
foreach($side in @('top','bottom')){
 $src="C:/Users/Public/node_${side}_reference.png"
 $bmp=[System.Drawing.Bitmap]::new($src)
 if($bmp.Width -ne 4650 -or $bmp.Height -ne 2920){throw 'Unexpected source dimensions'}
 $before=LeftHash $bmp
 $g=[System.Drawing.Graphics]::FromImage($bmp)
 $g.TextRenderingHint='AntiAliasGridFit'
 $bg=[System.Drawing.SolidBrush]::new((C '#101820'))
 $g.FillRectangle($bg,3450,230,1200,2530);$bg.Dispose()
 TextBlock 'V2 — THỐNG NHẤT FILE 02, MỤC 3.1–3.2' "Bo 80 × 60 mm; FR-4 1,5 mm; đồng 2 × 0,03556 mm; sơn 2 × 0,01016 mm. Tổng: 1,59144 mm.`nCác rule dưới đây dùng cho bản tham khảo V2; nhập ngoại lệ U2 trong Altium khi vẽ lại." 250 145
 if($side -eq 'top'){
  TextBlock '1. WIDTH — CHUNG VÀ NGOẠI LỆ U2' "• Rule chung: Min = Preferred = Max = 0,254 mm (10 mil). Áp dụng quanh U1/U3/U4/U5 và các tuyến ngoài vùng thoát U2.`n• Rule Top U2_ESCAPE: Min 0,127 mm; Preferred/Max 0,254 mm; ưu tiên cao hơn rule chung.`n• Ảnh dùng 0,127 mm tại đoạn thoát U2 rồi mở ra 0,254 mm. Với bước 0,50 mm, khoảng tâm chéo là 0,50/√2 = 0,35355 mm; 0,127 + 0,22 = 0,347 mm." 490 300
 }else{
  TextBlock '1. WIDTH — BOTTOM LAYER' "• Rule chung: Min = Preferred = Max = 0,254 mm (10 mil). Mọi đường riêng lẻ màu xanh sáng trong ảnh dùng 0,254 mm.`n• Áp dụng cho SWDIO, SWCLK, NRST, BIAS_1V65, ADC và các đoạn chuyển lớp.`n• Ngoại lệ U2_ESCAPE nằm ở Top: Min 0,127 mm; Preferred/Max 0,254 mm. Bottom không có đoạn 0,127 mm.`n• Vùng xanh phủ rộng là polygon GND, không có Width cố định." 490 300
 }
 TextBlock '2. ĐƯỜNG NGUỒN +5V / +3V3' "Bản tham khảo đang vẽ rộng 0,254 mm, kể cả các đoạn cấp nguồn và nối tụ nguồn.`nGiá trị này chưa được tính theo dòng tải, chiều dài và độ tăng nhiệt; không coi là bề rộng nguồn đã chốt để chế tạo." 875 200
 TextBlock '3. BẺ GÓC VÀ CHUYỂN HƯỚNG' "• Đoạn thẳng chạy ngang, dọc hoặc chéo 45°.`n• Đổi từ ngang sang dọc bằng một đoạn chéo: mỗi lần đổi hướng 45°; góc trong tại chỗ gấp là 135°.`n• Đoạn chéo 45° có |ΔX| = |ΔY|.`n• Vẽ góc bằng đoạn thẳng vát; bản này không quy định bán kính bo tròn hay chiều dài vát cố định." 1160 275
 TextBlock '4. VIA NỐI TOP ↔ BOTTOM' "• Loại: via xuyên nối hai lớp.`n• Diameter (đường kính đồng ngoài): 1,27 mm = 50 mil.`n• Hole Size (đường kính lỗ): 0,7112 mm = 28 mil.`n• Vành đồng mỗi bên: (1,27 − 0,7112)/2 = 0,2794 mm.`n• Via GND và via tín hiệu dùng cùng kích thước này. Lỗ chân J1, J2, H1, P1 là pad linh kiện, không áp kích thước via cho chúng." 1515 300
 TextBlock '5. CLEARANCE — CHUNG VÀ U2_ESCAPE' "• Chung: 0,254 mm giữa mép đồng khác net.`n• Ngoại lệ Top U2_ESCAPE: 0,22 mm giữa hai đối tượng trong vùng; ưu tiên cao hơn rule chung.`n• Pad U2 bước 0,50 mm, rộng 0,28 mm → khe 0,22 mm; đây là căn cứ ngoại lệ.`n• Phạm vi ảnh: 35 < X < 51,6 mm; 23,5 < Y < 40,6 mm. Gốc (0,0) ở góc dưới trái. Ngoài vùng giữ 0,254 mm." 1900 285
 TextBlock '6. ĐỒNG GND Ở BOTTOM' "Polygon GND cách mép bo 0,5 mm; cách đồng khác net 0,254 mm. Pad GND xuyên lỗ dùng thermal 4 nhánh: rộng nhánh 0,254 mm, khe 0,254 mm; hướng 90°.`nHai ảnh cùng nhìn từ Top; Bottom chưa lật gương. Bản tham khảo chưa chạy DRC Altium; mask và silkscreen được kiểm riêng." 2280 280
 $g.Dispose()
 $after=LeftHash $bmp
 if($before -ne $after){throw 'Board pixels changed'}
 $file=Join-Path $dest "node_${side}_reference_v2.png"
 $bmp.Save($file,[System.Drawing.Imaging.ImageFormat]::Png);$bmp.Dispose()
 Write-Output "Saved $file; board pixels unchanged"
}
