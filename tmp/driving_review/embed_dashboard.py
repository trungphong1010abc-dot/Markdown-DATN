from pathlib import Path
import re,json
p=Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s=p.read_text(encoding='utf-8')
start=s.index('## 5. Đèn cảnh báo — câu 227–231, 286–289, 295, 300')
end=s.index('## 6. An toàn kỹ thuật',start)
rows=[
('227','phanh_do','BRAKE, vòng tròn có “!”','Đang sử dụng **phanh đỗ**.'),
('228','ap_suat_dau','Bình dầu có giọt','**Áp suất dầu động cơ thấp** — hình bạn gửi.'),
('229','cua_mo','Xe nhìn từ trên, cửa mở','Có cửa **chưa đóng kín**.'),
('230','day_dai','Người có dây chéo','Người lái/người ngồi trước **chưa cài dây đai**.'),
('231','nhien_lieu','Trụ bơm xăng','**Sắp hết nhiên liệu**.'),
('286','nhiet_do','Nhiệt kế trên sóng nước','Nhiệt độ **nước làm mát quá cao**.'),
('287','dong_co','Hình khối động cơ','**Cần kiểm tra động cơ**.'),
('288','ap_suat_lop','Hình lốp có “!”','**Áp suất lốp không đủ**.'),
('289','abs','Chữ ABS trong vòng tròn','Hệ thống **chống bó cứng phanh bị lỗi**.'),
('295','he_thong_lai','Vô lăng có “!”','**Hệ thống lái gặp sự cố**.'),
('300','eco','Chữ ECO','Đang bật **chế độ lái tiết kiệm nhiên liệu**.'),
]
table=['## 5. Đèn cảnh báo — câu 227–231, 286–289, 295, 300','','| Hình trong bộ đề | Ký hiệu — số câu | Ý nghĩa cần chọn |','|---|---|---|']
for n,slug,name,meaning in rows:
    asset=f'images_600_cau/den_{slug}.png'
    assert (p.parent/asset).is_file(),asset
    table.append(f'| ![{name}]({asset}) | **{name}** — câu {n} | {meaning} |')
table+=['','**Phân biệt:** bình dầu = **áp suất dầu**; nhiệt kế + sóng = **nhiệt độ nước làm mát**.','',
'Ảnh và ý nghĩa đối chiếu trực tiếp [bộ 600 câu — Cục CSGT, bản PDF 2025](https://congan.cantho.gov.vn/uploads/news/2026_04/600-cau-hoi-sat-hach.pdf#page=53).','']
updated=s[:start]+'\n'.join(table)+'\n'+s[end:]
assert p.read_text(encoding='utf-8')==s
p.write_text(updated,encoding='utf-8')
assert p.read_text(encoding='utf-8')==updated
assert updated[:start]==s[:start]
assert updated.split('## 6. An toàn kỹ thuật',1)[1]==s.split('## 6. An toàn kỹ thuật',1)[1]
assert len(re.findall(r'^# ',updated,re.M))==6
for asset in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',updated):
    assert (p.parent/asset).is_file(),asset
# Verify the previous turn's folded lookup, including every question exactly once.
bank=json.loads(Path('tmp/driving_review/bank.json').read_text(encoding='utf-8'))
expected={q['n']:(1 if q['n']==352 else q['answer'][0]) for q in bank}
lookup=updated.split('<details>',1)[1]
seen={}
for a,b,values in re.findall(r'\| \[(\d+)(?:–(\d+))?\]\([^\n]+?\) \| ([1-4 ·]+) \|',lookup):
    first,last=int(a),int(b or a)
    answers=[int(v.strip()) for v in values.split('·')]
    assert len(answers)==last-first+1
    for n,v in zip(range(first,last+1),answers):
        assert n not in seen and v==expected[n]
        seen[n]=v
assert sorted(seen)==list(range(1,601))
print('Verified: 11 symbol images, 13 total local image links; only dashboard section changed; folded lookup covers all 600 answers.')
