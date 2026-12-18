
Chương này trình bày điều kiện thực nghiệm, kết quả kiểm thử và mức đáp ứng các yêu cầu thiết kế. Số liệu và hình minh chứng của Node, Gateway và toàn hệ thống được ghi theo mã ca thử ở Chương 4.
# 5.1. Bố trí thực nghiệm và vận hành

| Nội dung | Thông tin cần điền của phiên đo |
|---|---|
| Phiên thử và mẫu thử | [Điền mã phiên, ngày đo, địa điểm, phiên bản bo Node và Gateway. Ghi rõ module thử tại nhà, module tại lab hoặc PCB.] |
| Cấu hình phần mềm | [Điền phiên bản firmware, tần số lấy mẫu, chu kỳ báo cáo, tốc độ RS-485 và thời gian chờ cập nhật.] |
| Nguồn tín hiệu thử | [Điền nguồn thử, mức tải, cách tạo xung LED và cách phối hợp thời điểm dòng–quang theo bố trí ở mục 3.2.3.] |
| Dụng cụ và điểm đo | [Điền model đồng hồ tham chiếu, máy hiện sóng, điểm đo kênh dòng/quang, tệp dữ liệu và phần mềm ghi USB.] |
| Điều kiện mạng | [Điền mạng thử, trạng thái máy chủ MQTT và cấu hình giao diện ở thời điểm thử.] |

*Bảng 5.1. Cấu hình phiên thực nghiệm.*

1. Lắp bộ thử theo mục 3.2.3, nạp phiên bản firmware đã ghi và mở chương trình ghi bản tin qua USB.
2. Kiểm tra bản tin đo và trạng thái kết nối. Gán mã phiên riêng cho bộ module thử tại nhà, bộ module tại phòng thí nghiệm và PCB khi từng bộ được sử dụng.
3. Ghi số thứ tự bản tin, tên tệp log và mốc đo theo mã ca. Nếu thay đổi bo hoặc cấu hình, mở phiên mới để dễ đối chiếu.

<!-- Chèn ảnh bố trí bàn thử từ thư mục hinh_chuong_5 cạnh tệp Markdown. Ví dụ ![Bố trí bàn thử](hinh_chuong_5/5_01_bo_tri_thu.png) -->

[Chèn ảnh bàn thử có Node, Gateway, tải thử, bộ tạo xung LED và dụng cụ đo.]

*Hình 5.1. Bố trí bàn thử Node–Gateway.*

# 5.2. Hiệu chuẩn và chốt thông số

Thực hiện hiệu chuẩn trước lượt đo đánh giá. Lưu bộ dữ liệu hiệu chuẩn và bộ dữ liệu kiểm tra với mã phiên riêng để sai số được đánh giá trên phép đo độc lập.

1. **Kênh dòng.** Ở mỗi mức tải, ghi giá trị RMS tham chiếu và giá trị Node báo trước và sau hiệu chỉnh. Dùng số liệu trước hiệu chỉnh để xác định hệ số $k_{hc}$ trong công thức (4.6). Ghi cách xác định hệ số, dải dòng và phiên bản cấu hình áp dụng hệ số mới.
2. **Kênh quang.** Ghi mức nền, biên độ và độ rộng xung tại đầu vào ADC sau lọc. Dùng dạng sóng đo để chọn ngưỡng trên, ngưỡng dưới và khoảng độ rộng chấp nhận.
3. **Điều kiện cảnh báo.** Ghi ngưỡng dòng tức thời và nửa độ rộng cửa sổ phối hợp $T_c$. Kiểm hai thứ tự xuất hiện của tín hiệu rồi chốt thông số trước khi chạy HT02–HT06.
4. **Tiêu chí đánh giá.** Ghi giới hạn sai số RMS, độ trễ cảnh báo và thời gian chờ hiển thị áp dụng cho phiên chạy. Dẫn lại yêu cầu thiết kế hoặc căn cứ chọn từng giới hạn.

| Thông số | Giá trị sử dụng | Mã phiên hoặc căn cứ |
|---|---|---|
| Hệ số hiệu chỉnh dòng $k_{hc}$ và dải tải | [Điền hệ số và dải, A] | [Điền mã CAL và tệp số liệu] |
| Mức nền quang và hai ngưỡng nhận cạnh | [Điền kèm đơn vị] | [Điền ảnh hoặc tệp dạng sóng] |
| Dải độ rộng xung hợp lệ | [Điền giới hạn, ms hoặc µs] | [Điền mã ca] |
| Ngưỡng dòng tức thời và $T_c$ | [Điền A và đơn vị thời gian] | [Điền mã ca hoặc căn cứ] |
| Giới hạn sai số RMS, độ trễ tại Node và thời gian chờ cập nhật | [Điền từng giới hạn và đơn vị] | [Điền căn cứ chấp nhận] |

*Bảng 5.2. Thông số hiệu chuẩn và tiêu chí dùng cho phiên đánh giá.*

<!-- Ví dụ ![Dạng sóng hiệu chuẩn](hinh_chuong_5/5_02_dang_song_hieu_chuan.png). Ghi điểm đo, mức tải và thang thời gian trong phần nhận xét. -->

[Chèn ảnh dạng sóng hoặc đồ thị đối chiếu dùng để xác định thông số hiệu chuẩn.]

*Hình 5.2. Dạng sóng và số liệu dùng để hiệu chuẩn.*

# 5.3. Kết quả kiểm thử

## 5.3.1. Node

Trình bày các ca N01–N05 của mục 4.3.7. Với N02, dùng cấu hình đã chốt ở mục 5.2 và ghi kết quả trên lượt đo riêng. Khi giá trị tham chiếu khác 0, sai số tương đối được tính bằng

$$
e_{\mathrm{RMS}}=\frac{\left|I_{\mathrm{Node}}-I_{\mathrm{ref}}\right|}{I_{\mathrm{ref}}}\,100\%.
$$

Với điểm tham chiếu bằng 0, ghi độ lệch tuyệt đối theo A hoặc mA.

| Mã ca | Điều kiện thử và kết quả đo | Minh chứng | Đánh giá |
|---|---|---|---|
| N01 | [Điền chu kỳ quét, thứ tự mẫu, số mẫu mất hoặc cờ lỗi] | [Tên tệp hoặc hình] | [Điền] |
| N02 | [Điền dải đo, giá trị tham chiếu, giá trị Node và sai số] | [Tên tệp hoặc hình] | [Điền] |
| N03 | [Điền độ rộng đặt, độ rộng ghi nhận và số xung] | [Tên tệp hoặc hình] | [Điền] |
| N04 | [Điền mốc dòng, mốc quang và số sự kiện] | [Tên tệp hoặc hình] | [Điền] |
| N05 | [Điền thứ tự phát, CRC và số bản tin bị bỏ] | [Tên tệp hoặc hình] | [Điền] |

*Bảng 5.3. Kết quả kiểm thử riêng Node.*

<!-- Ví dụ ![Dạng sóng kiểm thử Node](hinh_chuong_5/5_03_node.png). -->

[Chèn ảnh đo hoặc đồ thị của ca Node tiêu biểu. Ghi mã ca, các mốc trên hình và giá trị đọc được.]

*Hình 5.3. Minh chứng kiểm thử Node.*

## 5.3.2. Gateway

Các ca G01–G04 dùng khung thử biết trước theo mục 4.4.5. Đối chiếu dữ liệu tại đầu nhận, bản ghi USB và giao diện IoT bằng số thứ tự bản tin.

| Mã ca | Điều kiện thử và kết quả quan sát | Minh chứng | Đánh giá |
|---|---|---|---|
| G01 | [Điền số khung được ghép lại và diễn biến sau dòng quá dài] | [Tên log] | [Điền] |
| G02 | [Điền số khung hợp lệ, số khung lỗi và thứ tự chuyển tiếp] | [Tên log] | [Điền] |
| G03 | [Điền số bản tin Node giả lập gửi và số bản ghi USB] | [Tên tệp CSV hoặc log] | [Điền] |
| G04 | [Điền kết quả USB và thời điểm giao diện cập nhật trở lại] | [Tên log hoặc ảnh] | [Điền] |

*Bảng 5.4. Kết quả kiểm thử riêng Gateway.*

<!-- Ví dụ ![Nhật ký Gateway](hinh_chuong_5/5_04_gateway.png). -->

[Chèn ảnh log hoặc giao diện ở ca Gateway tiêu biểu. Nêu số thứ tự bản tin dùng để đối chiếu.]

*Hình 5.4. Minh chứng kiểm thử Gateway.*

## 5.3.3. Hệ thống Node–Gateway

Chạy các ca HT01–HT09 theo Bảng 4.5 sau khi ghép cả hai thiết bị. Với ca có cảnh báo, tách độ trễ ra quyết định tại Node khỏi thời gian chuyển bản tin và cập nhật giao diện. So sánh các mốc giữa thiết bị khi đã có cùng cơ sở thời gian.

| Mã ca | Kết quả thực tế cần ghi | Minh chứng | Đánh giá |
|---|---|---|---|
| HT01 | [Điền tần số đo được, số cặp mẫu và sai số RMS] | [Tệp hoặc hình] | [Điền] |
| HT02 | [Điền số bản tin đo và trạng thái cảnh báo] | [Tệp hoặc hình] | [Điền] |
| HT03 | [Điền mốc dòng và trạng thái cảnh báo] | [Tệp hoặc hình] | [Điền] |
| HT04 | [Điền đặc điểm xung quang và trạng thái cảnh báo] | [Tệp hoặc hình] | [Điền] |
| HT05 | [Điền độ lệch hai mốc, số sự kiện, độ trễ và đầu ra USB/IoT] | [Tệp hoặc hình] | [Điền] |
| HT06 | [Điền độ lệch hai mốc và trạng thái cảnh báo] | [Tệp hoặc hình] | [Điền] |
| HT07 | [Điền số khung lỗi bị loại và thứ tự khung được lưu] | [Tệp hoặc hình] | [Điền] |
| HT08 | [Điền thứ tự khung, số mẫu mất và độ trễ cảnh báo] | [Tệp hoặc hình] | [Điền] |
| HT09 | [Điền thời điểm mất và khôi phục kết nối, số khung ghi qua USB và trạng thái cập nhật IoT] | [Tệp hoặc hình] | [Điền] |

*Bảng 5.5. Kết quả kiểm thử hệ thống Node–Gateway.*

<!-- Ví dụ ![Dạng sóng ca cảnh báo](hinh_chuong_5/5_05_canh_bao.png). -->

[Chèn ảnh dạng sóng của HT05 hoặc HT06. Đánh dấu mốc dòng, mốc quang và thời điểm Node tạo sự kiện nếu có.]

*Hình 5.5. Dạng sóng kiểm thử điều kiện cảnh báo.*

<!-- Ví dụ ![Bản ghi USB và giao diện IoT](hinh_chuong_5/5_06_usb_iot.png). -->

[Chèn bản ghi USB và ảnh giao diện của cùng một ca. Dùng số thứ tự bản tin để đối chiếu hai ảnh.]

*Hình 5.6. Đối chiếu bản ghi USB và dữ liệu giám sát IoT.*

# 5.4. Đánh giá mức đáp ứng yêu cầu

Đối chiếu từng yêu cầu ở Bảng 4.1 với ca đã chạy và tiêu chí chấp nhận. Dùng trạng thái **Đạt**, **Không đạt** hoặc **Chưa kiểm thử** theo minh chứng thực tế.

| Yêu cầu | Ca đối chiếu | Kết quả và căn cứ đánh giá |
|---|---|---|
| Lấy mẫu | N01, HT01, HT08 | [Điền tần số, số mẫu mất và kết luận] |
| Đo dòng điện RMS | N02, HT01 | [Điền dải dòng, sai số lớn nhất và kết luận] |
| Nhận xung sáng | N03, HT04 | [Điền dải độ rộng xác nhận, số xung và kết luận] |
| Cảnh báo | N04, HT02–HT06, HT08 | [Điền các ca đúng hoặc sai, độ trễ và kết luận] |
| Truyền và lưu dữ liệu | N05, G01–G03, HT07–HT09 | [Điền khung hợp lệ, khung lỗi, bản tin thiếu và kết luận] |
| Giám sát IoT | G04, HT05, HT09 | [Điền trạng thái cập nhật khi mất mạng, thời điểm phục hồi và kết luận] |

*Bảng 5.6. Đánh giá hệ thống theo yêu cầu thiết kế.*

[Điền nhận xét về phạm vi tải, điều kiện ánh sáng và trạng thái mạng đã thử. Với yêu cầu chưa đạt, ghi nguyên nhân đã xác định và ca cần thử lại.]

# 5.5. Kết luận

[Điền các chức năng đã được xác nhận, giá trị sai số và độ trễ tiêu biểu, cùng phạm vi điều kiện thực nghiệm. Ghi những yêu cầu còn cần kiểm tra theo Bảng 5.6.]

# 5.6. Hướng phát triển

- Mở rộng tập phép đo theo mức tải và điều kiện ánh sáng để đánh giá lại ngưỡng dòng, ngưỡng quang và cửa sổ phối hợp.
- Lặp các ca có liên quan trên PCB và theo dõi số mẫu hoặc bản tin bị mất trong phiên chạy liên tục.
- Đánh giá khả năng giám sát nhiều Node, quản lý mất kết nối kéo dài và khôi phục dữ liệu sự kiện theo nhu cầu vận hành.
