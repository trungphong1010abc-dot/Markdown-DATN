from pathlib import Path

p=Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s=p.read_text(encoding='utf-8')
old='- **Hạng B:** ô tô ≤ 8 chỗ không kể lái xe; tải có khối lượng toàn bộ ≤ 3.500 kg.'
new='''**Các hạng GPLX từ 01/01/2025:** số chỗ **không kể lái xe**; khối lượng là **toàn bộ theo thiết kế**, không phải riêng hàng chở.

| Hạng | Được lái xe gì | Lái thêm xe hạng |
|---|---|---|
| **A1** | Mô tô 2 bánh **≤125 cm³** hoặc điện **≤11 kW** | — |
| **A** | Mô tô 2 bánh **>125 cm³** hoặc điện **>11 kW** | A1 |
| **B1** | Mô tô 3 bánh | A1 |
| **B** | Ô tô chở người **≤8 chỗ**; tải, ô tô chuyên dùng **≤3.500 kg** | — |
| **C1** | Tải, ô tô chuyên dùng **>3.500–7.500 kg** | B |
| **C** | Tải, ô tô chuyên dùng **>7.500 kg** | B, C1 |
| **D1** | Ô tô chở người **>8–16 chỗ** | B, C1, C |
| **D2** | Ô tô chở người, kể cả buýt, **>16–29 chỗ** | B, C1, C, D1 |
| **D** | Ô tô chở người, kể cả buýt, **>29 chỗ**; xe giường nằm | B, C1, C, D1, D2 |
| **BE** | Xe hạng **B** kéo rơ moóc **>750 kg** | — |
| **C1E** | Xe hạng **C1** kéo rơ moóc **>750 kg** | — |
| **CE** | Xe hạng **C** kéo rơ moóc **>750 kg**; **đầu kéo kéo sơ mi rơ moóc** | — |
| **D1E** | Xe hạng **D1** kéo rơ moóc **>750 kg** | — |
| **D2E** | Xe hạng **D2** kéo rơ moóc **>750 kg** | — |
| **DE** | Xe hạng **D** kéo rơ moóc **>750 kg**; **ô tô khách nối toa** | — |

**Rơ moóc ≤750 kg:** B được kéo với xe hạng B; C1/C với xe tải tương ứng; D1/D2/D với xe chở người tương ứng. **Trên 750 kg → hạng có E.**

[Nguồn: Điều 57](https://xaydungchinhsach.chinhphu.vn/toan-van-luat-trat-tu-an-toan-giao-thong-duong-bo-119240909105718285.htm) · [Bảng phân hạng — Cổng TTĐT Chính phủ](https://xaydungchinhsach.chinhphu.vn/tu-1-1-2025-co-nhung-hang-giay-phep-lai-xe-nao-119240812165630751.htm).
'''
assert s.count(old)==1
updated=s.replace(old,new,1)
assert p.read_text(encoding='utf-8')==s
p.write_text(updated,encoding='utf-8')
assert p.read_text(encoding='utf-8')==updated
assert updated.split('## 3. Tuổi và giấy phép lái xe')[0]==s.split('## 3. Tuổi và giấy phép lái xe')[0]
assert updated.split('## 4. Hiệu lệnh giao thông')[1]==s.split('## 4. Hiệu lệnh giao thông')[1]
print('Verified: added all 15 licence classes; only section I.3 changed.')
