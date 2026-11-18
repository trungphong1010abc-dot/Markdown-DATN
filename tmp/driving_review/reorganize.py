from pathlib import Path
import re

p = Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s = p.read_text(encoding='utf-8')
parts = re.split(r'(?m)(?=^# [IVX]+\.)', s)
chapters = [x for x in parts if x.startswith('# ')]
assert len(chapters) == 6

def rows(ch):
    result = {}
    for line in ch.splitlines():
        if line.startswith('| ') and not line.startswith('|---'):
            cells = [x.strip() for x in line.strip('|').split('|')]
            result[cells[0]] = cells[1:]
    return result

def table(title, headers, body):
    return '\n\n## ' + title + '\n\n' + '\n'.join([
        '| ' + ' | '.join(headers) + ' |',
        '|' + '|'.join(['---']*len(headers)) + '|',
        *['| ' + ' | '.join(r) + ' |' for r in body]
    ])

def selected(data, keys):
    return [[key, *data[key]] for key in keys]

out = []
c=chapters[0]; d=rows(c)
# Keep the speed section exactly as currently written.
out.append(c.split('## Số liệu cần nhớ')[0].rstrip().replace('## Tốc độ', '## 1. Tốc độ', 1))
out.append(table('2. Khoảng cách an toàn', ['Tốc độ', 'Khoảng cách tối thiểu'], [
    ['Đúng 60 km/h', '**35 m**'],
    ['Trên 60 đến 80 km/h', '**55 m**'],
    ['Trên 80 đến 100 km/h', '**70 m**'],
    ['Trên 100 đến 120 km/h', '**100 m**'],
    ['Dưới 60 km/h', 'Phù hợp thực tế'],
]))
out.append('\n\nĐiều kiện khô ráo; thời tiết xấu phải tăng khoảng cách.')
out.append(table('3. Tuổi và giấy phép lái xe', ['Tuổi tối thiểu', 'Hạng xe'], [
    ['16', 'Xe gắn máy'], ['18', 'A1, A, B1, B, C1'],
    ['21', 'C, BE'], ['24', 'D1, D2, C1E, CE'], ['27', 'D, D1E, D2E, DE'],
]))
out.append('\n\n- **Hạng B:** ô tô ≤ 8 chỗ không kể lái xe; tải có khối lượng toàn bộ ≤ 3.500 kg.\n- **Tuổi tối đa** lái xe >29 chỗ không kể lái xe và xe giường nằm: **nam 57, nữ 55**.')
out.append(table('4. Hiệu lệnh giao thông', ['Hiệu lệnh', 'Chấp hành'], selected(d, ['Hiệu lệnh xung đột','Tay giơ thẳng đứng','Tay dang ngang'])))
out.append('\n\n## 5. Xe ưu tiên\n\n**Chữa cháy → quân sự/công an/kiểm sát, đoàn CSGT dẫn → cứu thương → hộ đê/cứu nạn/cứu hộ → tang.** Xét đúng nhiệm vụ, tín hiệu theo đề.')
out.append(table('6. Làn đường, cao tốc và hầm', ['Trường hợp', 'Quy tắc'], selected(d,['Chuyển làn','Xe chạy chậm','Cao tốc','Hầm đường bộ'])))
out.append(table('7. Nhường đường và kéo xe', ['Trường hợp', 'Quy tắc'], selected(d,['Xuống dốc gặp lên dốc trên đường hẹp','Một bên có chướng ngại vật','Tàu sắp đến','Xe kéo hỏng phanh'])))
out.append(table('8. Dừng đỗ và niên hạn', ['Nội dung', 'Giới hạn'], [
    ['Bánh xe gần lề khi dừng, đỗ đường phố', 'Cách lề **≤ 0,25 m**'],
    ['Niên hạn ô tô tải', '**25 năm**'],
    ['Niên hạn ô tô chở người thuộc diện quy định', '**20 năm**'],
    ['Niên hạn xe bốn bánh chở người', '**15 năm**'],
]))
out.append('\n\n## 9. Hành vi bị cấm\n\n**Nồng độ cồn; ma túy; đua xe trái phép → nghiêm cấm.**')

c=chapters[1];d=rows(c)
out.append('\n\n'+c.splitlines()[0])
out.append(table('1. Văn hóa và đạo đức', ['Nội dung','Ứng xử'], selected(d,['Văn hóa, đạo đức lái xe','Tranh khách, ép khách, bỏ mặc hành khách','Gặp người đi bộ qua đường','Ùn tắc'])))
out.append('\n\n**“Thiếu văn hóa”:** lấn làn, chen lấn, thúc còi…')
out.append(table('2. Tai nạn và cứu nạn', ['Tình huống','Xử lý'], selected(d,['Gặp tai nạn','Gây tai nạn rồi bỏ trốn; cố ý không cứu giúp khi có điều kiện'])))
out.append('\n\n## 3. Cháy xe\n\nDừng an toàn → sơ tán → báo cháy; xử lý theo điều kiện an toàn.')

c=chapters[2];d=rows(c)
out.append('\n\n'+c.splitlines()[0])
out.append(table('1. Khởi hành và chuyển số', ['Thao tác','Cách thực hiện'], selected(d,['Khởi hành số tự động','Khởi hành số sàn','Chân điều khiển số tự động','Chuyển số'])))
out.append(table('2. Dốc, đường trơn và ngập', ['Điều kiện','Cách xử lý'], selected(d,['Lên, xuống dốc cao','Đường trơn','Đường ngập','Mô tô xuống dốc'])))
out.append(table('3. Quay đầu, lùi và mở cửa', ['Thao tác','Cách thực hiện'], selected(d,['Quay đầu, lùi xe','Mở cửa'])))

c=chapters[3];d=rows(c)
out.append('\n\n'+c.splitlines()[0])
out.append(table('1. Động cơ và truyền lực', ['Bộ phận','Công dụng'], selected(d,['Động cơ đốt trong','Động cơ 4 kỳ','Bôi trơn','Truyền lực','Ly hợp','Hộp số'])))
out.append(table('2. Lái, phanh và an toàn', ['Bộ phận','Công dụng'], selected(d,['Lái','Phanh','Dây đai / túi khí'])))
out.append(table('3. Điện và đèn', ['Bộ phận','Công dụng'], selected(d,['Ắc quy / máy phát','Đèn phanh','Đèn cảnh báo trên đồng hồ'])))
out.append('\n\n## 4. Kiểm tra dầu\n\nLau que thăm trước khi đo; mức dầu trong khoảng **MIN–MAX**.')

c=chapters[4];d=rows(c)
out.append('\n\n'+c.splitlines()[0])
out.append(table('1. Nhận dạng nhóm biển', ['Nhóm biển','Dấu hiệu'], selected(d,['Cấm','Nguy hiểm','Hiệu lệnh','Chỉ dẫn'])))
out.append(table('2. Biển ưu tiên và dừng xe', ['Biển','Ý nghĩa / dấu hiệu'], selected(d,['Nhường đường / đường ưu tiên','STOP','Cấm đỗ / cấm dừng và đỗ'])))
out.append(table('3. Hướng đi, tốc độ và loại xe', ['Nội dung','Phân biệt'], selected(d,['Cấm rẽ trái / cấm quay đầu','Tốc độ tối đa / tối thiểu','Mô tô / xe gắn máy','Biển kèm số, mũi tên, biển phụ'])))
out.append('\n\n## 4. Minh họa câu 301\n\n![Biển báo câu 301]'+c.split('![Biển báo câu 301]',1)[1].strip())

c=chapters[5];d=rows(c)
out.append('\n\n'+c.splitlines()[0])
out.append('\n\n## 1. Thứ tự xét\n\n'+c.splitlines()[2])
out.append(table('2. Quyền ưu tiên tại giao lộ', ['Tình huống','Nhường đường'], selected(d,['Giao nhau cùng cấp, không báo hiệu vòng xuyến','Có báo hiệu vòng xuyến','Đường ưu tiên gặp đường không ưu tiên','Rẽ trái cắt hướng xe đối diện'])))
out.append('\n\n## 3. Đường hẹp và chướng ngại vật\n\n**Xuống nhường lên; bên có chướng ngại vật nhường.**')
out.append(table('4. Nhận diện vi phạm và thứ tự xe', ['Đề hỏi','Cách giải'], selected(d,['Hỏi xe vi phạm','Hỏi thứ tự xe'])))
out.append('\n\n## 5. Minh họa câu 487\n\n![Sa hình câu 487]'+c.split('![Sa hình câu 487]',1)[1])

result=''.join(out).strip()+'\n'
assert len(re.findall(r'^# ',result,re.M))==6
assert len(re.findall(r'!\[',result))==2
assert 'Số liệu cần nhớ' not in result and 'Quy tắc chọn đáp án' not in result
assert len(result)<len(s)*1.3
assert p.read_text(encoding='utf-8')==s, 'File changed since reading'
p.write_text(result,encoding='utf-8')
print('Reorganized six chapters; characters:',len(s),'->',len(result))
