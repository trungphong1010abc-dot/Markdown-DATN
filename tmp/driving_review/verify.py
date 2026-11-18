from pathlib import Path
import re
p=Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s=p.read_text(encoding='utf-8')
images=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s)
assert len(images)==2
for image in images:
    assert (p.parent/image).is_file(), image
section=s.split('# Theo dõi luyện đủ 600 câu',1)[1].split('**Mẫu ghi',1)[0]
ranges=re.findall(r'☐ (\d+)–(\d+)',section)
numbers=[i for a,b in ranges for i in range(int(a),int(b)+1)]
assert numbers==list(range(1,601))
assert len(re.findall(r'^# CHƯƠNG ',s,re.M))==6
assert '\ufffd' not in s
for a in re.findall(r'\]\(#([^)]*)\)',s):
    assert f'id="{a}"' in s or a=='theo-dõi-luyện-đủ-600-câu'
print('Verified: 6 chapters; exact coverage 1-600; 2 local images; contents anchors; UTF-8.')
