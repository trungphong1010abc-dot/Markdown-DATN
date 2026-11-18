from pathlib import Path
import re, hashlib

target = Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
current = target.read_text(encoding='utf-8-sig')
original_hash = hashlib.sha256(target.read_bytes()).hexdigest()

def before(marker, addition):
    global current
    assert current.count(marker) == 1, marker
    current = current.replace(marker, addition.strip() + '\n\n' + marker, 1)

current = current.replace('# TỔNG HỢP MẸO 600 CÂU LÝ THUYẾT Ô TÔ HẠNG B', '**ÔN GIẢI 600 CÂU LÝ THUYẾT Ô TÔ HẠNG B — 6 CHƯƠNG**', 1)
current = current.replace('## ', '# ')
# Restore subordinate levels after changing only heading prefixes.
current = re.sub(r'^### ', '## ', current, flags=re.M)
current = current.replace('*Câu 181–205 · Phần này ít xuất hiện trong ảnh, bổ sung các ý cốt lõi để đủ chương.*', '*Câu 181–205 · Văn hóa giao thông, đạo đức người lái xe, kỹ năng phòng cháy, chữa cháy và cứu hộ, cứu nạn.*')

before('# Mục lục', '''
# Cách dùng để luyện đủ 600 câu

Tài liệu này cung cấp kiến thức và cách suy luận để làm bộ đề. Mở song song [PDF 600 câu của Cục CSGT](https://congan.cantho.gov.vn/uploads/news/2026_04/600-cau-hoi-sat-hach.pdf) để đọc nguyên văn từng câu, xem hình đầy đủ và kiểm tra đáp án gạch chân. Các ví dụ dưới đây là bài luyện chọn lọc; phần theo dõi cuối file giúp kiểm soát việc đã làm đủ 600 câu.

| Chương | Câu trong bộ đề | Số câu | Việc cần làm khi ôn |
|---|---|---:|---|
| I | 1–180 | 180 | Phân biệt khái niệm, điều kiện và các bảng số liệu |
| II | 181–205 | 25 | Đọc rõ đề hỏi hành vi đúng hay hành vi thiếu văn hóa |
| III | 206–263 | 58 | Nhớ thao tác theo trình tự và đúng loại xe |
| IV | 264–300 | 37 | Ghép bộ phận với công dụng; nhận diện đèn cảnh báo |
| V | 301–485 | 185 | Đọc biểu tượng, đối tượng, trị số và biển phụ |
| VI | 486–600 | 115 | Xét báo hiệu, quyền ưu tiên và xung đột hướng đi |

Phạm vi và số câu từng chương theo [hướng dẫn sử dụng bộ đề](https://xaydungchinhsach.chinhphu.vn/huong-dan-su-dung-bo-600-cau-hoi-dung-de-sat-hach-lai-xe-co-gioi-duong-bo-119250513110514585.htm).

**Mỗi lượt học:** tự chọn đáp án → giải thích bằng một câu → đối chiếu đáp án chính thức → ghi số câu sai và lý do → làm lại vào hôm sau. Chỉ đánh dấu hoàn thành khi đã làm mọi câu trong khoảng đó.

**Đọc từ khóa trước khi chọn:** “bị cấm”, “được phép”, “không được”, “tối đa”, “tối thiểu”, “không kể người lái”, “khối lượng toàn bộ” và “khối lượng hàng chuyên chở”. Hai đáp án gần giống thường khác ở chính điều kiện này.

**60 câu điểm liệt:** học riêng nhưng vẫn làm trong chương tương ứng. Mỗi đề có một câu thuộc nhóm này; trả lời sai làm bài lý thuyết không đạt. Đối chiếu danh sách tại Phụ lục 3 của [Công văn 2262/CSGT-P5](https://www.csgt.vn/upload/services/2071319603_H%C6%B0%E1%BB%9Bng%20d%E1%BA%ABn%20s%E1%BB%AD%20d%E1%BB%A5ng%20b%E1%BB%99%20c%C3%A2u%20h%E1%BB%8Fi%20s%C3%A1t%20h%E1%BA%A1ch%20GPLX%20%28CV%202262.07.5.2025%29.pdf). Đánh dấu theo danh sách chính thức, tránh đoán câu điểm liệt qua độ khó.

**Phân biệt ngân hàng đề và quy định mới:** với câu hỏi thi, kiểm tra đúng câu và đáp án trong ngân hàng được cơ sở sát hạch áp dụng. Những ghi chú pháp luật cập nhật trong bản cũ, như thời gian lái xe và mức âm lượng còi, cần đọc tách khỏi đáp án ngân hàng; không tự đổi đáp án đề bằng một con số từ văn bản khác.
''')

before('# CHƯƠNG II.', '''
## 9. Cách giải nhóm quy định và số liệu

| Dạng câu | Trình tự giải | Lỗi dễ mắc |
|---|---|---|
| Khái niệm | Xác định đối tượng → so từng điều kiện trong định nghĩa | Chọn vì có một cụm từ quen thuộc |
| Hành vi bị cấm | Đọc từng hành vi → kiểm tra toàn bộ ý trong đáp án ghép | Thấy chữ “cả hai” là chọn ngay |
| Tốc độ | Có biển riêng → trong/ngoài dân cư → loại đường → nhóm xe | Chỉ nhìn loại xe, bỏ qua loại đường |
| Khoảng cách | Xác định đúng khoảng tốc độ → xét thời tiết, mặt đường | Nhầm “đúng 60” với “trên 60” |
| GPLX | Xét số chỗ, khối lượng và rơ moóc → đối chiếu hạng | Đồng nhất tải trọng hàng với khối lượng toàn bộ |
| Nhường đường | Xác định loại giao lộ và báo hiệu → xét hướng đi | Dùng mẹo nhường phải cho cả vòng xuyến |

**Tự luyện từ bảng trong chương:**

- Xe con trên đường đôi, trong khu đông dân cư, không có biển tốc độ riêng: tra cột đường đôi → **60 km/h**. Đổi sang đường hai chiều → **50 km/h**.
- Đi đúng 60 km/h trong điều kiện áp dụng bảng khoảng cách: **35 m**. Đi 70 km/h: thuộc khoảng trên 60 đến 80 → **55 m**.
- Gặp câu hỏi có số chỗ: gạch chân cụm “không kể người lái” trước khi đối chiếu bảng hạng GPLX.

Sau mỗi câu sai, ghi rõ sai ở **loại đường / loại xe / khoảng số / điều kiện ngoại lệ**. Cách ghi này giúp sửa nguyên nhân thay vì học thuộc vị trí đáp án.
''')

before('# CHƯƠNG III.', '''
## Luyện chương II theo tình huống

Chia 25 câu thành ba lượt: **181–190**, **191–200**, **201–205**. Với mỗi lượt, tự phân loại câu hỏi trước khi trả lời:

| Nhóm | Điểm cần phân biệt |
|---|---|
| Đạo đức nghề nghiệp | Trách nhiệm với hành khách, hàng hóa và người cùng tham gia giao thông |
| Ứng xử trên đường | Nhường nhịn, chấp hành hướng dẫn, hỗ trợ người yếu thế |
| Tai nạn | Trách nhiệm của người liên quan và trách nhiệm của người chứng kiến |
| Cháy, cứu hộ, cứu nạn | Thứ tự xử lý và điều kiện an toàn nêu trong từng phương án |

**Cách loại đáp án:** đánh dấu hành vi làm tăng nguy hiểm, trốn tránh trách nhiệm hoặc cản trở cứu giúp; sau đó đọc đầy đủ các phương án còn lại. Nếu đề hỏi hành vi *thiếu văn hóa*, chọn đúng hành vi sai mà đề yêu cầu nhận diện.

**Bài tự kiểm:** sau mỗi câu về tai nạn hoặc cháy, tự nhắc lại ai phải hành động, hành động gì trước và vì sao. Học phần sơ cứu theo đúng câu hỏi chính thức và hướng dẫn của người có chuyên môn.
''')

before('# CHƯƠNG IV.', '''
## Luyện chương III theo trình tự thao tác

Chia câu **206–263** thành các lượt **206–220**, **221–240**, **241–263**. Khi gặp câu về thao tác, viết nháp chuỗi hành động rồi mới xem đáp án.

| Dạng câu | Cách đọc để chọn |
|---|---|
| Khởi hành | Xác định số sàn/số tự động; đối chiếu từng bước giữ phanh, chọn số và cho xe chuyển động |
| Tăng, giảm số | Xét tốc độ và tình trạng đường; phân biệt thao tác côn, ga, số |
| Dốc, đường trơn, đường vòng | Tìm phương án kiểm soát tốc độ và giữ chuyển động ổn định |
| Mở cửa, lùi, quay đầu | Kiểm tra quan sát và bảo đảm khoảng trống trước thao tác |
| Tình huống khẩn cấp | Đọc đúng sự cố; loại phương án xử lý đột ngột làm mất kiểm soát |

**Cặp dễ nhầm:** đạp côn dùng cho xe số sàn; giữ phanh trước khi chọn số là nội dung trọng tâm khi khởi hành xe số tự động. Đọc loại xe ở đầu câu để tránh ghép thao tác của hai loại xe.

Không học “đáp án dài nhất”. Hãy đọc từng bước: chỉ một thao tác sai cũng làm cả phương án sai.
''')

before('# CHƯƠNG V.', '''
## 3. Luyện chương IV theo chức năng và biểu tượng

Chia câu **264–300** thành các lượt **264–280**, **281–290**, **291–300**. Tự che cột công dụng trong bảng và trả lời bằng một câu trước khi mở đáp án.

**Ba cặp cần phân biệt:** ly hợp ngắt/nối truyền động; hộp số đổi tỷ số truyền. Ắc quy tích trữ điện; máy phát tạo điện. Hệ thống lái đổi hướng; hệ thống phanh giảm tốc, dừng và giữ xe.

Với câu có hình trên bảng đồng hồ, mở hình gốc trong PDF, vẽ lại biểu tượng đơn giản vào nháp và ghi tên hệ thống tương ứng. So sánh các hình dễ nhầm theo **hình dạng**, không chỉ theo màu. Lập nhóm riêng cho câu đã nhận sai biểu tượng.

**Tự kiểm:** nếu bỏ hình minh họa mà vẫn chọn theo vị trí đáp án cũ thì chưa thuộc biểu tượng; đổi thứ tự phương án và thử lại.
''')

before('# CHƯƠNG VI.', '''
## 3. Đọc hình và đối chiếu biển báo

![Ba biển trong câu 301: cấm ô tô, cấm ô tô khách và ô tô tải, cấm ô tô tải](images_600_cau/bien_bao_cau_301.png)

*Hình biển báo trong câu 301, trích vùng hình từ ảnh xem trước sách trên [FAHASA](https://www.fahasa.com/600-cau-hoi-dung-cho-sat-hach-cap-giay-phep-lai-xe-co-gioi-duong-bo.html), tìm bằng công cụ tìm kiếm ảnh. Đọc nguyên văn câu và đáp án tại [PDF chính thức, trang PDF 71](https://congan.cantho.gov.vn/uploads/news/2026_04/600-cau-hoi-sat-hach.pdf#page=71).*

**Ví dụ câu 301:** đề nêu phạm vi cấm các loại xe cơ giới với các ngoại lệ cụ thể → chọn **biển 1**. Điểm phân biệt nằm ở phạm vi áp dụng của biển, không phải chỉ ở việc cả ba biển đều có viền đỏ.

**Quy trình giải một câu biển báo:**

1. Đọc đề hỏi “cấm”, “được phép”, “bắt đầu” hay “hết”.
2. Nhận dạng từng biển bằng hình dạng và biểu tượng.
3. Đọc trị số, mũi tên và biển phụ nếu có.
4. Xét riêng từng biển với phương tiện được hỏi.
5. Ghép các biển đúng rồi đối chiếu phương án.

| Cặp cần luyện cùng nhau | Chi tiết cần nhìn |
|---|---|
| Cấm rẽ / cấm quay đầu | Hướng mũi tên bị gạch |
| Cấm đỗ / cấm dừng và đỗ | Một vạch chéo / hai vạch chéo |
| Tốc độ tối đa / tối thiểu | Nhóm biển và màu nền |
| Cấm vào / đường một chiều | Ý nghĩa chiều đi và hướng được phép |
| Hạn chế khối lượng / tải trọng trục | Hình xe, hình trục và trị số |
| Đường ưu tiên / giao với đường ưu tiên | Hình thoi / tam giác ngược |
| Bắt đầu / kết thúc hiệu lực | Biển hết hạn chế và phạm vi nêu trong đề |

**Chia lượt luyện:** 301–330; 331–360; 361–390; 391–420; 421–450; 451–485. Mỗi lần sai, lưu số câu và hai biển đã nhầm để học cạnh nhau. Khi làm lại, đọc tên biển thành tiếng trước khi chọn.
''')

before('# BẢNG TỔNG KẾT', '''
## 3. Ví dụ có hình: câu 487

![Sa hình câu 487 gồm xe tải, xe mô tô, xe khách và xe con tại giao lộ có biển ưu tiên](images_600_cau/sa_hinh_cau_487.png)

*Hình trích từ ảnh giới thiệu ứng dụng tại [J2TEAM Launch](https://launch.j2team.dev/products/app-on-thi-gplx-600-cau-moi-nhat-khong-quang-cao), tìm bằng công cụ tìm kiếm ảnh. Đối chiếu câu 487 tại [PDF chính thức, trang PDF 131](https://congan.cantho.gov.vn/uploads/news/2026_04/600-cau-hoi-sat-hach.pdf#page=131).*

**Phân tích hình:** xe tải và mô tô nằm trên nhánh đường ưu tiên; xe khách và xe con gặp biển nhường đường. Xét hai xe trên đường ưu tiên trước: xe tải đi thẳng, mô tô rẽ trái nên mô tô nhường xe tải đối diện. Tiếp đó xe khách đi thẳng trước xe con rẽ trái đối diện.

**Kết quả:** xe tải → xe mô tô → xe khách → xe con; tương ứng phương án **2** trong câu 487 của bản PDF đã dẫn. Khi phần mềm đảo đáp án, chọn theo nội dung thứ tự xe.

## 4. Cách giải các dạng sa hình

| Đề hỏi | Cách xử lý |
|---|---|
| Xe nào đi đúng | Kiểm tra riêng từng xe với biển, làn, vạch và hướng mũi tên |
| Thứ tự các xe | Chọn xe được đi trước, loại khỏi hình rồi xét các xe còn lại |
| Xe nào vi phạm | Nêu chính xác biển hoặc quy tắc mà từng xe vi phạm |
| Xe của bạn xử lý thế nào | Đặt mình đúng vị trí xe được hỏi; xét nguy cơ và quyền ưu tiên |

**Mẫu nháp:** “Xe A nhường xe B vì …”. Nếu chưa điền được lý do, xem lại biển ở từng nhánh và hướng di chuyển. Không dùng kích thước hoặc màu xe để suy ra quyền ưu tiên.

**Chia lượt luyện:** 486–505; 506–525; 526–545; 546–565; 566–585; 586–600. Với câu sai, đánh dấu lỗi **bỏ sót biển / nhầm hướng / nhầm xe ưu tiên / nhầm quy tắc nhường đường** rồi giải lại từ đầu.
''')

before('# Nguồn tham khảo', '''
# Theo dõi luyện đủ 600 câu

Các ô dưới đây để người học tự đánh dấu; chưa có ô nào được coi là đã hoàn thành. Sau lượt đầu, làm lại mọi câu sai và toàn bộ nhóm điểm liệt. Khi luyện đề tổng hợp, quay lại chương chứa câu sai để ôn đúng nguyên nhân.

| Chương | Các lượt luyện |
|---|---|
| I | ☐ 1–30 · ☐ 31–60 · ☐ 61–90 · ☐ 91–120 · ☐ 121–150 · ☐ 151–180 |
| II | ☐ 181–190 · ☐ 191–200 · ☐ 201–205 |
| III | ☐ 206–220 · ☐ 221–240 · ☐ 241–263 |
| IV | ☐ 264–280 · ☐ 281–290 · ☐ 291–300 |
| V | ☐ 301–330 · ☐ 331–360 · ☐ 361–390 · ☐ 391–420 · ☐ 421–450 · ☐ 451–485 |
| VI | ☐ 486–505 · ☐ 506–525 · ☐ 526–545 · ☐ 546–565 · ☐ 566–585 · ☐ 586–600 |

**Mẫu ghi câu sai ngay trong file:**

| Số câu | Đã hiểu sai ở đâu | Quy tắc cần nhớ | Làm lại lần 1 | Làm lại lần 2 |
|---|---|---|---|---|
| … | … | … | ☐ | ☐ |

**Khi luyện đề hạng B:** cấu trúc 30 câu gồm 8 câu quy định, 1 câu điểm liệt, mỗi chương II–IV có 1 câu, 9 câu báo hiệu và 9 câu sa hình. Dùng cấu trúc này để luyện phối hợp; phạm vi học vẫn là toàn bộ 600 câu. [Nguồn cấu trúc đề](https://xaydungchinhsach.chinhphu.vn/huong-dan-su-dung-bo-600-cau-hoi-dung-de-sat-hach-lai-xe-co-gioi-duong-bo-119250513110514585.htm).

**Nguồn ảnh:** Google Images không truy cập được trực tiếp trong phiên chỉnh sửa; hai ảnh được tìm qua công cụ tìm kiếm ảnh và tải từ trang nguồn nêu dưới hình. Ảnh chỉ được cắt vùng minh họa, giữ nguyên biển báo, phương tiện và mũi tên. Các tệp PNG nằm cạnh tài liệu để hiển thị khi đọc ngoại tuyến.
''')

current = current.replace('7. [Bảng tổng kết', '7. [Bảng tổng kết', 1)
# Add stable anchors to match existing contents links.
anchors = ['chương-i-quy-định-chung-và-quy-tắc-giao-thông','chương-ii-văn-hóa-giao-thông-và-cứu-hộ-cứu-nạn','chương-iii-kỹ-thuật-lái-xe','chương-iv-cấu-tạo-và-sửa-chữa','chương-v-báo-hiệu-đường-bộ','chương-vi-sa-hình-và-xử-lý-tình-huống','bảng-tổng-kết-học-thuộc-nhanh']
heads = re.findall(r'^# (?:CHƯƠNG [IVX]+\.|BẢNG TỔNG KẾT).*$', current, re.M)
assert len(heads)==7
for h, a in zip(heads, anchors):
    current=current.replace(h, '<a id="'+a+'"></a>\n\n'+h, 1)
current=current.replace('7. [Bảng tổng kết học thuộc nhanh](#bảng-tổng-kết-học-thuộc-nhanh)', '7. [Bảng tổng kết học thuộc nhanh](#bảng-tổng-kết-học-thuộc-nhanh)\n8. [Theo dõi luyện đủ 600 câu](#theo-dõi-luyện-đủ-600-câu)')

assert hashlib.sha256(target.read_bytes()).hexdigest()==original_hash, 'File changed during edit'
target.write_text(current, encoding='utf-8')
print('Updated', target, 'lines:', len(current.splitlines()))
