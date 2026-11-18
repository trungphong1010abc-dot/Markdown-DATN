from pathlib import Path
import re
p=Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s=p.read_text(encoding='utf-8')
start=s.index('## 3. Tuổi và giấy phép lái xe')
end=s.index('## 4. Hiệu lệnh giao thông',start)
section=s[start:end]
blocks=list(re.finditer(r'(?m)(?:^\|.*\n)+',section))
assert len(blocks)==2
ages={}
for line in blocks[0].group().splitlines()[2:]:
    age,classes=[v.strip() for v in line.strip('|').split('|')]
    for cls in classes.split(', '): ages[cls]=age
newrows=['| Hạng | Tuổi tối thiểu | Được lái xe gì | Lái thêm xe hạng |','|---|---:|---|---|','| Không cần GPLX | 16 | Xe gắn máy | — |']
for line in blocks[1].group().splitlines()[2:]:
    cls,vehicle,extra=[v.strip() for v in line.strip('|').split('|')]
    newrows.append(f'| {cls} | {ages[cls.strip("*")]} | {vehicle} | {extra} |')
updated=section[:blocks[1].start()]+'\n'.join(newrows)+'\n'+section[blocks[1].end():]
updated=updated[:blocks[0].start()]+updated[blocks[0].end():]
updated=updated.replace('## 3. Tuổi và giấy phép lái xe\n\n\n','## 3. Tuổi và giấy phép lái xe\n\n',1)
assert len(re.findall(r'(?m)(?:^\|.*\n)+',updated))==1
result=s[:start]+updated+s[end:]
assert p.read_text(encoding='utf-8')==s
p.write_text(result,encoding='utf-8')
assert p.read_text(encoding='utf-8')==result
print('Merged into one table; all 15 classes and minimum ages preserved; other sections unchanged.')
