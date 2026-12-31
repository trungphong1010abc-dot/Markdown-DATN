Chương 5 trình bày kế hoạch, điều kiện và kết quả kiểm thử hệ thống giám sát hồ quang điện từ mức phần cứng, hiệu chỉnh kênh đo đến phối hợp phân loại sự cố và truyền dữ liệu lên máy chủ IoT, làm cơ sở đánh giá mức độ đáp ứng yêu cầu thiết kế.

# 5.1. Kiểm thử tính năng

## 5.1.1. Môi trường kiểm thử

- **Phần cứng và kết nối:** Mạch Node (STM32F103C8T6, nguồn 5 V) nối với Gateway (ESP32 DevKit V1 tích hợp module MAX3485) qua cáp RS-485; Gateway nối laptop qua USB để cấp nguồn và ghi dữ liệu.
- **Lấy mẫu:** Node lấy mẫu kênh dòng PA0 và kênh quang PA1 ở 10 kHz/kênh. ADC quét một cặp PA0–PA1 mỗi 100 µs, tương ứng 20.000 lượt chuyển đổi mỗi giây và 200 mẫu mỗi kênh trong một chu kỳ 50 Hz.
- **Bộ tạo dòng:** Nguồn cách ly 12 V AC mắc với 3 điện trở sứ 50 Ω theo 3 cấu hình: 1 nhánh, 2 nhánh song song và 3 nhánh song song, tương ứng với 3 mốc dòng cần xét.
- **Bố trí đo kênh quang:** Trong suốt phép thử, khoảng cách giữa hai đầu cực của bộ tạo chớp cố định ở 1 cm, khoảng cách từ photodiode đến điểm phát chớp cố định ở 10 cm và giữ nguyên hướng của photodiode. Tắt bộ tạo chớp để đo trường hợp không chớp.

![Bố trí kiểm thử hệ thống Node–Gateway](hinh_chuong_5/5_01_bo_tri_kiem_thu.png)

*Hình 5.1. Bố trí kiểm thử hệ thống Node–Gateway.*

## 5.1.2. Kiểm tra mạch và đường truyền

Kiểm tra nhanh bằng đồng hồ vạn năng (VOM) và dữ liệu đọc qua laptop trước khi chạy thử:
1. **Nguồn:** Đo thông mạch/chạm chập khi chưa cấp điện; sau khi cấp điện, đo mức 3,3 V và điện áp nền 1,65 V bằng VOM.
2. **Kênh dòng (PA0):** Quan sát giá trị ADC khi ngắt tải và khi cấp 1 tải. Kiểm tra tín hiệu dao động quanh mức nền khi có tải và mã ADC nằm giữa hai biên.
3. **Kênh quang (PA1):** Quan sát giá trị ADC trước, trong và sau một chớp thử. Kiểm tra tín hiệu tăng khi có chớp rồi trở về gần mức nền.
4. **Truyền thông RS-485:** Đo chênh áp A–B khi bus rảnh (≥ +0,2 V) bằng VOM và đối chiếu bản tin Node gửi với dữ liệu laptop nhận qua Gateway.

*Bảng 5.1. Kiểm tra phần cứng và truyền dữ liệu.*

| Hạng mục                 | Cách kiểm tra                            | Kết quả mong đợi                                                        | Kết quả đo                                                       | Đánh giá         |
| ------------------------ | ---------------------------------------- | ----------------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------- |
| Nguồn trước khi cấp điện | VOM                                      | Thông đúng điểm, không chạm chập                                        | Thông mạch, không chạm chập                                      | Đạt              |
| Nguồn 3,3 V và mức nền   | VOM                                      | Gần mức 3,3 V và 1,65 V                                                 | 3,28 V / 1,64 V                                                  | Đạt              |
| Kênh dòng PA0            | Đọc ADC khi ngắt tải và khi cấp 1 tải    | Khi có tải, tín hiệu dao động quanh mức nền và mã ADC nằm giữa hai biên | 1 tải dao động từ 1,595 đến 1,711 V (ADC 1979–2123)              | Đạt với 1 tải    |
| Kênh quang PA1           | Đọc ADC trước, trong và sau một chớp thử | Tín hiệu tăng khi có chớp và trở về gần mức nền sau chớp                | Trước chớp 1,657 V, đỉnh chớp 3,099 V, sau chớp 1,658 V          | Đạt với chớp thử |
| Bus RS-485 khi rảnh      | VOM                                      | Chênh áp A–B ≥ +0,2 V                                                   | 0,37 V                                                           | Đạt              |
| Node → Gateway → laptop  | Đối chiếu log                            | Đủ trường, khớp bản tin Node gửi                                        | Gateway đã trả tiêu đề CSV qua USB. Chưa đối chiếu bản tin Node. | Chưa xác nhận    |

## 5.1.3. Hiệu chỉnh và chọn ngưỡng dòng

Mục tiêu của bước này là đổi điện áp PA0 thành dòng điện RMS, nhân hệ số bù cho khớp dòng thực tế, rồi chọn ngưỡng cho STM32.

**Bước 1. Đổi điện áp PA0 sang dòng điện**

Trừ điện áp nền 1,65 V, chia cho điện trở gánh 150 Ω để ra dòng thứ cấp, rồi nhân 1000 (tỷ số CT 1000:1) để ra dòng sơ cấp:

$$
i_k = 1000\,\frac{U_{\mathrm{PA0},k}-1{,}65\,\mathrm{V}}{150\,\Omega}.
$$

Trong đó:

- $U_{\mathrm{PA0},k}$ là điện áp quy đổi từ mẫu ADC thứ $k$ tại PA0 (V).
- $i_k$ là dòng sơ cấp tức thời ứng với mẫu thứ $k$ (A).

**Bước 2. Tính RMS và dòng tham chiếu**

Node lấy $N$ mẫu liên tiếp để tính dòng hiệu dụng:

$$
I_{\mathrm{Node}} = \sqrt{\frac{1}{N}\sum_{k=1}^{N} i_k^2}.
$$

Trong đó:

- $I_{\mathrm{Node}}$ là dòng RMS Node tính trước hiệu chỉnh (A).
- $N$ là số mẫu dòng dùng để tính RMS (mẫu).

Với nguồn danh định 12 V AC mắc với $n$ nhánh điện trở 50 Ω song song, dòng tham chiếu là:

$$
I_{\mathrm{ref}} = \frac{12\,\mathrm{V}}{50\,\Omega/n} = n \times 0{,}24\,\mathrm{A}.
$$

Trong đó, $n$ là số nhánh tải và $I_{\mathrm{ref}}$ là dòng RMS tham chiếu tính theo giá trị danh định (A).

**Bước 3. Tìm hệ số hiệu chỉnh $K_I$**

$$
K_I = \frac{I_{\mathrm{ref}}}{I_{\mathrm{Node}}}.
$$

Trong đó, $K_I$ là hệ số bù sai lệch theo tỷ lệ (không đơn vị). Từ 3 giá trị trong Bảng 5.2, chọn một hệ số $K_I$ chung để nhân vào kết quả đo của Node.

*Bảng 5.2. Số đo hiệu chỉnh kênh dòng.*

| Cấu hình tải    | Dòng tham chiếu tính toán $I_{\mathrm{ref}}$ (A) | Dòng Node đo trước hiệu chỉnh $I_{\mathrm{Node}}$ (A) | Hệ số $K_I$ |
| --------------- | -----------------------------------------------: | ----------------------------------------------------: | ----------: |
| 1 tải           |                                             0,24 | 0,269 | 0,892 |
| 2 tải song song |                                             0,48 | 0,493 | 0,973 |
| 3 tải song song |                                             0,72 | 0,704 | 1,023 |

Đồ án lấy trung bình cộng ba hệ số trong Bảng 5.2 để áp dụng một hệ số hiệu chỉnh chung cho cả ba cấu hình tải:

$$
K_I = \frac{K_{I,1}+K_{I,2}+K_{I,3}}{3}
    = \frac{0{,}892+0{,}973+1{,}023}{3}
    \approx 0{,}963.
$$

Trong đó, $K_{I,1}$, $K_{I,2}$ và $K_{I,3}$ lần lượt là hệ số hiệu chỉnh của cấu hình 1, 2 và 3 tải (không đơn vị).

**Bước 4. Chọn ngưỡng dòng để phối hợp kiểm thử**

**Hiệu chỉnh dòng RMS:** Nhân dòng RMS Node đo được với hệ số chung $K_I$ đã chọn ở Bước 3.

$$
I_{\mathrm{RMS}} = K_I \times I_{\mathrm{Node}}.
$$

**Tính ngưỡng dòng:** Lấy hai số đo trước hiệu chỉnh của cấu hình 2 tải và 3 tải trong Bảng 5.2. Nhân từng số với cùng một $K_I$, rồi lấy trung bình hai kết quả.

$$
I_{\mathrm{ngưỡng}}
= \frac{K_I \times I_{\mathrm{Node},2} + K_I \times I_{\mathrm{Node},3}}{2}.
$$

Trong đó

- $I_{\mathrm{Node},2}$ là dòng RMS Node đo trước hiệu chỉnh ở cấu hình 2 tải (A).
- $I_{\mathrm{Node},3}$ là dòng RMS Node đo trước hiệu chỉnh ở cấu hình 3 tải (A).
- $K_I$ là hệ số hiệu chỉnh chung đã chọn ở Bước 3 (không đơn vị).
- $I_{\mathrm{ngưỡng}}$ là ngưỡng dòng sau hiệu chỉnh dùng để phân biệt hai trạng thái dòng (A).

Khi kiểm thử ở mục 5.1.5, Node so sánh dòng đã hiệu chỉnh $I_{\mathrm{RMS}}$ với ngưỡng này để xác định trạng thái dòng theo Bảng 5.3.

*Bảng 5.3. Trạng thái kênh dòng theo ngưỡng.*

| Trạng thái dòng | Điều kiện                                  | Tình huống tải tương ứng   |
| --------------- | ------------------------------------------ | -------------------------- |
| Dòng thấp (0)   | $I_{\mathrm{RMS}} < I_{\mathrm{ngưỡng}}$   | 1 tải hoặc 2 tải song song |
| Dòng cao (1)    | $I_{\mathrm{RMS}} \ge I_{\mathrm{ngưỡng}}$ | 3 tải song song            |

Với $K_I = 0{,}963$, đồ án tính ngưỡng dòng từ số đo của hai cấu hình 2 và 3 tải:

$$
I_{\mathrm{ngưỡng}}
= \frac{0{,}963 \times (0{,}493+0{,}704)}{2}
\approx 0{,}576\,\mathrm{A}.
$$

> ....
<!-- Chèn ảnh bảng Excel gồm ba cấu hình tải, dòng tham chiếu, RMS trước và sau hiệu chỉnh, cùng hệ số hiệu chỉnh.
![Bảng kết quả đo và hiệu chỉnh dòng điện](hinh_chuong_5/5_02_bang_hieu_chinh_dong.png)
-->

*Hình 5.2. Kết quả đo và hiệu chỉnh dòng điện.*

## 5.1.4. Đo nền và chọn ngưỡng quang

Mục tiêu của bước này là xác định độ tăng điện áp do chớp sáng so với mức nền, từ đó chọn ngưỡng để STM32 phân biệt có chớp hay không.

**Bước 1. Đo mức nền và tính độ tăng $\Delta U$**

Giữ nguyên ánh sáng phòng và hướng của photodiode trong các lượt đo. Khi tắt bộ tạo chớp, đọc điện áp tại chân PA1 để lấy mức nền chung $U_{\mathrm{nền}}$. Với mỗi mức chớp, lấy đỉnh điện áp PA1 trừ mức nền:

$$
\Delta U = U_{\mathrm{PA1,đỉnh}} - U_{\mathrm{nền}}.
$$

Trong đó:

- $U_{\mathrm{PA1,đỉnh}}$ là điện áp cao nhất đọc tại chân PA1 trong lượt chớp (mV).
- $U_{\mathrm{nền}}$ là điện áp nền khi không chớp (mV).
- $\Delta U$ là độ tăng điện áp do chớp sáng (mV).

**Bước 2. Ghi nhận $\Delta U$ khi không chớp và khi có chớp**

Điện áp nền PA1: $U_{\mathrm{nền}}$ = 1661 mV (đo một lần, dùng chung cho các hàng).

*Bảng 5.4. Độ tăng điện áp kênh quang theo trạng thái chớp.*

| Tình huống                   | Mức tăng thấp nhất $\Delta U_{\min}$ (mV) | Mức tăng cao nhất $\Delta U_{\max}$ (mV) |
| ---------------------------- | ----------------------------------------: | ---------------------------------------: |
| Không chớp (tắt bộ tạo chớp) |                                         — |                                        4 |
| Có chớp                      |                                       454 |                                     1346 |

Trong điều kiện khoảng cách 10 cm và khe hở hai đầu cực giữ cố định 1 cm, độ tăng điện áp PA1 khi có chớp nằm trong khoảng 454–1346 mV, tách biệt rõ với mức dao động tối đa 4 mV khi tắt bộ tạo chớp.

**Bước 3. Chọn ngưỡng quang $\Delta U_{\mathrm{ngưỡng}}$**

Trong thực tế công nghiệp, tia lửa điện nhỏ vẫn có thể xuất hiện tại tiếp điểm đóng cắt hoặc thiết bị sinh nhiệt mà chưa đến mức hồ quang nguy hiểm. Vì vậy, đồ án dùng một ngưỡng quang thử để phân biệt dao động ánh sáng nền hoặc chớp yếu với chớp sáng rõ rệt.

Ngưỡng thử là trung điểm giữa độ tăng lớn nhất khi không chớp và độ tăng nhỏ nhất khi có chớp.

$$
\Delta U_{\mathrm{ngưỡng}} = \frac{\Delta U_{\max,\,\mathrm{không\ chớp}} + \Delta U_{\min,\,\mathrm{có\ chớp}}}{2}.
$$

Trong đó:

- $\Delta U_{\max,\,\mathrm{không\ chớp}}$ là độ tăng lớn nhất trong lượt tắt bộ tạo chớp (mV).
- $\Delta U_{\min,\,\mathrm{có\ chớp}}$ là độ tăng nhỏ nhất trong các bản tin ghi nhận chớp ở 10 cm (mV).

Trong đợt kiểm thử này, trạng thái kênh quang được xác định bằng cách so sánh độ tăng điện áp lớn nhất tại PA1 trong mỗi lượt với ngưỡng quang:

*Bảng 5.5. Trạng thái kênh quang theo ngưỡng.*

| Trạng thái quang       | Điều kiện                                 | Tình huống thử tương ứng |
| ---------------------- | ----------------------------------------- | ------------------------ |
| Không chớp đáng kể (0) | $\Delta U < \Delta U_{\mathrm{ngưỡng}}$   | Không chớp               |
| Có chớp (1)            | $\Delta U \ge \Delta U_{\mathrm{ngưỡng}}$ | Có chớp                  |

Ở Bảng 5.4, độ tăng lớn nhất khi không chớp là 4 mV và độ tăng nhỏ nhất khi có chớp là 454 mV. Ngưỡng quang dùng cho kiểm thử là trung điểm giữa hai giá trị này:

$$
\Delta U_{\mathrm{ngưỡng}}
= \frac{4+454}{2}
= 229\,\mathrm{mV}.
$$

> ....
<!-- Chèn biểu đồ chấm của các lượt không chớp, 10 cm và 5 cm. Thêm đường ngưỡng khi hai nhóm tách được.
![Biểu đồ độ tăng điện áp quang theo khoảng cách](hinh_chuong_5/5_03_bieu_do_do_quang.png)
-->

*Hình 5.3. Độ tăng điện áp quang theo khoảng cách.*

## 5.1.5. Kiểm thử phối hợp dòng và quang

Node xét dấu hiệu dòng cao trong khoảng ±5,0 ms quanh thời điểm phát hiện chớp. Khoảng 5,0 ms ở mỗi phía bằng một phần tư chu kỳ lưới 50 Hz.

Từ hai ngưỡng $I_{\mathrm{ngưỡng}}$ (mục 5.1.3) và $\Delta U_{\mathrm{ngưỡng}}$ (mục 5.1.4), 6 trường hợp phối hợp giữa tải và chớp quang được phân thành 3 mức mong đợi như bảng dưới đây:

*Bảng 5.6. Phân nhóm 6 trường hợp kiểm thử phối hợp dòng và quang.*

| Mức mong đợi | Trạng thái dòng + Trạng thái quang                                   | Trường hợp thử tương ứng                                                  |
| ------------ | -------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Mức 0**    | Dòng thấp (0) + Không chớp đáng kể (0)                               | 1 hoặc 2 tải + không chớp (2 trường hợp)                                  |
| **Mức 1**    | Dòng thấp (0) + Có chớp (1)<br>Dòng cao (1) + Không chớp đáng kể (0) | 1 hoặc 2 tải + có chớp (2 trường hợp)<br>3 tải + không chớp (1 trường hợp) |
| **Mức 2**    | Dòng cao (1) + Có chớp (1)                                           | 3 tải + có chớp (1 trường hợp)                                            |

Bố trí kiểm thử được trình bày ở Hình 5.1. Kết quả của 6 tổ hợp tải và trạng thái chớp được tổng hợp theo số tải, tình huống quang, dòng RMS, độ tăng điện áp quang, mức kỳ vọng và mức Node báo.

*Bảng 5.7. Kết quả kiểm thử phối hợp dòng và quang.*

| STT | Số tải | Tình huống quang | Dòng RMS (A) | Độ tăng điện áp quang $\Delta U$ (mV) | Mức kỳ vọng | Mức tính lại | Đánh giá          |
| --: | -----: | ---------------- | -----------: | ------------------------------------: | ----------: | -----------: | ----------------- |
|   1 |      1 | Không chớp       |       0,254 |                                    5 |           0 |            0 | Đạt              |
|   2 |      1 | Có chớp          |       0,254 |                                 1364 |           1 |            1 | Đạt              |
|   3 |      2 | Không chớp       |       0,478 |                                    7 |           0 |            0 | Đạt              |
|   4 |      2 | Có chớp          |       0,475 |                                 1375 |           1 |            1 | Đạt              |
|   5 |      3 | Không chớp       |       0,678 |                                    4 |           1 |            1 | Đạt              |
|   6 |      3 | Có chớp          |       0,677 |                                 1451 |           2 |            2 | Đạt              |

Số liệu Bảng 5.7 được tính lại thống nhất với $K_I = 0{,}963$, ngưỡng dòng 576 mA và ngưỡng quang 229 mV; mỗi hàng ghi dòng RMS trung bình và giá trị $\Delta U$ lớn nhất của lượt thử.

> ....
<!-- Chèn một hình gồm ba bản tin đã đo, mỗi mức một bản tin. Giữ số thứ tự bản tin, dòng RMS, độ tăng điện áp quang và mức Node báo.
![Bản tin đại diện cho các mức cảnh báo 0, 1 và 2](hinh_chuong_5/5_04_ban_tin_dai_dien_0_1_2.png)
-->

*Hình 5.4. Bản tin đại diện cho ba mức cảnh báo.*

**1. Trường hợp bình thường (Mức 0)**
- **Kết quả kỳ vọng (KQKV):**
  - **KV1:** Cả kênh dòng và kênh quang đều dưới ngưỡng.
  - **KV2:** Node báo mức `0` và gửi bản tin tương ứng qua RS-485 về Gateway.
- **Hành động:** Lần lượt đặt 1 tải hoặc 2 tải song song, và tắt bộ tạo chớp.
- **Kết quả đạt được:**

Khi tắt bộ tạo chớp, kết quả đo khớp mức 0 ở 15/15 bản tin của mỗi cấu hình 1 tải và 2 tải, tổng cộng **30/30 bản tin (100%)**. Độ tăng quang lớn nhất là 7 mV.

**2. Trường hợp cảnh báo đơn kênh (Mức 1)**
- **Kết quả kỳ vọng (KQKV):**
  - **KV1:** Đúng 1 trong 2 kênh đạt ngưỡng.
  - **KV2:** Node báo mức `1` và gửi bản tin tương ứng qua RS-485 về Gateway.
- **Hành động:**
  - *Chỉ quá quang:* Đặt 1 tải hoặc 2 tải song song, kết hợp đặt photodiode cách bộ tạo chớp 10 cm (có chớp).
  - *Chỉ quá dòng:* Đặt 3 tải song song, và tắt bộ tạo chớp.
- **Kết quả đạt được:**

Kết quả đo khớp mức 1 ở **56/56 bản tin được xét (100%)**. Khi có chớp ở 10 cm, cấu hình 1 tải đúng 24/24 bản tin và cấu hình 2 tải đúng 17/17 bản tin. Khi tắt bộ tạo chớp với 3 tải, kết quả khớp ở 15/15 bản tin.

**3. Trường hợp sự cố hồ quang (Mức 2)**
- **Kết quả kỳ vọng (KQKV):**
  - **KV1:** Cả kênh dòng và kênh quang đều đạt ngưỡng.
  - **KV2:** Node báo mức `2` và gửi bản tin cảnh báo sự cố qua RS-485 về Gateway.
- **Hành động:** Đặt 3 tải song song, kết hợp đặt photodiode cách bộ tạo chớp 10 cm (có chớp).
- **Kết quả đạt được:**

Với 3 tải và chớp ở 10 cm, kết quả đo khớp mức 2 ở **19/19 bản tin được xét (100%)**.

Tổng cộng Gateway thu được 117 bản tin. Sau khi loại 12 bản tin rơi vào khoảng nghỉ giữa hai lần chớp (độ tăng PA1 < 20 mV), còn lại 105 bản tin dùng để tính tỷ lệ phân loại đúng.

Kết quả ghi nhận khớp mức kỳ vọng ở cả 6 trường hợp và **105/105 bản tin được xét (100%)**. Với cảnh báo mức 2, tỷ lệ báo giả là **0/86 (0%)** trên các bản tin kỳ vọng mức 0 hoặc 1. Tỷ lệ bỏ sót là **0/19 (0%)** trên các bản tin kỳ vọng mức 2.

## 5.1.6. Kiểm thử truyền dữ liệu IoT lên máy chủ

Kiểm thử luồng truyền dữ liệu từ Gateway (ESP32 DevKit V1) qua mạng Wi-Fi lên máy chủ (hoặc MQTT Broker / Dashboard) và đối chiếu với bản tin gốc từ Node. Mốc đối chiếu là số bản tin Gateway nhận từ Node.

- **Kết quả kỳ vọng (KQKV):**
  - **KV1:** Gateway kết nối ổn định với máy chủ, duy trì phiên truyền nhận không bị ngắt quãng trong suốt thời gian thử.
  - **KV2:** Máy chủ nhận đầy đủ bản tin trạng thái (mức 0, 1, 2), giá trị dòng điện, tín hiệu quang và dấu thời gian tương ứng với bản tin Node phát.
  - **KV3:** Độ trễ từ lúc gửi bản tin đến lúc máy chủ nhận nằm trong giới hạn của phép thử.
- **Hành động:** Cho hệ thống chạy liên tục qua 3 nhóm trường hợp ở mục 5.1.5 (mỗi trường hợp lặp lại .... lần), đồng thời lưu bản ghi tại Gateway và máy chủ trong cùng lượt chạy. Dùng số thứ tự hoặc mã bản tin để ghép hai log, rồi tổng hợp riêng cho từng mức 0, 1 và 2.

*Bảng 5.8. Kết quả kiểm thử truyền dữ liệu IoT lên máy chủ.*

| Hạng mục kiểm thử                  | Số bản tin Gateway nhận | Số bản tin máy chủ nhận | Số bản tin khớp dữ liệu | Độ trễ trung bình (ms) | Tỷ lệ lỗi (%) | Đánh giá |
| ---------------------------------- | ------------------: | ----------------------: | ----------------------: | ---------------------: | ------------: | -------- |
| Bản tin trạng thái định kỳ (Mức 0) |                .... |                    .... |                    .... |                   .... |          .... | ....     |
| Bản tin cảnh báo (Mức 1)           |                .... |                    .... |                    .... |                   .... |          .... | ....     |
| Bản tin sự cố hồ quang (Mức 2)     |                .... |                    .... |                    .... |                   .... |          .... | ....     |

*Bảng 5.9. Cách lấy số liệu cho Bảng 5.8.*

| Cột trong bảng          | Cách lấy số                                                                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------------------- |
| Số bản tin Gateway nhận     | Đếm số thứ tự của các bản tin Gateway nhận từ Node. |
| Số bản tin máy chủ nhận | Đếm số thứ tự tương ứng xuất hiện trên máy chủ, mỗi số chỉ tính một lần.                                      |
| Số bản tin khớp dữ liệu | Với cùng số thứ tự, so mức cảnh báo, giá trị dòng và giá trị quang. Khớp hết thì tính một bản tin đúng.       |
| Độ trễ trung bình       | Lấy giờ nhận trừ giờ gửi cho từng bản tin rồi tính trung bình. Hai mốc giờ phải cùng đồng hồ hoặc đã đồng bộ. |
| Tỷ lệ lỗi               | Lấy số bản tin thiếu hoặc sai nội dung chia cho số bản tin Gateway nhận, rồi nhân 100%.                                |
| Đánh giá                | So kết quả với tiêu chí của phép thử.                                                                         |

> ....
<!-- Chèn ảnh log Gateway, có số thứ tự bản tin để đối chiếu với dữ liệu máy chủ.
![Bản ghi dữ liệu tại Gateway](hinh_chuong_5/5_05_ban_ghi_gateway.png)
-->

*Hình 5.5. Bản ghi dữ liệu tại Gateway.*

Hình 5.6 ghi dữ liệu máy chủ nhận được tương ứng với các bản tin ở Hình 5.5.

> ....
<!-- Chèn ảnh log máy chủ của cùng lượt thử.
![Dữ liệu nhận trên máy chủ](hinh_chuong_5/5_06_du_lieu_may_chu.png)
-->

*Hình 5.6. Dữ liệu nhận trên máy chủ.*

# 5.2. Nhận xét kết quả kiểm thử

Các hạng mục phần cứng cơ bản đều đạt yêu cầu: nguồn 3,3 V đo được 3,28 V, mức nền 1,64 V và chênh áp A–B khi bus RS-485 rảnh đạt 0,37 V (≥ +0,2 V). Cả hai kênh PA0 và PA1 đều phản hồi đúng khi cấp tải hoặc tạo chớp thử, và Gateway đã chuyển bản tin về laptop để ghi CSV.

Với hệ số hiệu chỉnh chung $K_I = 0{,}963$, sai số dòng RMS so với dòng tham chiếu lần lượt là +8,0% (1 tải), −1,1% (2 tải) và −5,8% (3 tải); ngưỡng 0,576 A tách rõ nhóm 1–2 tải với nhóm 3 tải. Ở kênh quang (khoảng cách cố định 10 cm), độ tăng điện áp PA1 khi tắt chớp tối đa là 4 mV, còn khi có chớp đạt 454–1346 mV, nên ngưỡng chung 229 mV phân biệt rõ hai trạng thái.

Trong 6 trường hợp phối hợp dòng–quang, hệ thống phân loại đúng cả 6/6 trường hợp và **105/105 bản tin được xét (100%)**, gồm 30/30 mức 0, 56/56 mức 1 và 19/19 mức 2, không ghi nhận báo giả (0/86) hay bỏ sót (0/19) ở mức 2. Riêng mục 5.1.6 (truyền dữ liệu IoT lên máy chủ) chưa hoàn thiện trong đợt thử nghiệm này nên chưa có số liệu đánh giá.

# 5.3. Kết luận chương

Trong điều kiện phòng thí nghiệm, mẫu thử Node–Gateway đã thực hiện tốt các chức năng đo dòng RMS, phát hiện chớp sáng ở 10 cm, phân loại ba mức cảnh báo và truyền dữ liệu qua RS-485 về laptop. Các nội dung cần hoàn thiện tiếp gồm thực hiện kiểm thử truyền dữ liệu IoT lên máy chủ (mục 5.1.6), đối chiếu trực tiếp bản tin từ log phát của Node, bổ sung mốc kích chớp độc lập để đánh giá tỷ lệ bỏ sót theo từng lần chớp, và kiểm tra độ bền cũng như khả năng chịu nhiễu trong môi trường tủ điện công nghiệp.
