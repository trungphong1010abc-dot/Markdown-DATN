from pathlib import Path
import json,re,sys

p=Path(r'C:\Users\Public\ô tô\MEO_600_CAU_LY_THUYET_O_TO_HANG_B_6_CHUONG.md')
s=p.read_text(encoding='utf-8'); original=s
pdf='https://congan.cantho.gov.vn/uploads/news/2026_04/600-cau-hoi-sat-hach.pdf'
def insert_before(marker,text):
    global s
    assert s.count(marker)==1,marker
    s=s.replace(marker,text.strip()+'\n\n'+marker,1)
def replace(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new,1)

# Repair exceptions omitted by the previous compression; numerical limits stay unchanged.
replace('| Trong dân cư | Ô tô thông thường |','| Trong dân cư | Ô tô, mô tô (trừ các nhóm xe riêng dưới đây) |')
replace('Ô tô ≤ 28 chỗ, không kể lái xe; tải ≤ 3,5 tấn','Ô tô ≤ 28 chỗ, không kể lái xe (trừ buýt); tải ≤ 3,5 tấn')
replace('Ô tô > 28 chỗ; tải > 3,5 tấn','Ô tô > 28 chỗ (trừ buýt); tải > 3,5 tấn (trừ xi téc)')
replace('Buýt; mô tô; đầu kéo kéo sơ mi rơ moóc thông thường','Buýt; mô tô; đầu kéo kéo sơ mi rơ moóc (trừ xi téc); ô tô chuyên dùng (trừ trộn vữa, bê tông)')
replace('Ô tô kéo rơ moóc; trộn bê tông; xi téc','Ô tô kéo rơ moóc, kéo xe khác; trộn vữa, bê tông; xi téc và đầu kéo/rơ moóc xi téc')
replace('Áp dụng khi không có biển tốc độ riêng; số làn dưới đây là làn xe cơ giới.', 'Áp dụng ngoài cao tốc, khi không có biển tốc độ riêng; số làn là **làn xe cơ giới**; tấn ở bảng này là **trọng tải hàng**, khác khối lượng toàn bộ ở bảng GPLX.')
replace('| Tay giơ thẳng đứng | Các hướng dừng |','| Tay giơ thẳng đứng | Các hướng dừng; xe đã trong giao lộ được đi tiếp |')
replace('| Niên hạn ô tô chở người thuộc diện quy định |','| Niên hạn ô tô chở người >8 chỗ, không kể lái xe, thuộc diện quy định |')

insert_before('## 2. Khoảng cách an toàn','''**Câu 144–157:** mô tô khác xe gắn máy; xe gắn máy thuộc nhóm **40 km/h**. Xe buýt không áp dụng hàng **90–80**.''')
insert_before('## 5. Xe ưu tiên','''| Tín hiệu / báo hiệu | Chấp hành |
|---|---|
| Đèn vàng (câu 40) | Dừng trước vạch; đã trên/qua vạch được đi tiếp |
| Vàng nhấp nháy | Được đi nhưng quan sát, giảm tốc, nhường đường |
| Biển tạm trái biển cố định (39) | Theo **biển tạm** |

''')
insert_before('## 7. Nhường đường và kéo xe','''**Cao tốc (111–117, 248–250):** nhập làn phải nhường xe đang chạy, dùng làn tăng tốc; ra dùng làn giảm tốc. Quá lối ra → đi lối kế tiếp. Cấm lùi, quay đầu, chạy làn khẩn cấp để tránh ùn tắc. Xe hỏng: bật cảnh báo; không vào được làn khẩn cấp → đặt cảnh báo phía sau **≥150 m**, báo đơn vị quản lý/CSGT. Mô tô, xe gắn máy, xe thô sơ, xe bốn bánh có động cơ và người đi bộ không đi cao tốc.

**Hầm (103):** gặp sự cố → vào chỗ dừng khẩn cấp; không di chuyển được → bật đèn, đặt cảnh báo sau xe.
''')
insert_before('## 8. Dừng đỗ và niên hạn','''**Đường hẹp (88):** xe gần chỗ tránh hơn phải vào tránh. **Kéo xe (104–106):** xe được kéo phải còn hệ thống lái, có người điều khiển; nối chắc, có báo hiệu. **Đường sắt (99–102):** không rào vẫn dừng, nhìn hai phía; xe mắc kẹt → lập tức báo hiệu dừng tàu và bảo đảm an toàn.
''')
insert_before('## 9. Hành vi bị cấm','''**Dừng khác đỗ (14–15):** dừng = tạm thời, giữ máy và vị trí lái trừ ngoại lệ làm việc với xe có biện pháp an toàn; đỗ = không giới hạn thời gian, kéo phanh đỗ trước khi rời xe; đỗ dốc đánh lái về lề, chèn bánh.

**Cấm dừng/đỗ (59–62):** miệng cống/hầm kỹ thuật, chỗ lấy nước chữa cháy, phạm vi an toàn đường sắt; song song xe khác, bên trái đường một chiều, đường cong/đầu dốc khuất tầm nhìn. Đường phố hẹp: cách xe đỗ ngược chiều **≥20 m**.
''')
insert_before('# II. Văn hóa, phòng cháy và cứu nạn — câu 181–205','''**Cấm thêm (19–32, 52):** rải vật sắc nhọn/chất trơn; giao xe cho người thiếu tuổi, thiếu GPLX hoặc hết điểm; dùng tay cầm và sử dụng điện thoại khi lái; sửa số khung/máy, biển số trái phép; lạng lách, chống người thi hành công vụ.

## 10. Khái niệm — câu 1–18

| Từ khóa | Nghĩa cần chọn |
|---|---|
| Phần đường xe chạy / làn đường | Phần cho xe đi / phần chia dọc, đủ rộng cho xe an toàn |
| Khổ giới hạn | Khoảng trống **rộng và cao**, đủ cho xe cùng hàng đi qua |
| Dải phân cách / vạch | Tách chiều/phần đường / chia làn, chỉ vị trí, hướng và chỗ dừng |
| Người lái xe / người điều khiển phương tiện | Lái **xe cơ giới** / điều khiển cơ giới, thô sơ, máy chuyên dùng |
| Người tham gia / điều khiển giao thông | Gồm cả người được chở, đi bộ, dẫn vật nuôi / CSGT và người được giao hướng dẫn |
| Xe cơ giới / thô sơ | Ô tô, rơ moóc, mô tô, gắn máy, bốn bánh động cơ… / xe đạp, đạp điện, xích lô, xe lăn, vật nuôi kéo… |
| Phương tiện đường bộ | Cơ giới + thô sơ + xe máy chuyên dùng |
| Đường cao tốc | Hai chiều riêng, ra/vào nơi nhất định, không giao cùng mức |
| Thiết bị an toàn trẻ em | Giữ trẻ ở tư thế ngồi/nằm, hạn chế dịch chuyển khi va chạm/giảm tốc |
| Phân loại theo chức năng | Chính, nhánh, gom, bên, công cộng, nội bộ, đi bộ, xe đạp, đường khác |

## 11. Vượt, chuyển hướng và đèn/còi — câu 43–58, 78–86, 108–110

| Trường hợp | Quy tắc |
|---|---|
| Vượt trên đường mỗi chiều 1 làn cơ giới | Thông thường vượt **trái**; vượt phải khi xe trước rẽ trái hoặc xe chuyên dùng làm việc cản bên trái |
| Xe sau xin vượt | Đủ an toàn: giảm tốc, xi nhan phải, sát phải; chưa an toàn: xi nhan trái báo chưa vượt |
| Cấm vượt | Cầu hẹp 1 làn, cong/khuất tầm nhìn, giao lộ, đường ngang đường sắt, xe ưu tiên; phía trước vướng hoặc xe trước đang xin vượt |
| Chuyển làn | Nơi cho phép, mỗi lần **1 làn liền kề**; báo trước, nhìn cả trước/sau/hai bên |
| Chuyển hướng | Giảm tốc, báo liên tục, về làn gần hướng rẽ; nhường người đi bộ, xe thô sơ, xe ngược chiều |
| Cấm quay đầu | Nơi người đi bộ qua, cầu/đầu cầu/gầm cầu, ngầm, giao đường sắt, hẹp/dốc/khuất, cao tốc, hầm, một chiều |
| Cấm lùi | Một chiều, cấm dừng, vạch qua đường, giao lộ/đường sắt, khuất tầm nhìn, hầm, cao tốc |
| Còi trong dân cư/cơ sở khám chữa bệnh | **5h–22h**, trừ nơi cấm còi; xin vượt **22h–5h chỉ dùng đèn** |
| Đèn cốt | Dân cư có chiếu sáng hoạt động, trong hầm; hạ pha khi gặp xe ngược chiều |

## 12. Mô tô, hành khách và trẻ em — câu 42, 63–77, 164, 174

| Nội dung | Quy tắc |
|---|---|
| Mũ bảo hiểm | Đúng chuẩn, cài đúng quai; câu 75 hỏi vi phạm: phạt cả người lái và người ngồi, xét ngoại lệ trong đề |
| Mô tô/gắn máy chở tối đa 2 người phía sau | Cấp cứu, áp giải, trẻ **<12 tuổi**, người già yếu/khuyết tật |
| Người lái mô tô bị cấm | Buông hai tay, đứng/nằm lái, dàn ngang, dùng ô/tai nghe (trừ trợ thính), kéo đẩy, chở cồng kềnh |
| Người ngồi sau bị cấm | Dùng ô; mang vật cồng kềnh; bám, kéo, đẩy xe khác |
| Xuống phà | Cơ giới/máy chuyên dùng trước; thô sơ/người đi bộ sau |
| Trẻ **<10 tuổi và <1,35 m** trên ô tô (42) | Không cùng hàng ghế lái, trừ xe 1 hàng ghế; dùng thiết bị an toàn phù hợp |
| Xe đưa đón trẻ/học sinh (174) | Camera, chống bỏ quên, ghế/đai phù hợp, màu quy định; niên hạn **≤20 năm** |

## 13. Giấy tờ, điểm GPLX và vận tải — câu 136–143, 168–180

| Nội dung | Chọn theo bộ đề |
|---|---|
| Người lái / tập lái | Đủ tuổi, sức khỏe, GPLX còn điểm/hiệu lực / đúng xe, tuyến, có giáo viên bảo trợ |
| Giấy tờ | Đăng ký, GPLX, kiểm định, bảo hiểm bắt buộc; được xuất trình qua định danh điện tử nếu đã tích hợp |
| Điểm GPLX (140–141) | **12 điểm**; chưa hết điểm và 12 tháng không bị trừ → phục hồi; hết điểm → sau **≥6 tháng**, kiểm tra đạt mới phục hồi |
| Thu hồi GPLX (139) | Không đủ sức khỏe; cấp sai; quá hạn tạm giữ/hết thời hiệu mà không đến nhận, không lý do chính đáng |
| Đăng ký xe chưa thu hồi (142) | Người đứng tên tiếp tục chịu trách nhiệm chủ xe |
| Giám sát hành trình (143) | Ô tô kinh doanh vận tải, đầu kéo, cứu thương; đọc đủ các nhóm trong đáp án |
| Thời gian trong **câu 171–172 bản đề 2025** | **≤4 giờ liên tục; ≤10 giờ/ngày** |
| Hành khách / trước khởi hành | Đúng điểm, tuyến; không chở nóc/khoang hàng / kiểm tra an toàn xe, hướng dẫn an toàn và thoát hiểm |
| Hàng nguy hiểm / siêu trường, siêu trọng | Giấy phép, áp tải khi cần / đúng tốc độ giấy phép, báo kích thước, hỗ trợ khi cần |
| Động vật sống / xe cứu hộ | Đủ giấy tờ, xe phù hợp, vệ sinh phòng dịch / nhận diện, giám sát, đúng khối lượng xe và xe được cứu hộ |
| Xe nước ngoài, tay lái phải (177) | Theo pháp luật/điều ước, đúng tuyến–giờ–phạm vi phép; tay lái phải đi đoàn có hướng dẫn |

''')

insert_before('## 3. Cháy xe','''**Câu 194:** người gây/liên quan tai nạn ở lại hiện trường, cung cấp thông tin; ngoại lệ cấp cứu hoặc bị đe dọa phải trình báo ngay. **186, 193:** qua vũng nước đi chậm tránh bắn người khác; chỉ bấm còi khi cần. **181–185:** giữ xe tốt, tiết kiệm, kỷ luật, tôn trọng khách, giúp đồng nghiệp.

**Sơ cứu — đáp án trong bộ đề:** **188** máu phun tia theo nhịp → chặn động mạch; **196** không còn hô hấp → nằm ngửa, khai thông đường thở, hô hấp nhân tạo; **205** bỏng → gọi 115, loại nguồn bỏng, nước sạch/khăn mát (không quá lạnh), đưa cơ sở y tế.
''')
replace('Dừng an toàn → sơ tán → báo cháy; xử lý theo điều kiện an toàn.', 'Dừng an toàn, tránh nơi đông người/chất cháy → tắt khóa điện → sơ tán, gọi **114**. **202:** không độ điện, để chất cháy trong xe; kiểm tra/bảo dưỡng, sạc đúng cách. **203:** chỉ dập khi có khả năng an toàn; nhiên liệu trào/cháy dữ dùng phương tiện chữa cháy phù hợp, không áp dụng cách dập tùy tiện.')

insert_before('# IV. Cấu tạo, sửa chữa — câu 264–300','''## 4. Tư thế, đường khó và xe đặc biệt — câu 208–226, 232–263

| Tình huống | Thao tác cần nhớ |
|---|---|
| Ghế, tay lái / chỉnh ghế khi máy nổ | Đạp phanh/ga thuận, lưng thẳng; tay trái **9–10h**, phải **2–4h** / cần số **N, P hoặc số 0** |
| Phanh tay cơ khí (208) | Bóp khóa, hạ hết; kẹt khóa thì kéo lên rồi bóp |
| Khởi hành số sàn (209) | Quan sát → côn hết → số 1 → nhả phanh tay, báo hiệu → phối hợp ga/côn; giữ nửa côn khoảng **3 giây** theo câu hỏi |
| Quay đầu nơi nguy hiểm (210) | Đầu xe về phía nguy hiểm, đuôi về phía an toàn |
| Rãnh lớn / ổ gà | Số 1, lần lượt bánh trước rồi sau / giảm tốc, số thấp, đều ga |
| Qua đường sắt | Dừng, nhìn hai phía; an toàn mới qua, **không đổi số khi đang qua** |
| Xe tự đổ (220) | Nền cứng phẳng, dừng hẳn, phanh đỗ rồi nâng ben; hạ hết thùng trước khi chạy |
| Ngập / mưa, sương mù | Đủ khả năng mới qua, số thấp, đều ga / cốt, đèn sương mù nếu có, gạt nước, chậm và xa |
| Pha đối diện gây chói | Giảm tốc, giữ lái, nhìn chếch phải; giữ đèn cốt |
| Vượt xe dài/container | Tránh điểm mù, báo xin vượt, đủ an toàn vượt dứt khoát; đủ khoảng trống mới về làn |
| Ô tô điện xuống dốc / qua ngập (262–263) | Kiểm tra pin, an toàn; dùng tái sinh và phanh chân / đúng khả năng lội nước, chậm, đều ga, không tạo sóng |
| Mô tô: ga, phanh, gương (242, 255, 258–261) | Tăng ga từ từ, giảm nhanh; giảm ga + phối hợp hai phanh; gương nhìn sau hai bên |
| Mô tô: đường xấu, nhỏ hẹp (261) | Chậm, nhìn **5–10 m** trước; tránh phanh trước làm khóa bánh, giữ trọng tâm ổn định |
| Tiết kiệm, môi trường (232–233) | Bảo dưỡng, lộ trình, lốp đúng áp suất, tốc độ phù hợp; xăng/khí sinh học |

''')
replace('| Động cơ 4 kỳ | 4 hành trình pít tông trong một chu trình |','| Động cơ 4 kỳ | 4 hành trình, **1 lần sinh công** trong một chu trình |')
replace('| Bôi trơn | Giảm ma sát, mài mòn |','| Bôi trơn | Giảm ma sát/mòn; làm kín, sạch, mát, chống gỉ |')
replace('| Đèn phanh | Báo xe sau biết xe đang phanh |','| Đèn phanh mô tô (285) | Bản đề chọn cả hai: báo giảm tốc và định vị ban đêm |')
replace('| Đèn cảnh báo trên đồng hồ | Nhận đúng biểu tượng của hệ thống được hỏi |','| Dụng cụ (296–299) | Kích nâng xe; búa phá kính; bình chữa cháy; nút tam giác báo nguy |')
insert_before('# V. Biển báo — câu 301–485','''## 5. Đèn cảnh báo — câu 227–231, 286–289, 295, 300

| Biểu tượng | Ý nghĩa |
|---|---|
| Phanh đỗ / bình dầu / cửa mở | Đang phanh đỗ / áp suất dầu thấp / cửa chưa kín |
| Người có dây chéo / trụ bơm | Chưa cài dây đai / sắp hết nhiên liệu |
| Nhiệt kế trên sóng / hình động cơ | Nước làm mát quá nóng / cần kiểm tra động cơ |
| Lốp có “!” / ABS / vô lăng có “!” | Thiếu áp suất lốp / lỗi ABS / lỗi hệ thống lái |
| ECO | Chế độ tiết kiệm nhiên liệu đang bật |

## 6. An toàn kỹ thuật — câu 265–274

| Bộ phận / tình trạng | Yêu cầu / nguyên nhân |
|---|---|
| Kính / lốp | Kính an toàn, nhiều lớp, rõ hình / đúng cỡ–áp suất, không phồng; cùng trục cùng loại |
| Lái / dây đai | Nhẹ, chính xác, không va chạm cơ cấu / chắc, không rách, khóa tốt, giật thì hãm |
| Đèn / ống xả | Đủ pha, cốt, soi biển, phanh, tín hiệu / giảm thanh–khói; không xả trước hoặc phải, không gây cháy |
| Bảo dưỡng | Ngăn/phát hiện hỏng, giảm mòn, giữ tính năng, kéo dài tuổi thọ |
| Diesel không nổ (272) | Hết nhiên liệu, tắc lọc nhiên liệu/khí, nhiên liệu lẫn khí/tạp chất |

''')
replace('## 4. Minh họa câu 301','## 6. Minh họa câu 301')
insert_before('## 6. Minh họa câu 301','''## 4. Biển dễ nhầm — câu 301–475

| Nhóm | Dấu hiệu quyết định |
|---|---|
| Cấm vượt (308–312) | Hai ô tô, một đỏ: cấm ô tô vượt xe cơ giới khác theo phạm vi biển; hình tải: cấm tải thuộc phạm vi biển vượt; gạch chéo là hết cấm |
| Cấm đỗ chẵn/lẻ (327–328) | **I: ngày lẻ; II: ngày chẵn**; đọc biển kết hợp |
| Cấm đi ngược chiều / đường cấm (325–330) | Đỏ có vạch trắng ngang / tròn viền đỏ, trắng trống; dừng STOP vẫn áp dụng xe ưu tiên |
| Khối lượng, trục, cao, rộng, dài (336–359) | Xét cả xe và hàng, đúng đại lượng ghi biển; quá giới hạn thì xe ưu tiên cũng không qua |
| Biển phụ (347–355) | Phân biệt **chiều dài đoạn hiệu lực** với **khoảng cách đến chỗ áp dụng**; mũi tên chỉ phía/đối tượng |
| Tốc độ/khu vực (335, 360–366, 435–446) | Đọc số, giờ/biểu tượng ban đêm, từng làn; phân biệt hết tốc độ tối đa, tối thiểu, hết cấm, hết khu vực |
| Đường sắt (371–379) | Hàng rào: có rào; đầu máy: không rào; chữ X: vị trí giao cắt; vạch chéo: báo khoảng cách tới giao cắt |
| Đường ưu tiên (380–388) | Thoi vàng: ưu tiên; thoi gạch: hết; tam giác ngược: nhường; sơ đồ đường nét đậm: đường ưu tiên |
| Qua đường hẹp (390–391) | Tròn: nhường xe ngược; vuông xanh: được ưu tiên; nhìn đúng hướng mũi tên |
| Hai chiều / đường đôi (389–397) | Hai mũi tên ngược: hai chiều; có dải giữa: đường đôi; dải giữa kết thúc: hết đường đôi |
| Nguy hiểm (398–425) | Nhìn đúng phía: hẹp, vực, đá lở, dốc; phân biệt cầu hẹp/cầu quay, đường lồi lõm/gồ giảm tốc, nền yếu/sỏi bắn |
| Hiệu lệnh hướng / chỉ dẫn một chiều (431–434) | Tròn xanh: hướng phải theo; chữ nhật xanh: đường một chiều; đọc hướng trên từng làn |
| Chỉ dẫn (444–469) | Phân biệt cầu vượt liên thông/cắt qua, đường cụt, làn riêng, nhập làn, cứu nạn, dịch vụ; số mét là khoảng cách được chỉ dẫn |
| Chướng ngại, đảo (455, 470–475) | Đi đúng phía mũi tên cho phép; có thể trái, phải hoặc cả hai; biển đảo buộc vòng theo chiều chỉ |

## 5. Vạch đường — câu 476–485

| Vạch | Cách đọc |
|---|---|
| **Vàng / trắng** | Chia hai chiều ngược nhau / chia làn cùng chiều |
| **Liền / đứt / liền–đứt** | Không đè, không lấn / được cắt khi an toàn / chỉ phía nét đứt được cắt |
| Mũi tên làn | Theo đúng hướng được vẽ |
| Vạch đặc biệt (483–485) | Cự ly xe; báo sắp có vạch người đi bộ; vị trí dừng xe buýt — xem đúng hình |

''')
insert_before('## 5. Minh họa câu 487','''**Các tình huống cuối bộ đề (564–600):**

| Tình huống | Chọn cách xử lý |
|---|---|
| Người đi bộ/xe đạp đang cắt hướng rẽ | Giảm tốc, nhường rồi mới rẽ |
| Xe trước lùi, xin chuyển làn | Giảm tốc hoặc dừng nhường, giữ khoảng trống |
| Xe đối diện vượt lấn làn | Phanh giảm tốc, sát phải; không tranh đường |
| Xe dài/container rẽ | Tránh điểm mù, chờ rẽ xong; không chui vào khe bên trong |
| Nhập cao tốc / xe trước đang vượt | Nhường xe trong làn / chưa vượt tiếp khi thiếu an toàn |

''')
replace('| Đường ưu tiên gặp đường không ưu tiên | Xe đường ưu tiên đi trước |', '| Đường ưu tiên gặp đường không ưu tiên | Xe đường ưu tiên đi trước |\n| Xe đã vào giao lộ hợp lệ (493) | Cho xe hoàn tất qua giao lộ; không chỉ nhìn loại xe để xếp thứ tự |')

# Keep the answer lookup folded: factual numeric answers, linked to the exact PDF.
bank=json.loads(Path('tmp/driving_review/bank.json').read_text(encoding='utf-8'))
assert [q['n'] for q in bank]==list(range(1,601))
for q in bank:
    if q['n']==352:
        # PDF p88: underline x85.104..136.224, y556.39, under option 1 only.
        # The extraction chunk also contains spaces + option 2 beyond that rectangle.
        assert q['answer']==[1,2]
        q['answer']=[1]
    assert len(q['answer'])==1 and q['answer'][0] in (1,2,3,4),q

lookup=['\n<details>','<summary><strong>Tra đáp án đủ 600 câu — mở khi cần</strong></summary>','',
'Số đáp án ứng với **thứ tự trong PDF 2025 đã dẫn**, không dùng vị trí này khi ứng dụng đảo phương án. Mỗi hàng đọc từ câu đầu đến câu cuối. Câu có hình: bấm khoảng câu để mở đúng trang PDF; hình sau có thể nằm ở trang tiếp theo.','']
groups=[('I',1,180),('II',181,205),('III',206,263),('IV',264,300),('V',301,485),('VI',486,600)]
covered=[]
for roman,a,b in groups:
    lookup+=['### Chương '+roman,'','| Câu | Đáp án lần lượt |','|---|---|']
    for first in range(a,b+1,10):
        last=min(first+9,b)
        qs=bank[first-1:last]
        covered.extend(q['n'] for q in qs)
        label=str(first) if first==last else f'{first}–{last}'
        lookup.append(f'| [{label}]({pdf}#page={qs[0]["page"]}) | '+ ' · '.join(str(q['answer'][0]) for q in qs)+' |')
    lookup.append('')
lookup+=['</details>','']
assert covered==list(range(1,601))
assert '<details>' not in s
s=s.rstrip()+'\n\n'+'\n'.join(lookup)
assert len(re.findall(r'^# ',s,re.M))==6
assert re.findall(r'!\[[^\]]*\]\([^)]+\)',s)==re.findall(r'!\[[^\]]*\]\([^)]+\)',original)
assert '60−25' not in s and 'Theo dõi luyện' not in s
assert p.read_text(encoding='utf-8')==original,'Concurrent edit'
dest=Path('tmp/driving_review/preview.md') if '--preview' in sys.argv else p
dest.write_text(s,encoding='utf-8')
assert dest.read_text(encoding='utf-8')==s
for block in re.findall(r'(?m)(?:^\|.*\n)+',s):
    assert len({line.count('|') for line in block.splitlines()})==1,block
print('Checked all 600 IDs/answers and lookup coverage. Characters:',len(original),'->',len(s),'visible:',len(s.split('<details>')[0]),'destination:',str(dest))
