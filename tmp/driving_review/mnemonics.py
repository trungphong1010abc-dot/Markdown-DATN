from pathlib import Path
import re

p=Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s=p.read_text(encoding='utf-8')
before=s

old='''| Loại xe | Đường đôi / một chiều ≥ 2 làn | Đường hai chiều / một chiều 1 làn |
|---|---:|---:|
| Trong dân cư: ô tô thông thường | **60** | **50** |
| Ngoài dân cư: ô tô ≤ 28 chỗ, không kể lái xe; tải ≤ 3,5 tấn | **90** | **80** |
| Ngoài dân cư: ô tô > 28 chỗ; tải > 3,5 tấn | **80** | **70** |
| Ngoài dân cư: buýt; mô tô; đầu kéo kéo sơ mi rơ moóc thông thường | **70** | **60** |
| Ngoài dân cư: ô tô kéo rơ moóc; trộn bê tông; xi téc | **60** | **50** |'''
new='''| Khu vực | Loại xe | Đường đôi / một chiều ≥ 2 làn | Đường hai chiều / một chiều 1 làn |
|---|---|---:|---:|
| Trong dân cư | Ô tô thông thường | **60** | **50** |
| Ngoài dân cư | Ô tô ≤ 28 chỗ, không kể lái xe; tải ≤ 3,5 tấn | **90** | **80** |
| Ngoài dân cư | Ô tô > 28 chỗ; tải > 3,5 tấn | **80** | **70** |
| Ngoài dân cư | Buýt; mô tô; đầu kéo kéo sơ mi rơ moóc thông thường | **70** | **60** |
| Ngoài dân cư | Ô tô kéo rơ moóc; trộn bê tông; xi téc | **60** | **50** |

**Mẹo:** cùng hàng, **đường đôi − 10 → đường hai chiều**. Ngoài dân cư, nhớ cột đường đôi **90–80–70–60**.'''
assert s.count(old)==1
s=s.replace(old,new,1)

additions=[
('Điều kiện khô ráo; thời tiết xấu phải tăng khoảng cách.',
 '**Mẹo theo mốc trên:** **60−25=35; 80−25=55; 100−30=70; 120−20=100**. Dùng mốc của bảng, không lấy tốc độ bất kỳ trong khoảng để trừ.'),
('- **Tuổi tối đa** lái xe >29 chỗ không kể lái xe và xe giường nằm: **nam 57, nữ 55**.',
 '**Mẹo:** **18 → 21 → 24 → 27**, mỗi bậc **+3 tuổi**; tuổi tối đa **nữ 55, nam +2**.'),
('| Tay dang ngang | Trước, sau dừng; hai bên đi |',
 '**Mẹo:** **Người–Đèn–Biển–Vạch; giơ dừng hết, ngang đi hai bên.**'),
('**Chữa cháy → quân sự/công an/kiểm sát, đoàn CSGT dẫn → cứu thương → hộ đê/cứu nạn/cứu hộ → tang.** Xét đúng nhiệm vụ, tín hiệu theo đề.',
 '**Mẹo:** **Hỏa → Quân/Công/Kiểm → Thương → Hộ/Cứu → Tang.**'),
('| Niên hạn xe bốn bánh chở người | **15 năm** |',
 '**Mẹo:** sát lề **25 cm**; niên hạn **tải 25 → khách 20 → bốn bánh chở người 15**, mỗi bậc **−5 năm** (đúng nhóm xe trong bảng).'),
('| Gây tai nạn rồi bỏ trốn; cố ý không cứu giúp khi có điều kiện | **Bị nghiêm cấm** |',
 '**Mẹo:** **Dừng an toàn → cứu người → báo tin → giữ hiện trường.**'),
('| Chuyển số | Quan sát đường, không nhìn xuống cần số |',
 '**Mẹo:** **Tự động: phanh trước số; số sàn: côn trước số.**'),
('| Mô tô xuống dốc | Phối hợp phanh trước, sau và tốc độ phù hợp |',
 '**Mẹo:** **Dốc: số thấp; trơn: chậm, xa, êm.**'),
('| Hộp số | Đổi tỷ số truyền, cho xe lùi |',
 '**Mẹo:** **Côn nối/ngắt — số đổi tỷ số — dầu giảm ma sát.**'),
('| Đèn cảnh báo trên đồng hồ | Nhận đúng biểu tượng của hệ thống được hỏi |',
 '**Mẹo:** **Ắc quy tích — máy phát nạp — đèn phanh báo xe sau.**'),
('| Chỉ dẫn | Thường vuông/chữ nhật xanh |',
 '**Mẹo hình thường gặp:** **Tròn đỏ cấm — tam giác vàng nguy — tròn xanh lệnh — vuông xanh dẫn.**'),
('| Cấm đỗ / cấm dừng và đỗ | **1 vạch chéo / 2 vạch chéo** |',
 '**Mẹo:** **Một chéo cấm đỗ; hai chéo cấm cả dừng, đỗ.**'),
('| Rẽ trái cắt hướng xe đối diện | Nhường xe đối diện theo quy tắc chuyển hướng |',
 '**Mẹo tại giao lộ cùng cấp:** **Không vòng nhường phải — có vòng nhường trái.**'),
]
for marker,tip in additions:
    assert s.count(marker)==1,marker
    s=s.replace(marker,marker+'\n\n'+tip,1)

assert len(re.findall(r'^# ',s,re.M))==6
assert re.findall(r'!\[[^\]]*\]\([^)]+\)',s)==re.findall(r'!\[[^\]]*\]\([^)]+\)',before)
assert p.read_text(encoding='utf-8')==before,'Concurrent change'
p.write_text(s,encoding='utf-8')
saved=p.read_text(encoding='utf-8')
assert saved==s
for block in re.findall(r'(?:^\|.*\n)+',s,re.M):
    counts={line.count('|') for line in block.splitlines()}
    assert len(counts)==1,block
for speed,subtract,distance in [(60,25,35),(80,25,55),(100,30,70),(120,20,100)]:
    assert speed-subtract==distance
print('Verified four-column speed table, 14 short memory tips, six chapters, unchanged images and correct arithmetic.')
