from pathlib import Path
import re
p=Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s=p.read_text(encoding='utf-8')
original=s
remove=[
'**Mẹo theo mốc trên:**',
'**Mẹo:** **Người–Đèn–Biển–Vạch;',
'**Mẹo:** sát lề',
'**Mẹo:** **Dừng an toàn',
'**Mẹo:** **Dốc:',
'**Mẹo:** **Côn nối/ngắt',
'**Mẹo:** **Ắc quy tích',
'**Mẹo hình thường gặp:**',
]
for prefix in remove:
    matches=[line for line in s.splitlines() if line.startswith(prefix)]
    assert len(matches)==1,prefix
    s=s.replace(matches[0]+'\n\n','',1)
old='**Mẹo:** **18 → 21 → 24 → 27**, mỗi bậc **+3 tuổi**; tuổi tối đa **nữ 55, nam +2**.'
assert old in s
s=s.replace(old,'**Mẹo:** **18 → 21 → 24 → 27**, mỗi bậc **+3 tuổi**.',1)
assert [l for l in original.splitlines() if l.startswith('|')]==[l for l in s.splitlines() if l.startswith('|')]
assert len(re.findall(r'^# ',s,re.M))==6
assert p.read_text(encoding='utf-8')==original
p.write_text(s,encoding='utf-8')
assert p.read_text(encoding='utf-8')==s
tips=[l for l in s.splitlines() if l.startswith('**Mẹo')]
assert len(tips)==6
print('Removed 8 forced/repetitive tips; kept 6; tables and figures unchanged.')
