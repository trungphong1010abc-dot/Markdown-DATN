# 1. Khởi tạo và thu nhận tín hiệu

Node dùng vi điều khiển STM32F103C8T6, khởi tạo ngoại vi và tham số hệ thống (GPIO, ADC, Timer, UART) rồi bước vào vòng lặp thu nhận tín hiệu điện áp từ CT tại **PA0** và photodiode tại **PA1**. Mỗi nhịp timer kích ADC quét lần lượt hai chân để tạo thành một cặp mẫu, sau đó DMA chuyển dữ liệu vào bộ nhớ để xử lý và gửi qua UART [1], [2]. Trước khi vận hành, cài cho Node các tham số đã xác định theo [mục 5](#5-hiệu-chỉnh-và-kiểm-tra-trên-bo). Các giá trị trong các ví dụ dưới đây dùng để minh họa phép tính.

## Chu kỳ lấy mẫu

Tham khảo thiết bị công nghiệp, PGR-8800 đọc đầu vào quang mỗi 125 µs (8 kHz) [13]. ArcMonitor dùng cấu hình thử ban đầu là kích ADC đọc một cặp PA0–PA1 mỗi **100 µs**, tương ứng 10 000 mẫu/giây cho mỗi kênh (tổng cộng 20 000 lượt chuyển đổi/giây).

Ở lưới điện 50 Hz (chu kỳ 20 ms), PA0 thu được 200 mẫu/chu kỳ. Với PA1, khoảng thời gian từ mẫu thứ 1 đến mẫu thứ 11 là $10 \times 100\,\mu\mathrm{s} = 1\,\mathrm{ms}$.

Kiểm tra chu kỳ và số cặp mẫu thực thu theo [mục 5](#5-hiệu-chỉnh-và-kiểm-tra-trên-bo). Dùng chu kỳ đo được để tính số mẫu cho cửa sổ RMS và thời gian duy trì của tín hiệu quang.

## Quy đổi mã ADC sang điện áp

ADC 12 bit cho ra **mã ADC** từ 0 đến 4.095 (4.096 mức). Hệ số quy đổi gần đúng sang điện áp được tính theo [1], [3]:

$$
K_V = \frac{V_{\mathrm{ref}}}{4095}.
$$

Trong đó:
- $V_{\mathrm{ref}}$ là điện áp tham chiếu ADC đo trên bo (V).
- $K_V$ là điện áp ứng với một đơn vị mã ADC (V/mã).

Ví dụ, với $V_{\mathrm{ref}} = 3{,}30\,\mathrm{V}$, mỗi đơn vị mã ứng với khoảng $0{,}806\,\mathrm{mV}$; mã ADC tăng 100 đơn vị thì điện áp tăng khoảng $80{,}6\,\mathrm{mV}$.

# 2. Đo dòng điện tại PA0

Để xét cảnh báo mức 2, Node kiểm tra trực tiếp **độ lớn từng mẫu dòng tức thời** tại PA0 và ghi ngay thời điểm đạt ngưỡng để phối hợp với kênh quang. Giá trị hiệu dụng (RMS) được tính riêng để hiển thị và đối chiếu với đồng hồ đo dòng.

Chẳng hạn, khi có chớp sáng hợp lệ đi kèm xung dòng 1 A kéo dài 1 ms trong cửa sổ 20 ms (còn lại bằng 0), dòng RMS chỉ đạt $\sqrt{1^2 \times 1/20} = 0{,}224\,\mathrm{A}$ [6]. Với cùng ngưỡng minh họa 0,50 A, hai cách đánh giá cho kết quả khác nhau:

| Giá trị đem so ngưỡng | Kết quả so với ngưỡng 0,50 A | Phân loại khi có chớp sáng hợp lệ |
|---|---|---|
| RMS cả cửa sổ 20 ms | 0,224 A (dưới ngưỡng) | Mức 1 — Chỉ ghi nhận chớp sáng |
| Mẫu dòng tại lúc tăng | 1 A (đạt ngưỡng) | Mức 2 nếu nằm trong khoảng phối hợp |

Tham chiếu thực tế, Littelfuse PGR-8800 dùng dòng tức thời khi phối hợp với quang [15], cho chỉnh ngưỡng từ **10% đến 1 000% dòng tải danh định** (mặc định tắt), còn bảo vệ quá dòng độc lập có dải **150% đến 1 000%** [17]. GE Vernova Multilin 350 dùng phần tử quá dòng tốc độ cao có lọc FIR, xử lý RMS mỗi $1/8$ chu kỳ và khuyến nghị xét **50% dòng hồ quang pha nhỏ nhất dự kiến** cùng **hai lần dòng tải lớn nhất** [16]. ArcMonitor áp dụng cách so từng mẫu tức thời; ngưỡng tính bằng A được chọn từ phép thử kênh dòng ở mục 5.

## Bước 1. Đo mức nền khi tải tắt

Giữ Node hoạt động và tắt tải (dòng sơ cấp bằng 0), sau đó đọc PA0 $M$ lần rồi lấy trung bình để giảm nhiễu ngẫu nhiên giữa các lần đo [4]:

$$
x_0 = \frac{x_{\mathrm{tắt},1} + x_{\mathrm{tắt},2} + \cdots + x_{\mathrm{tắt},M}}{M}.
$$

Trong đó:
- $M$ là số lần đọc PA0 khi tải tắt.
- $x_{\mathrm{tắt},1},\ldots,x_{\mathrm{tắt},M}$ là các mã ADC đọc được khi tải tắt.
- $x_0$ là mã ADC trung bình được lưu làm mốc nền.

Ví dụ, với 4 lần đọc liên tiếp 2047, 2048, 2049 và 2048, ta có:

$$
x_0 = \frac{2047 + 2048 + 2049 + 2048}{4} = 2048.
$$

## Bước 2. Trừ mức nền khi bật tải

Khi có tải, mã ADC tại PA0 dao động quanh nền. Node trừ nền và nhân hệ số quy đổi điện áp:

$$
u_k = K_V(x_k - x_0).
$$

Trong đó:
- $k$ là thứ tự lần đọc khi tải hoạt động.
- $x_k$ là mã ADC tại PA0 ở lần đọc thứ $k$.
- $x_0$ là mã nền đo khi tải tắt.
- $u_k$ là điện áp tại PA0 sau khi trừ nền (V).

Với $x_0 = 2048$ và $K_V \approx 0{,}806\,\mathrm{mV}$/mã:

| Mã ADC $x_k$ | Chênh lệch so với nền | Điện áp sau trừ nền $u_k$ |
|---:|---:|---:|
| 2148 | $+100$ | $+80{,}6\,\mathrm{mV}$ |
| 2048 | $0$ | $0\,\mathrm{mV}$ |
| 1948 | $-100$ | $-80{,}6\,\mathrm{mV}$ |

Điện áp thực tại PA0 vẫn dương so với GND; dấu âm sau phép trừ biểu thị nửa chu kỳ dưới mức nền của dòng xoay chiều.

## Bước 3. Đổi điện áp sang dòng sơ cấp

Dòng thứ cấp của biến dòng (CT) chạy qua điện trở gánh $R_b$ tạo ra điện áp đo [5]. Với một lượt dây sơ cấp, tỷ số CT đã chốt cho đồ án là 1000:1:

$$
I_{\mathrm{thứ\ cấp}} = \frac{I_{\mathrm{sơ\ cấp}}}{1000}.
$$

Khi mạch đo từ điện trở gánh đến PA0 có hệ số khuếch đại bằng 1, Node dùng hệ số hiệu chỉnh $K_I$ từ [mục 5](#5-hiệu-chỉnh-và-kiểm-tra-trên-bo) để tính dòng sơ cấp đã hiệu chỉnh tại mẫu thứ $k$.

$$
i_k = K_I \frac{1000u_k}{R_b}.
$$

Trong đó:
- $i_k$ là dòng sơ cấp đã hiệu chỉnh tại lần đọc thứ $k$ (A).
- $K_I$ là hệ số hiệu chỉnh kênh dòng, không có đơn vị.
- $u_k$ là điện áp sau khi trừ nền ở bước 2 (V).
- $R_b$ là giá trị điện trở gánh ($\Omega$).

Ví dụ, với $R_b = 150\,\Omega$ và $K_I = 1$ để minh họa, mẫu $+80{,}6\,\mathrm{mV}$ cho dòng

$$
i_k = 1 \times \frac{1000 \times 0{,}0806}{150} \approx +0{,}537\,\mathrm{A}.
$$

Với cùng hệ số, mẫu $-80{,}6\,\mathrm{mV}$ ứng với khoảng $-0{,}537\,\mathrm{A}$. Nếu phép hiệu chỉnh cho $K_I=1{,}042$ thì mẫu $+80{,}6\,\mathrm{mV}$ cho dòng khoảng $+0{,}560\,\mathrm{A}$.

## Bước 4. Tính dòng hiệu dụng RMS

RMS là căn bậc hai của trung bình các bình phương [6], giúp cả mẫu dương và âm cùng đóng góp vào giá trị dòng hiển thị. Với $N$ mẫu cách đều trong một lượt đo:

$$
I_{\mathrm{RMS}} = \sqrt{\frac{i_1^2 + i_2^2 + \cdots + i_N^2}{N}}.
$$

Ví dụ với bốn mẫu ứng với $K_I=1$ ở bước 3.

| Lần đọc | Dòng điện $i_k$ | Bình phương $i_k^2$ |
|---:|---:|---:|
| 1 | $+0{,}537\,\mathrm{A}$ | $0{,}2884\,\mathrm{A^2}$ |
| 2 | $0\,\mathrm{A}$ | $0\,\mathrm{A^2}$ |
| 3 | $-0{,}537\,\mathrm{A}$ | $0{,}2884\,\mathrm{A^2}$ |
| 4 | $0\,\mathrm{A}$ | $0\,\mathrm{A^2}$ |

$$
I_{\mathrm{RMS}} = \sqrt{\frac{0{,}2884 + 0 + 0{,}2884 + 0}{4}} \approx 0{,}380\,\mathrm{A}.
$$

Trong thực tế, $N$ cho một chu kỳ lưới được xác định từ tốc độ lấy mẫu thực và tần số dòng điện. Mỗi mẫu $i_k$ trong công thức đã chứa hệ số $K_I$ từ bước 3. Kết quả $I_{\mathrm{RMS}}$ được dùng trực tiếp để báo cáo dòng tải.

## Bước 5. So sánh ngưỡng dòng tức thời

Ở mỗi mẫu, Node lấy trị tuyệt đối của dòng đã hiệu chỉnh ở bước 3 để xét cả hai nửa chu kỳ.

$$
I_{\mathrm{mẫu}}[k] = |i_k|.
$$

Trong đó:
- $I_{\mathrm{mẫu}}[k]$ là độ lớn dòng sơ cấp đã hiệu chỉnh tại mẫu thứ $k$ (A).
- $I_{\mathrm{ng,d}}$ là ngưỡng dòng tức thời (A) chọn theo phép thử ở mục 5.

Nếu $I_{\mathrm{mẫu}}[k] \ge I_{\mathrm{ng,d}}$, Node ghi nhận thời điểm mẫu đạt ngưỡng. Ví dụ, với $K_I = 1$ và ngưỡng thử 0,50 A, mẫu $-0{,}537\,\mathrm{A}$ có độ lớn $0{,}537\,\mathrm{A}$ nên đạt ngưỡng. Lưu ý, nếu tải ổn định có đỉnh vượt ngưỡng thì một chớp sáng trùng lúc vẫn có thể kích hoạt mức 2; vì vậy, nhóm thử bình thường ở mục 5 phải gồm cả tải lớn nhất dự kiến và lúc đóng tải.

# 3. Đo chớp sáng tại PA1

Node nhận diện chớp sáng qua hai thông số tại PA1: **mức tăng điện áp so với nền** và **thời gian duy trì trên ngưỡng**. Tín hiệu này là đầu ra của photodiode sau tầng chuyển dòng thành áp và hai tầng lọc RC [7].

Tham chiếu thiết bị, GE Vernova Multilin 350 đặt ngưỡng cao hơn nền khoảng **4 000 lx** (23 mV tại bộ thu quang của GE) [14]; Littelfuse PGR-8800 cho chỉnh **9–25 klx** ở chế độ chuẩn và **3–25 klx** ở chế độ nhạy [17]. ArcMonitor đặt ngưỡng trực tiếp theo mV tại PA1, lấy **50 mV** làm giá trị thử ban đầu và kiểm chứng lại bằng phép thử quang ở mục 5.

## Bước 1. Đo điện áp nền

Tắt LED thử trong điều kiện ánh sáng phòng ổn định, đọc PA1 nhiều lần rồi lấy trung bình. Ví dụ, ba lần đọc 1 649 mV, 1 650 mV và 1 651 mV cho điện áp nền:

$$
V_{\mathrm{nền}} = \frac{1649 + 1650 + 1651}{3} = 1650\,\mathrm{mV}.
$$

Mức nền này được giữ cố định cho cả lượt thử và chỉ đo lại khi đổi điều kiện chiếu sáng. Riêng phép thử bật đèn phòng để kiểm tra báo nhầm, Node giữ nguyên nền đo trước khi bật đèn.

## Bước 2. Tính mức tăng điện áp

Ở mỗi lần đọc, Node lấy điện áp hiện tại trừ mức nền:

$$
\Delta V_Q[k] = V_{\mathrm{PA1}}[k] - V_{\mathrm{nền}}.
$$

Trong đó:
- $k$ là thứ tự lần đọc PA1.
- $V_{\mathrm{PA1}}[k]$ là điện áp PA1 ở lần đọc thứ $k$ (mV).
- $V_{\mathrm{nền}}$ là điện áp trung bình khi tắt LED thử (mV).
- $\Delta V_Q[k]$ là mức tăng điện áp so với nền (mV).

Ví dụ, khi LED chớp làm PA1 tăng từ 1 650 mV lên 1 730 mV, mức tăng là $80\,\mathrm{mV}$. So với ngưỡng thử 50 mV, mẫu này đạt ngưỡng và Node bắt đầu đếm thời gian.

## Bước 3. Xác nhận và kết thúc chớp sáng

1. Khi có mẫu đạt ngưỡng, Node ghi lại mốc thời gian bắt đầu.
2. Nếu các mẫu tiếp theo giữ trên ngưỡng đủ thời gian yêu cầu, Node xác nhận một chớp sáng; nếu có mẫu tụt dưới ngưỡng trước khi đủ thời gian, lượt đếm bị hủy.
3. Sau khi xác nhận, Node chờ PA1 giảm xuống dưới ngưỡng mới mở lượt đếm tiếp theo để mỗi lần chiếu sáng liên tục chỉ tạo một sự kiện.

Tương tự cách đếm mẫu liên tiếp của Littelfuse [13], $n$ mẫu PA1 liên tiếp đạt ngưỡng tạo thành $n - 1$ khoảng lấy mẫu:

$$
T_Q = (n - 1)T_s.
$$

Trong đó:
- $T_s$ là khoảng thời gian thực tế giữa hai lần đọc PA1 liên tiếp (ms).
- $n$ là số mẫu liên tiếp đạt ngưỡng.
- $T_Q$ là thời gian từ mẫu đầu đến mẫu cuối của dãy đạt ngưỡng (ms).

Minh họa với ngưỡng thử 50 mV và $T_s = 0{,}2\,\mathrm{ms}$:

| Thời điểm | Mức tăng so với nền | Xử lý của Node |
|---:|---:|---|
| 0,0 ms | 12 mV | Chờ đạt ngưỡng |
| 0,2 ms | 58 mV | Bắt đầu tính thời gian |
| 0,4 ms | 75 mV | Tiếp tục tính |
| 0,6 ms | 81 mV | Tiếp tục tính |
| 0,8 ms | 77 mV | Tiếp tục tính |
| 1,0 ms | 68 mV | Tiếp tục tính |
| 1,2 ms | 55 mV | Đủ 1 ms, ghi nhận chớp |

Sáu mẫu từ 0,2 ms đến 1,2 ms tương ứng 5 khoảng lấy mẫu ($5 \times 0{,}2 = 1\,\mathrm{ms}$). Với cấu hình thử 100 µs ở mục 1, Node cần **11 mẫu liên tiếp** đạt ngưỡng để đủ 1 ms. Mốc **1 ms** tham khảo thời gian phát hiện mặc định trong manual PGR-8800 Rev. 3-D [8] (white paper Littelfuse năm 2019 nêu mặc định **500 µs** [13]).

# 4. Phân loại cảnh báo và truyền dữ liệu

Node ghi thời điểm $t_I$ khi mẫu dòng đạt ngưỡng và $t_Q$ khi chớp sáng được xác nhận. Khi một dấu hiệu vừa xuất hiện, Node kiểm tra dấu hiệu còn lại; hai dấu hiệu được ghép cùng lượt nếu thỏa:

$$
|t_I - t_Q| \le T_{\mathrm{ghép}}.
$$

Trong đó:
- $T_{\mathrm{ghép}}$ là độ lệch thời gian tối đa cho phép giữa hai dấu hiệu (ms), đo trên cùng đồng hồ của Node và được chốt qua phép thử phối hợp ở mục 5, có tính thời gian chờ đủ mẫu quang.

Bản thử ban đầu chọn $T_{\mathrm{ghép}} = 5\,\mathrm{ms}$ (tham khảo Multilin 350 giữ tín hiệu quang thêm **¼ chu kỳ**, tương đương **5 ms ở 50 Hz**, để phối hợp với dòng [16]). Quy tắc trị tuyệt đối cho phép dòng đến trước hoặc sau quang tối đa 5 ms; ví dụ $t_I = 10\,\mathrm{ms}$ và $t_Q = 13\,\mathrm{ms}$ có độ lệch 3 ms nên được ghép.

Sau khi xử lý xong hai kênh, Node phân loại cảnh báo tuần tự từ mức cao xuống thấp:

1. Nếu có cả mẫu dòng đạt ngưỡng và chớp sáng hợp lệ trong khoảng $T_{\mathrm{ghép}}$, Node gán **Mức 2** (*Nghi ngờ hồ quang mức cao*).
2. Nếu chưa đủ mức 2 nhưng có một trong hai dấu hiệu, Node gán **Mức 1** (*Cảnh báo bất thường*), đồng thời nâng lên mức 2 nếu dấu hiệu còn lại đến trong khoảng $T_{\mathrm{ghép}}$.
3. Nếu không có dấu hiệu nào, Node gán **Mức 0** (*Bình thường*).

Hai dấu hiệu cách nhau quá $T_{\mathrm{ghép}}$ được ghi nhận riêng.

| Dấu hiệu trong khoảng phối hợp | Mức cảnh báo |
|---|---|
| Đủ cả mẫu dòng đạt ngưỡng và chớp sáng hợp lệ | **Mức 2** — Nghi ngờ hồ quang mức cao |
| Chỉ có mẫu dòng đạt ngưỡng | **Mức 1** — Cảnh báo bất thường (về dòng) |
| Chỉ có chớp sáng hợp lệ | **Mức 1** — Cảnh báo bất thường (về ánh sáng) |
| Không có dấu hiệu nào | **Mức 0** — Bình thường |

Nguyên lý phối hợp dòng–quang được áp dụng phổ biến trong bảo vệ hồ quang [9], [10], [15], [16]; việc chia 3 mức cảnh báo và khoảng phối hợp là lựa chọn thiết kế của ArcMonitor.

## Kiểm tra điều kiện gửi dữ liệu

Sau khi xác định mức 2, mức 1 hoặc mức 0, Node đi qua hai nhánh cuối của lưu đồ.

1. Nếu có cảnh báo mới hoặc mức cảnh báo tăng, Node gửi ngay bản tin cảnh báo.
2. Nếu chưa có cảnh báo mới, Node kiểm tra hạn gửi trạng thái. Đến hạn thì gửi bản tin trạng thái. Chưa đến hạn thì quay lại thu nhận tín hiệu từ CT và photodiode.

Gateway nhận bản tin qua RS-485 và chuyển dữ liệu lên máy chủ qua MQTT [11]. Sau khi gửi, Node tiếp tục lấy mẫu.


# 5. Hiệu chỉnh và kiểm tra trên bo

Hiệu chỉnh trước lượt vận hành để xác định hệ số dòng, ngưỡng dòng, ngưỡng quang và các khoảng thời gian. Dùng các giá trị thu được để cài đặt Node, sau đó giữ nguyên cấu hình trong lượt kiểm tra độc lập.

## Kiểm tra nhịp lấy mẫu trên bo

Chạy Node ở chu kỳ timer 100 µs trong trạng thái vừa lấy mẫu vừa gửi dữ liệu. So sánh số cặp PA0–PA1 dự kiến với số cặp DMA nhận đủ (trong 1 giây dự kiến 10 000 cặp), đồng thời kiểm tra chu kỳ kích thực tế, cờ mất mẫu và tràn bộ đệm. Chu kỳ đo được sau bước này dùng để tính thời gian quang và số mẫu RMS.

## Hiệu chỉnh kênh dòng

### Xác định hệ số dòng

Đo nền PA0 khi tải tắt theo mục 2. Tạm đặt $K_I=1$, cấp dòng xoay chiều ổn định rồi đọc đồng thời dòng RMS của Node và đồng hồ AC. Dùng dòng RMS của Node khi $K_I=1$ làm giá trị chưa hiệu chỉnh để tính hệ số [12].

$$
K_I = \frac{I_{\mathrm{đồng\ hồ}}}{I_{\mathrm{RMS,Node\,chưa\,chỉnh}}}.
$$

Ví dụ, đồng hồ chỉ 0,50 A và Node báo 0,48 A khi $K_I=1$ thì $K_I=0{,}50/0{,}48\approx1{,}042$. Nạp hệ số này vào công thức đổi điện áp sang dòng ở mục 2. Cả phép tính RMS và phép so với ngưỡng dòng tức thời đều dùng các mẫu đã hiệu chỉnh từ công thức đó. Sau khi nạp hệ số, thử thêm biến thiên dòng ngắn để kiểm tra khả năng bắt mẫu của PA0.

Sau khi hiệu chỉnh, đo lại các mức tải khác 0 trong dải thử để tính sai số tương đối theo đồng hồ AC.

$$
\varepsilon_I = \frac{|I_{\mathrm{RMS,Node\,đã\,chỉnh}} - I_{\mathrm{đồng\ hồ}}|}{I_{\mathrm{đồng\ hồ}}} \times 100\%.
$$

Mục tiêu đề xuất là **không quá 5%** trong dải tải đã chọn; khi tải tắt, ghi số mA còn đọc được để đánh giá lệch nền.

### Chọn ngưỡng dòng tức thời

Trên bộ tải điện áp thấp, ghi **độ lớn mẫu dòng cao nhất** của từng lần thử (bao gồm lúc đóng tải và lúc ổn định):

| Nhóm thử              | Thao tác                                            | Số liệu cần ghi                                     |
| --------------------- | --------------------------------------------------- | --------------------------------------------------- |
| Tải bình thường       | Chạy các mức tải dự kiến; lặp lại thao tác đóng tải | RMS, đỉnh dòng theo mẫu và tình trạng ADC chạm biên |
| Dòng thử cần cảnh báo | Tạo bước tăng dòng có kiểm soát ở các mức cần nhận  | RMS, đỉnh dòng theo mẫu và thời điểm đạt ngưỡng     |

Nếu hai nhóm tách biệt ($I_{\mathrm{bình\ thường,max}} < I_{\mathrm{thử,min}}$), có thể chọn ngưỡng thử ở điểm giữa:

$$
I_{\mathrm{ng,d}} = \frac{I_{\mathrm{bình\ thường,max}} + I_{\mathrm{thử,min}}}{2}.
$$

Trong đó:
- $I_{\mathrm{bình\ thường,max}}$ là đỉnh dòng theo mẫu cao nhất trong nhóm tải bình thường (A).
- $I_{\mathrm{thử,min}}$ là đỉnh dòng theo mẫu nhỏ nhất trong nhóm cần cảnh báo (A).

Ví dụ, hai giá trị 0,40 A và 0,60 A cho ngưỡng thử 0,50 A. Nếu tải bình thường đạt đỉnh 0,55 A lúc đóng tải, ngưỡng 0,50 A sẽ đánh dấu nhầm; khi hai nhóm chồng lấn, cần xem xét từng ca chồng lấn trước khi chốt. Hai đại lượng đặt ngưỡng đều tính theo đỉnh mẫu, còn đồng hồ AC dùng để kiểm chứng RMS.

## Hiệu chỉnh kênh quang

### Chọn ngưỡng điện áp

Cố định vị trí cảm biến, hướng chiếu, khoảng cách và dòng LED trong từng nhóm thử; dùng timer điều khiển thời gian bật/tắt LED thử:

| Nhóm thử | Thao tác | Số liệu cần ghi |
|---|---|---|
| Ánh sáng bình thường | Tắt LED thử; ghi khi ổn định và khi bật đèn phòng | Mức tăng đỉnh PA1 và thời gian đạt ngưỡng |
| Chớp sáng cần nhận | Phát xung LED nhiều độ rộng khác nhau, lặp lại từng mức | Mức tăng đỉnh, thời gian PA1 đạt ngưỡng, kết quả nhận/loại |

Mỗi lượt đo ghi một dòng gồm nền PA1, mức tăng đỉnh, thời gian PA1 đạt ngưỡng, kết quả nhận/loại (lưu cả xung bị loại) và thời gian bật LED nếu có phát xung.

Khi nhóm ánh sáng bình thường và nhóm chớp cần nhận tách biệt về biên độ, đặt ngưỡng thử ở điểm giữa:

$$
V_{\mathrm{on}} = \frac{A_{\mathrm{bình\ thường,max}} + A_{\mathrm{chớp,min}}}{2}.
$$

Trong đó:
- $A_{\mathrm{bình\ thường,max}}$ là mức tăng lớn nhất của PA1 trong nhóm ánh sáng bình thường (mV).
- $A_{\mathrm{chớp,min}}$ là mức tăng đỉnh thấp nhất trong nhóm chớp cần nhận (mV).
- $V_{\mathrm{on}}$ là ngưỡng điện áp thử (mV).

Ví dụ, 12 mV và 88 mV cho điểm giữa $(12 + 88) / 2 = 50\,\mathrm{mV}$. Ngưỡng thực tế lấy từ hai nhóm số liệu đo trên bo.

### Kiểm tra thời gian duy trì

Lặp lại hai nhóm thử sau khi đặt ngưỡng để kiểm tra báo nhầm và bỏ sót. Lưu ý phân biệt thời gian bật LED đặt trên timer với thời gian PA1 đạt ngưỡng (phụ thuộc đáp ứng mạch quang [7]); chẳng hạn LED bật 1 ms nhưng PA1 chỉ vượt ngưỡng 0,8 ms thì Node sẽ loại xung nếu yêu cầu duy trì 1 ms.

Khi biên độ hai nhóm chồng lấn, kiểm tra khả năng tách bằng điều kiện thời gian; nếu vẫn chồng lấn, rà soát lại vị trí cảm biến và điều kiện chiếu sáng. Trường hợp nền sáng trôi chậm gây báo nhầm, có thể thử cập nhật nền chậm và khóa nền trong lúc đếm xung theo nguyên lý thích nghi của Multilin 350 [14].

## Kiểm tra phối hợp dòng và quang

Thực hiện đủ bốn kịch bản trên bộ tải điện áp thấp: bình thường, chỉ dòng vượt ngưỡng, chỉ chớp sáng và có cả hai. Ở kịch bản có cả hai, thử luân phiên dòng đến trước và quang đến trước; ghi lại $t_I$, $t_Q$, độ lệch và mức cảnh báo. Khởi đầu với ±5 ms, sau đó thu hẹp về khoảng ngắn nhất vẫn ghép đúng các ca cần nhận và xác nhận lại bằng các ca sát biên và ngoài biên (đã tính cả thời gian chờ đủ mẫu quang).

### Đánh giá kết quả phân loại

Giữ nguyên ngưỡng của hai kênh và khoảng phối hợp, sau đó chạy lượt kiểm tra độc lập. Mục tiêu thử là **báo đúng mức 2 trong ít nhất 95/100 lượt** có đủ cả dòng và chớp sáng hợp lệ.
Chạy thêm 100 lượt đối chứng gồm bật đèn phòng, tải bình thường, chỉ dòng vượt ngưỡng và chỉ chớp sáng hợp lệ. Mục tiêu thử là **0/100 lần báo nhầm mức 2**. Ghi số lượt đúng và nhầm của từng nhóm để tìm nguyên nhân.

Các tiêu chí trên áp dụng cho phép thử bộ tải điện áp thấp và LED của đồ án; bảng thực nghiệm sẽ ghi số liệu đo trực tiếp trên bo theo từng điều kiện.

# Tài liệu tham khảo

[1] STMicroelectronics, [STM32F103x8/xB datasheet](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf#page=20), phần ADC và khả năng kích chuyển đổi bằng bộ định thời.

[2] STMicroelectronics, [RM0008, Reference manual](https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-stm32f105xx-and-stm32f107xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf#page=216), chương ADC.

[3] STMicroelectronics, [RM0091, Reference manual](https://www.st.com/resource/en/reference_manual/rm0091-stm32f0x1stm32f0x2stm32f0x8-advanced-armbased-32bit-mcus-stmicroelectronics.pdf#page=260), công thức quy đổi mã ADC theo điện áp tham chiếu.

[4] STMicroelectronics, [AN2834, How to get the best ADC accuracy in STM32 microcontrollers](https://www.st.com/resource/en/application_note/an2834-how-to-get-the-best-adc-accuracy-in-stm32-microcontrollers-stmicroelectronics.pdf), phần lấy trung bình mẫu.

[5] Analog Devices, [UG-061, Evaluation Board User Guide](https://www.analog.com/media/en/technical-documentation/user-guides/UG-061.pdf#page=8), trang 8, biến dòng và điện trở gánh.

[6] Analog Devices, [ADE7978/ADE7933/ADE7932/ADE7923, Rev. D](https://www.analog.com/media/en/technical-documentation/data-sheets/ade7978_7933_7932_7923.pdf#page=54), trang 54, phương trình (19).

[7] Texas Instruments, [TIDU535, 1 MHz, Single-Supply, Photodiode Amplifier Reference Design](https://www.ti.com/lit/ug/tidu535/tidu535.pdf#page=3), trang 3, nguyên lý khuếch đại dòng quang.

[8] Littelfuse, [PGR-8800 Arc-Flash Relay Manual](https://www.littelfuse.com/assetdocs/pgr-8800-manual?assetguid=fff87b66-4af3-45ff-aaf9-6c4f6247b2b9#page=37), mục 12.2.5, thời gian phát hiện ánh sáng.

[9] Texas Instruments, [TIDUD63, Accurate Temperature, Light Sensing, and Diagnostics Reference Design for Smart Grid Applications](https://www.ti.com/lit/ug/tidud63/tidud63.pdf?ts=1779977088828#page=9), phần phát hiện chớp hồ quang.

[10] L. Kumpulainen, A. Jäntti, J. Rintala và K. Kauhaniemi, [Benefits and performance of IEC 61850 Generic Object Oriented Substation Event-based communication in arc protection](https://doi.org/10.1049/iet-gtd.2016.1003), *IET Generation, Transmission & Distribution*, 2017.

[11] Espressif Systems, [ESP-MQTT, ESP-IDF Programming Guide](https://docs.espressif.com/projects/esp-idf/en/v5.1/esp32/api-reference/protocols/mqtt.html).

[12] Analog Devices, [AN-1171, Calibrating a Three-Phase Energy Meter Based on the ADE7880](https://www.analog.com/en/resources/app-notes/an-1171.html), hiệu chỉnh hệ số đo bằng tín hiệu tham chiếu.

[13] Littelfuse, [Key Considerations for Selecting an Arc-Flash Relay](https://www.littelfuse.com/~/media/protection-relays/white-papers/littelfuse_white_paper_pgr8800_arcflash_relay.pdf#page=3), trang 3, phát hiện bằng các mẫu liên tiếp vượt ngưỡng.

[14] GE Vernova, [Multilin 350 Arc Flash Detection System Installation, Testing and Maintenance Application Note](https://www.gevernova.com/electrification/sites/default/files/2025-12/Multilin-350-Arc-Flash-Application-Note-EN-20057A-Hybrid-202506-R002.pdf#page=8), trang 8, ngưỡng quang thích nghi.

[15] Littelfuse, [Key Considerations for Selecting an Arc-Flash Relay](https://www.littelfuse.com/~/media/protection-relays/white-papers/littelfuse_white_paper_pgr8800_arcflash_relay.pdf#page=6), trang 6, kiểm tra dòng tức thời cùng tín hiệu quang.

[16] GE Vernova, [Multilin 350 Arc Flash Detection System Installation, Testing and Maintenance Application Note](https://www.gevernova.com/electrification/sites/default/files/2025-12/Multilin-350-Arc-Flash-Application-Note-EN-20057A-Hybrid-202506-R002.pdf#page=4), trang 4 và trang 7, phần tử quá dòng tốc độ cao và cách đặt ngưỡng.

[17] Littelfuse, [PGR-8800 Arc-Flash Relay Manual, Rev. 3-D](https://www.littelfuse.com/assetdocs/pgr-8800-manual?assetguid=fff87b66-4af3-45ff-aaf9-6c4f6247b2b9#page=40), mục 12.2.5 và 12.2.6, dải ngưỡng quang, ngưỡng giám sát dòng và ngưỡng quá dòng.
