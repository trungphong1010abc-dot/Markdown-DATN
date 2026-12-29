# 1. Chuẩn bị phép thử

Khối dòng dùng nguồn 12 V AC và bộ tải điện trở sứ. Ba cấu hình đo gồm 1 tải, 2 tải mắc song song và 3 tải mắc song song. Mỗi nhánh có một điện trở sứ 50 Ω.

Khối quang dùng bộ kích điện để tạo chớp cho cảm biến quang. Phần cao áp được thử trên bộ thử có che chắn, do thầy hoặc người phụ trách phòng thí nghiệm thao tác.

# 2. Hiệu chỉnh từng kênh và chọn ngưỡng

## 2.1. Kênh dòng

1. **Đo nền PA0.** Khi bộ tải chưa được cấp nguồn, Node lấy trung bình các mẫu PA0 làm mức nền. Khi có dòng, Node trừ nền rồi quy đổi từng mẫu qua điện trở gánh và tỷ số CT 1000:1.
2. **Hiệu chỉnh biên độ.** Với từng cấu hình 1, 2 và 3 tải, tính dòng RMS tham chiếu bằng điện áp RMS đo giữa hai đầu tải khi tải ổn định chia cho điện trở tương đương đo khi tải đã ngắt nguồn. Tính hệ số hiệu chỉnh theo tỷ số dưới đây.

   $$
   K_I = \frac{I_{\mathrm{ref}}}{I_{\mathrm{RMS,Node\,chưa\,chỉnh}}}.
   $$

   Trong đó:

   - $K_I$ là hệ số hiệu chỉnh biên độ dòng (không đơn vị).
   - $I_{\mathrm{ref}}$ là dòng RMS tham chiếu ở cấu hình đang đo (A).
   - $I_{\mathrm{RMS,Node\,chưa\,chỉnh}}$ là dòng RMS tính từ các mẫu của Node trước khi áp dụng hệ số hiệu chỉnh (A).

   Đối chiếu hệ số ở cả ba cấu hình để chọn giá trị chung. Kiểm tra lại bằng các lượt đo riêng sau khi áp dụng hệ số.

3. **Chọn ngưỡng dòng.** Mỗi lượt lấy giá trị lớn nhất của $|i_k|$ sau hiệu chỉnh, với $i_k$ là một mẫu dòng tức thời. Nếu đỉnh cao nhất của nhóm 1–2 tải thấp hơn đỉnh thấp nhất của nhóm 3 tải, chọn trung điểm làm ngưỡng thử. Khi chạy thử phối hợp, Node so độ lớn của từng mẫu dòng với ngưỡng này.

*Bảng 1. Số đo hiệu chỉnh và chọn ngưỡng dòng.*

| Cấu hình tải | Điện áp tải RMS (V) | Điện trở tải (Ω) | $I_{\mathrm{ref}}$ (A) | RMS của Node trước hiệu chỉnh (A) | $K_I$ tính được | Đỉnh dòng sau hiệu chỉnh (A) |
|---|---:|---:|---:|---:|---:|---:|
| 1 tải | | | | | | |
| 2 tải song song | | | | | | |
| 3 tải song song | | | | | | |

## 2.2. Kênh quang

1. **Đo nền PA1.** Ghi điện áp nền khi bộ kích chưa tạo chớp và ánh sáng phòng ổn định. Mỗi mẫu PA1 được trừ nền để tính mức tăng điện áp. Giữ nguyên vị trí và góc thu của cảm biến giữa các lượt so sánh.
2. **Đo các tình huống quang.** Ghi một nhóm lượt không có chớp để xác định mức tăng do ánh sáng nền và nhiễu. Với mỗi cấu hình chớp do phòng thí nghiệm bố trí, ghi khe hở giữa hai đầu dây bộ kích (mm) và mức tăng cao nhất tại PA1 (mV). Dùng số đo PA1 để phân nhóm chớp nhẹ, vừa và mạnh.
3. **Chọn ngưỡng quang.** Lấy đỉnh PA1 sau khi trừ nền. Nếu đỉnh cao nhất trong các lượt không chớp hoặc chớp nhẹ thấp hơn đỉnh thấp nhất của các lượt chớp vừa hoặc mạnh, chọn trung điểm làm ngưỡng thử. Kiểm tra lại để xác nhận Node ghi nhận chớp vừa và mạnh. Khi các nhóm chồng lấn, ghi rõ cấu hình và số đo chồng lấn để xem lại ngưỡng.

*Bảng 2. Số đo hiệu chỉnh và chọn ngưỡng quang.*

| Tình huống thử | Khe hở giữa hai đầu dây (mm) | Điện áp nền PA1 (mV) | Mức tăng cao nhất tại PA1 (mV) | Node nhận chớp (Có/Không) |
|---|---:|---:|---:|---|
| Không chớp | — | | | |
| Chớp nhẹ | | | | |
| Chớp vừa | | | | |
| Chớp mạnh | | | | |

Mỗi lượt lặp được ghi ở một hàng riêng trong bảng tương ứng.

# 3. Kế hoạch kiểm thử phối hợp

Trong mỗi lượt, Node ghi mức dựa trên hai dấu hiệu. Mức 0 ứng với lượt chưa có dấu hiệu nào đạt ngưỡng. Mức 1 ứng với lượt có một dấu hiệu đạt ngưỡng. Mức 2 ứng với lượt có cả dấu hiệu dòng và quang.

*Bảng 3. Mức mong đợi theo cấu hình tải và tình huống chớp.*

| Mức mong đợi | Trường hợp thử |
|---|---|
| **Mức 0** | **1 tải** + không chớp hoặc chớp nhẹ<br>**2 tải song song** + không chớp hoặc chớp nhẹ |
| **Mức 1** | **1 tải** + chớp vừa hoặc chớp mạnh<br>**2 tải song song** + chớp vừa hoặc chớp mạnh<br>**3 tải song song** + không chớp hoặc chớp nhẹ |
| **Mức 2** | **3 tải song song** + chớp vừa hoặc chớp mạnh |

Mỗi lựa chọn sau chữ “hoặc” là một trường hợp riêng. Bảng có 12 trường hợp. Sau khi chọn ngưỡng, ghi cấu hình tải, tình huống chớp, đỉnh dòng, mức tăng điện áp PA1 và mức Node báo thực tế để đối chiếu với mức mong đợi.
