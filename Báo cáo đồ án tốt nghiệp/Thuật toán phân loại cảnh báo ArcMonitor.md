# 1. Khởi tạo hệ thống và thu nhận tín hiệu

Thuật toán vận hành trên hai phía: **Node** đảm nhiệm khởi tạo ngoại vi, thu nhận – xử lý hai kênh tín hiệu, phân loại cảnh báo và phát bản tin qua RS-485 (Mục 1 đến Mục 4); **Gateway** đảm nhiệm tiếp nhận bản tin RS-485 từ Node và đẩy dữ liệu lên máy chủ qua MQTT (phần truyền dữ liệu ở Mục 4). Việc xử lý và phân loại được đặt ngay trên Node để tránh đẩy 10 000 cặp mẫu/giây gây nghẽn đường truyền RS-485, giữ đồng bộ mốc thời gian thực ($1\,\mathrm{ms}$ và $\pm 5\,\mathrm{ms}$) trên cùng đồng hồ hệ thống, và giảm tải cho Gateway chỉ nhận các bản tin ngắn gọn.

Khi cấp nguồn, vi điều khiển STM32F103C8T6 trên Node cấu hình các khối ngoại vi, đo mức nền ban đầu và nạp bộ tham số làm việc trước khi bước vào vòng lặp giám sát liên tục. Song song đó, **Gateway** (ESP32 DevKit V1) cũng khởi tạo giao tiếp UART2/RS-485, kết nối Wi-Fi và MQTT, rồi chuyển sang trạng thái chờ nhận bản tin từ Node.

## 1.1. Cấu hình ngoại vi và chu kỳ lấy mẫu

- **GPIO và ADC–DMA:**
  - Chân **PA0** nhận điện áp kênh dòng từ biến dòng (CT).
  - Chân **PA1** nhận điện áp kênh quang từ photodiode (sau tầng chuyển dòng thành áp và hai tầng lọc RC [7]).
  - Bộ ADC 12 bit đặt ở chế độ quét hai kênh, kết hợp DMA (Direct Memory Access — cơ chế truyền dữ liệu trực tiếp vào bộ nhớ không cần CPU can thiệp) chuyển thẳng từng cặp mẫu PA0–PA1 vào bộ nhớ [1], [2].
- **Timer kích lấy mẫu:**
  - Timer kích ADC đọc 1 cặp PA0–PA1 mỗi $T_s = 100\,\mu\mathrm{s}$ (nhanh hơn mốc 125 µs tham khảo của PGR-8800 [13]), tương đương 10 000 mẫu/giây cho mỗi kênh (tổng cộng 20 000 lượt chuyển đổi ADC/giây).
  - Với tốc độ 10 000 mẫu/giây ở lưới điện 50 Hz, kênh dòng PA0 thu được $10\,000 / 50 = 200$ mẫu trong mỗi chu kỳ 20 ms để tính $I_{\mathrm{RMS}}$.
  - Chọn thời gian duy trì xác nhận chớp sáng là $T_Q = 1\,\mathrm{ms}$ (tham khảo mặc định của PGR-8800 Rev. 3-D [8]), tương ứng 11 mẫu PA1 liên tiếp vượt ngưỡng do có $11 - 1 = 10$ khoảng lấy mẫu ($(11 - 1) \times 100\,\mu\mathrm{s} = 1\,\mathrm{ms}$).
  - Khi chạy đồng thời lấy mẫu và truyền UART, DMA phải thu đủ 10 000 cặp mẫu/giây mà không bị mất mẫu hay tràn bộ đệm.
Bộ ADC của STM32F103C8T6 có độ phân giải 12 bit, tức là $2^{12} = 4096$ mức, biểu diễn bằng số nguyên từ 0 đến 4095. Dải điện áp đo vào từ $0\,\mathrm{V}$ đến $V_{\mathrm{ref}}$ được chia đều cho 4095 khoảng, nên 1 đơn vị mã ADC tương ứng với hệ số quy đổi [1], [3]:

$$
K_V = \frac{V_{\mathrm{ref}}}{4095}.
$$

Trong đó:

- $V_{\mathrm{ref}}$ là điện áp tham chiếu ADC đo thực tế trên bo (V).
- $K_V$ là điện áp ứng với một đơn vị mã ADC (V/mã).

Với điện áp tham chiếu danh định $V_{\mathrm{ref}} = 3{,}30\,\mathrm{V}$, hệ số quy đổi là $K_V = 3{,}30/4095 \approx 0{,}806\,\mathrm{mV}/\text{mã}$. Node nhân mã ADC với $K_V$ để tính điện áp tại PA0 hoặc PA1.

- **UART:** Đóng gói bản tin cảnh báo hoặc trạng thái theo khung truyền nối tiếp và đẩy qua bộ thu phát RS-485 về Gateway.

## 1.2. Đo mức nền và nạp tham số ban đầu

Trước khi giám sát, Node lấy trung bình nhiều mẫu tĩnh để xác định mốc nền cho hai kênh, giúp giảm ảnh hưởng của nhiễu ngẫu nhiên giữa các lần đọc [4]:

- **Mức nền kênh dòng ($x_0$):** Giữ tải tắt (dòng sơ cấp bằng 0), đọc giá trị ADC tại PA0 $M$ lần và tính trung bình:

  $$
  x_0 = \frac{x_{\mathrm{tắt},1} + x_{\mathrm{tắt},2} + \cdots + x_{\mathrm{tắt},M}}{M}.
  $$

  Trong đó:

  - $x_0$ là mã nền lưu lại của kênh dòng (mã ADC).
  - $x_{\mathrm{tắt},1},\ldots,x_{\mathrm{tắt},M}$ là các mẫu đọc tại PA0 khi tải tắt (mã ADC).
  - $M$ là số mẫu dùng để tính nền (mẫu).

- **Mức nền kênh quang ($V_{\mathrm{nền}}$):** Khi LED thử tắt và ánh sáng phòng ổn định, Node đọc $M$ mẫu tại PA1. Node quy đổi các mẫu theo $K_V$ của Mục 1.1, biểu diễn điện áp theo mV rồi lấy trung bình.

  $$
  V_{\mathrm{nền}} = \frac{V_{\mathrm{PA1,tắt},1} + V_{\mathrm{PA1,tắt},2} + \cdots + V_{\mathrm{PA1,tắt},M}}{M}.
  $$

  Trong đó:

  - $V_{\mathrm{nền}}$ là điện áp nền lưu lại của kênh quang (mV).
  - $V_{\mathrm{PA1,tắt},1},\ldots,V_{\mathrm{PA1,tắt},M}$ là điện áp quy đổi từ các mẫu PA1 khi LED thử tắt (mV).
  - $M$ là số mẫu dùng để tính nền (mẫu).

  Mức nền này được giữ cố định suốt lượt đo và chỉ đo lại khi đổi môi trường chiếu sáng (riêng phép thử bật đèn phòng để kiểm tra báo nhầm vẫn giữ nguyên nền đo trước khi bật đèn).

Bảng 1 ghi các tham số khởi tạo của Node. Đồ án tham khảo PGR-8800 [8], [13], [15], [17], Multilin 350 [14], [16] và phương pháp hiệu chỉnh trong AN-1171 [12]. Các ngưỡng dòng và quang được chốt theo số đo trên bo.

*Bảng 1. Bộ tham số khởi tạo thử ban đầu của Node.*

| Tham số                                      | Giá trị khởi tạo | Ý nghĩa                                                                                                        | Cách chốt trên bo                                                                                       |
| -------------------------------------------- | ---------------: | -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Chu kỳ quét cặp PA0–PA1 ($T_s$)              |           100 µs | Khoảng thời gian giữa hai lần đọc mỗi kênh                                                                     | Cố định theo cấu hình timer 10 kHz.                                                                     |
| Hệ số hiệu chỉnh dòng ($K_I$)                |                — | Hệ số nhân hiệu chỉnh biên độ dòng đo                                                                          | Đối chiếu RMS của Node với dòng tham chiếu $I_{\mathrm{ref}}$ tính từ điện áp và điện trở đo ở Mục 2.1. |
| Ngưỡng dòng tức thời ($I_{\mathrm{ng,d}}$)   |           0,50 A | Mức dòng tối thiểu để ghi nhận bất thường dòng                                                                 | Đo chốt theo đỉnh mẫu giữa nhóm tải bình thường và dòng thử.                                            |
| Ngưỡng tăng áp quang ($V_{\mathrm{on}}$)     |            50 mV | Độ tăng điện áp tối thiểu so với nền tại kênh quang PA1 để bắt đầu đếm chớp sáng                               | Đo chốt theo mức tăng PA1 giữa đèn phòng và xung LED thử.                                               |
| Thời gian duy trì chớp ($T_Q$)               |             1 ms | Thời gian tín hiệu quang phải giữ liên tục trên ngưỡng điện áp quang $V_{\mathrm{on}}$                         | Xác nhận lại theo đáp ứng thực tế của mạch lọc RC.                                                      |
| Cửa sổ ghép dòng–quang ($T_{\mathrm{ghép}}$) |            ±5 ms | Độ lệch thời gian tối đa giữa thời điểm quá dòng ($t_I$) và thời điểm xác nhận chớp sáng ($t_Q$) để ghép Mức 2 | Thử cả hai thứ tự dòng trước/quang trước để chốt ca sát biên.                                           |

# 2. Xử lý tín hiệu dòng điện tại PA0

## 2.1. Hiệu chỉnh $K_I$ và chọn ngưỡng $I_{\mathrm{ng,d}}$

### 2.1.1. Hệ số $K_I$

- **Dòng danh định:** Bộ tải dùng nguồn 12 V AC và tối đa ba nhánh mắc song song, mỗi nhánh gồm một điện trở sứ 50 Ω.

  $$
  I_{\mathrm{danh\ định}} = 0{,}24n\,\mathrm{A}.
  $$

  Trong đó:

  - $I_{\mathrm{danh\ định}}$ là dòng RMS tính theo điện áp và điện trở danh định (A).
  - $n$ là số nhánh hoạt động, nhận giá trị 1, 2 hoặc 3.

- **Dòng tham chiếu:** Điện áp được đo ở hai đầu tải khi tải chạy ổn định. Điện trở được đo khi tải đã ngắt khỏi nguồn.

  $$
  I_{\mathrm{ref}} = \frac{U_{\mathrm{tải,RMS}}}{R_{\mathrm{tải}}}.
  $$

  Trong đó:

  - $I_{\mathrm{ref}}$ là dòng RMS tham chiếu (A).
  - $U_{\mathrm{tải,RMS}}$ là điện áp RMS đo giữa hai đầu tải (V).
  - $R_{\mathrm{tải}}$ là điện trở tương đương của các nhánh đang dùng (Ω).

- **Sai số tương đối so với dòng danh định:**

  $$
  \varepsilon_{\mathrm{ref}} = \frac{I_{\mathrm{ref}}-I_{\mathrm{danh\ định}}}{I_{\mathrm{danh\ định}}}\times100\%.
  $$

  Trong đó:

  - $\varepsilon_{\mathrm{ref}}$ là sai số tương đối của dòng tham chiếu so với dòng danh định (%).
  - $I_{\mathrm{ref}}$ là dòng tham chiếu tính từ điện áp và điện trở đo được (A).
  - $I_{\mathrm{danh\ định}}$ là dòng danh định ứng với cùng số nhánh (A).

  Dấu dương cho biết dòng tham chiếu cao hơn dòng danh định, dấu âm cho biết dòng tham chiếu thấp hơn.

Từ dòng tham chiếu và dòng RMS chưa hiệu chỉnh của Node ở cùng mức tải, ta có công thức tính hệ số $K_I$.

$$
K_I = \frac{I_{\mathrm{ref}}}{I_{\mathrm{RMS,Node\,chưa\,chỉnh}}}.
$$

Trong đó:

- $K_I$ là hệ số hiệu chỉnh dòng (không đơn vị).
- $I_{\mathrm{ref}}$ là dòng RMS tham chiếu (A).
- $I_{\mathrm{RMS,Node\,chưa\,chỉnh}}$ là dòng RMS Node tính từ các mẫu dòng ở cùng mức tải trước khi nhân với $K_I$ (A).

*Bảng 2. Dòng tải danh định và các đại lượng dùng để xác định $K_I$.*

| Nhánh song song | $I_{\mathrm{danh\ định}}$ (A) | $U_{\mathrm{tải,RMS}}$ (V) | $R_{\mathrm{tải}}$ (Ω) | $I_{\mathrm{ref}}$ (A) | $\varepsilon_{\mathrm{ref}}$ (%) | $I_{\mathrm{RMS,Node\,chưa\,chỉnh}}$ (A) | $K_I$ tính được |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 nhánh | 0,24 | | | | | | |
| 2 nhánh | 0,48 | | | | | | |
| 3 nhánh | 0,72 | | | | | | |

**Nhận xét và chọn $K_I$**:

Ở ba cấu hình 1, 2 và 3 nhánh, hệ số $K_I$ lần lượt là …, … và …, với chênh lệch giữa giá trị lớn nhất và nhỏ nhất là …. Đồ án lấy trung bình ba giá trị để thử hệ số chung $K_I = …$. Trong các lượt đo kiểm độc lập, sai số tương đối lớn nhất của dòng RMS sau hiệu chỉnh so với $I_{\mathrm{ref}}$ là …%, [đạt/chưa đạt] mục tiêu 5%. Kết luận của đồ án là [chốt $K_I = …$/chưa chốt hệ số vì …].

### 2.1.2. Ngưỡng dòng tức thời $I_{\mathrm{ng,d}}$

Đồ án thử ngưỡng dòng với ba cấu hình tải 12 V AC riêng biệt. Bộ tải được ngắt khỏi nguồn trước khi thay đổi số nhánh. Sau khi lắp xong cấu hình cho lượt đo, đồ án cấp nguồn cho cả bộ tải. Trong kịch bản thử này, cấu hình 1 và 2 nhánh thuộc nhóm bình thường, cấu hình 3 nhánh thuộc nhóm cần cảnh báo.

1. **Đỉnh dòng mỗi lượt:** giá trị $|i_k|$ lớn nhất sau hiệu chỉnh. Node bắt đầu ghi trước khi cấp nguồn cho tải và dừng khi dòng ổn định. Bảng 3 đánh dấu lượt có ADC chạm mã 0 hoặc 4095 vì đỉnh có thể bị xén.
2. **Nhóm tải bình thường.** Đồ án lặp lại phép đo với từng cấu hình 1 và 2 nhánh. Đỉnh cao nhất trong tất cả các lượt này là $I_{\mathrm{bình\ thường,max}}$.
3. **Nhóm dòng thử cần cảnh báo.** Đồ án lặp lại phép đo với cả 3 nhánh đã lắp sẵn trước khi cấp nguồn. Đỉnh thấp nhất trong nhóm là $I_{\mathrm{thử,min}}$.

Khi $I_{\mathrm{bình\ thường,max}} < I_{\mathrm{thử,min}}$, đồ án đặt ngưỡng ở giữa hai giá trị. Như vậy, cả lượt có đỉnh dòng bình thường cao nhất vẫn dưới ngưỡng và lượt cần cảnh báo có đỉnh thấp nhất vẫn vượt ngưỡng.

$$
I_{\mathrm{ng,d}} = \frac{I_{\mathrm{bình\ thường,max}} + I_{\mathrm{thử,min}}}{2}.
$$

Trong đó:

- $I_{\mathrm{ng,d}}$ là ngưỡng dòng tức thời (A).
- $I_{\mathrm{bình\ thường,max}}$ là đỉnh dòng cao nhất trong các lượt thử với 1 hoặc 2 nhánh (A).
- $I_{\mathrm{thử,min}}$ là đỉnh dòng thấp nhất trong các lượt thử với 3 nhánh (A).

*Bảng 3. Kết quả đo chọn ngưỡng dòng tức thời $I_{\mathrm{ng,d}}$.*

| Nhóm thử | Số lượt | Đỉnh lớn nhất qua các lượt (A) | Đỉnh nhỏ nhất qua các lượt (A) | Ghi chú |
|---|---:|---:|---:|---|
| Tải bình thường (1 hoặc 2 nhánh) | | | | |
| Dòng thử cần cảnh báo (3 nhánh) | | | | |

**Nhận xét và chọn $I_{\mathrm{ng,d}}$**

Đỉnh lớn nhất của nhóm tải bình thường là … A. Đỉnh nhỏ nhất của nhóm dòng thử là … A. Hai nhóm [tách biệt/chồng lấn]. Kết luận của đồ án là [chọn ngưỡng $I_{\mathrm{ng,d}} = …\,\mathrm{A}$ theo trung điểm/chưa chốt ngưỡng vì …].

## 2.2. Các bước tính toán kênh dòng

1. **Trừ mức nền:** Quy đổi mã ADC $x_k$ tại PA0 sang điện áp xoay chiều quanh mốc 0:

   $$
   u_k = K_V(x_k - x_0).
   $$

   Trong đó:

   - $u_k$ là điện áp sau trừ nền tại mẫu thứ $k$ (V).
   - $x_k$ là giá trị đọc tại PA0 ở lần lấy mẫu thứ $k$ (mã ADC).
   - $x_0$ là mức nền đo khi tải tắt (mã ADC).
   - $K_V$ là hệ số quy đổi mã ADC sang điện áp (V/mã).

   Dấu của $u_k$ sau khi trừ nền biểu thị hai nửa chu kỳ AC.

2. **Quy đổi sang dòng sơ cấp:** Dòng thứ cấp CT qua điện trở gánh $R_b$ tạo ra điện áp đo [5]. Với tỷ số CT đã chốt **1000:1** (1 lượt sơ cấp, $I_{\mathrm{thứ\ cấp}} = I_{\mathrm{sơ\ cấp}}/1000$) và hệ số khuếch đại mạch đo bằng 1:

   $$
   i_k = K_I \frac{1000 u_k}{R_b}.
   $$

   Trong đó:

   - $i_k$ là dòng sơ cấp đã hiệu chỉnh tại mẫu thứ $k$ (A).
   - $K_I$ là hệ số hiệu chỉnh kênh dòng (không đơn vị).
   - $u_k$ là điện áp tại mẫu thứ $k$ sau khi trừ nền (V).
   - $R_b$ là điện trở gánh (Ω). Mạch đo dùng $R_b = 150\,\Omega$.
   - $1000$ là hệ số quy đổi từ dòng thứ cấp sang dòng sơ cấp với một lượt dây sơ cấp (không đơn vị).

3. **Tính dòng hiệu dụng RMS:** Tính trên cửa sổ $N$ mẫu cách đều (xác định từ chu kỳ lưới và $T_s$) [6]:

   $$
   I_{\mathrm{RMS}} = \sqrt{\frac{i_1^2 + i_2^2 + \cdots + i_N^2}{N}}.
   $$

   Trong đó:

   - $I_{\mathrm{RMS}}$ là dòng hiệu dụng của cửa sổ đo (A).
   - $i_1,\ldots,i_N$ là các mẫu dòng sơ cấp đã hiệu chỉnh trong cửa sổ (A).
   - $N$ là số mẫu trong cửa sổ (mẫu).

   Ở 50 Hz, Node tính $I_{\mathrm{RMS}}$ trên 200 mẫu trong 20 ms. Đồ án so RMS trước hiệu chỉnh với $I_{\mathrm{ref}}$ để tính $K_I$. Sau hiệu chỉnh, Node gửi RMS trong bản tin trạng thái định kỳ để theo dõi dòng tải. Node chỉ dùng độ lớn dòng tức thời của từng mẫu để so với ngưỡng cảnh báo $I_{\mathrm{ng,d}}$.

4. **So ngưỡng dòng tức thời.** Node lấy trị tuyệt đối của từng mẫu dòng để xét cả hai nửa chu kỳ AC.

   $$
   I_{\mathrm{mẫu}}[k] = |i_k|.
   $$

   Trong đó:

   - $I_{\mathrm{mẫu}}[k]$ là độ lớn dòng tức thời ở lần lấy mẫu thứ $k$ (A).
   - $i_k$ là dòng sơ cấp đã hiệu chỉnh ở lần lấy mẫu thứ $k$ (A).

   Sau đó Node kiểm tra mẫu dòng có đạt ngưỡng hay không.

   $$
   I_{\mathrm{mẫu}}[k] \ge I_{\mathrm{ng,d}}.
   $$

   Trong đó:

   - $I_{\mathrm{mẫu}}[k]$ là độ lớn của mẫu dòng đang xét (A).
   - $I_{\mathrm{ng,d}}$ là ngưỡng dòng tức thời đã chọn ở Mục 2.1.2 (A).

   Khi điều kiện này thỏa, Node ghi thời điểm đọc mẫu đó là $t_I$. Mục 4 dùng $t_I$ để đối chiếu với thời điểm xác nhận chớp sáng.

# 3. Xử lý tín hiệu ánh sáng tại PA1

## 3.1. Độ tăng điện áp so với nền

Node đọc điện áp tại PA1 sau photodiode và hai tầng lọc RC [7]. Ngưỡng quang đặt theo mV tại PA1. Node lấy điện áp từng mẫu trừ mức nền đã đo ở Mục 1.2.

$$
\Delta V_Q[k] = V_{\mathrm{PA1}}[k] - V_{\mathrm{nền}}.
$$

Trong đó:

- $\Delta V_Q[k]$ là độ tăng điện áp so với nền tại mẫu thứ $k$ (mV).
- $V_{\mathrm{PA1}}[k]$ là điện áp đo tại PA1 ở mẫu thứ $k$ (mV).
- $V_{\mathrm{nền}}$ là điện áp nền của kênh quang (mV).

## 3.2. Chọn ngưỡng quang và thời gian duy trì

### 3.2.1. Ngưỡng tăng điện áp $V_{\mathrm{on}}$

Đồ án giữ cố định vị trí photodiode, khoảng cách và dòng LED. Mỗi lượt thử lấy một đỉnh, là giá trị $\Delta V_Q$ lớn nhất trong lượt đó.

- **Nhóm ánh sáng bình thường:** các lượt đo khi LED thử tắt, gồm cả lúc bật đèn phòng. Đồ án lấy đỉnh lớn nhất trong nhóm.
- **Nhóm chớp sáng cần nhận:** các lượt phát xung LED ở nhiều độ rộng. Đồ án lấy đỉnh nhỏ nhất trong nhóm.

Đồ án dùng **50 mV** làm ngưỡng thử ban đầu. Cách xét điện áp tăng so với nền tham khảo Multilin 350 [14]. Khi đỉnh lớn nhất của nhóm bình thường thấp hơn đỉnh nhỏ nhất của nhóm chớp, đồ án chọn ngưỡng ở giữa hai giá trị.

$$
V_{\mathrm{on}} = \frac{A_{\mathrm{bình\ thường,max}} + A_{\mathrm{chớp,min}}}{2}.
$$

Trong đó:

- $V_{\mathrm{on}}$ là ngưỡng tăng điện áp so với nền (mV).
- $A_{\mathrm{bình\ thường,max}}$ là đỉnh tăng áp lớn nhất qua các lượt ánh sáng bình thường (mV).
- $A_{\mathrm{chớp,min}}$ là đỉnh tăng áp nhỏ nhất qua các lượt chớp sáng cần nhận (mV).

### 3.2.2. Thời gian duy trì $T_Q$

Đồ án chọn thử **1 ms** theo PGR-8800 [8]. Hai tầng RC có thể làm thời gian PA1 đạt ngưỡng ngắn hơn độ rộng xung kích LED [7]. Đồ án giữ 1 ms nếu các chớp cần nhận đạt đủ thời gian và các lượt ánh sáng bình thường bị loại. Khi đỉnh tăng áp của hai nhóm chồng lấn, đồ án xét thêm thời gian duy trì hoặc điều chỉnh góc thu.

Bảng 4 dùng để ghi kết quả của từng lượt, kể cả lượt bị loại.

*Bảng 4. Kết quả đo chọn ngưỡng quang $V_{\mathrm{on}}$ và thời gian duy trì $T_Q$.*

| Nhóm thử                                   | Độ rộng xung LED (ms) | $V_{\mathrm{nền}}$ (mV) | Đỉnh $\Delta V_Q$ (mV) | Thời gian PA1 đạt ngưỡng (ms) | Kết quả nhận hoặc loại |
| ------------------------------------------ | --------------------: | ----------------------: | ---------------------: | ----------------------------: | ---------------------- |
| Ánh sáng bình thường khi đèn phòng ổn định |                     — |                         |                        |                               |                        |
| Ánh sáng bình thường lúc bật đèn phòng     |                     — |                         |                        |                               |                        |
| Chớp sáng cần nhận                         |                       |                         |                        |                               |                        |

**Nhận xét và chọn $V_{\mathrm{on}}$ và $T_Q$**

Đỉnh tăng áp lớn nhất của nhóm bình thường là … mV. Đỉnh nhỏ nhất của nhóm chớp là … mV. Hai nhóm [tách biệt/chồng lấn] về biên độ. Thời gian đạt ngưỡng ngắn nhất trong nhóm chớp là … ms. Kết luận của đồ án là [chốt $V_{\mathrm{on}} = …\,\mathrm{mV}$ và $T_Q = …\,\mathrm{ms}$/chưa chốt vì …].

## 3.3. Xác nhận chớp sáng trên Node

1. **Bắt đầu đếm.** Node đếm các mẫu PA1 liên tiếp có $\Delta V_Q[k] \ge V_{\mathrm{on}}$. Nếu tín hiệu xuống dưới ngưỡng trước khi xác nhận chớp, Node đưa bộ đếm về 0.
2. **Kiểm tra thời gian duy trì.** Node tính thời gian từ mẫu đầu đến mẫu hiện tại trong chuỗi đạt ngưỡng [13].

   $$
   T_{\mathrm{vượt}} = (n - 1)T_s.
   $$

   Trong đó:

   - $T_{\mathrm{vượt}}$ là thời gian đã duy trì trên hoặc bằng ngưỡng trong chuỗi mẫu đang đếm (ms).
   - $n$ là số mẫu liên tiếp đạt ngưỡng (mẫu).
   - $T_s$ là khoảng thời gian giữa hai lần lấy mẫu (ms).

   Khi $T_{\mathrm{vượt}} \ge T_Q$, Node xác nhận chớp và lưu thời điểm xác nhận vào $t_Q$. Với $T_s = 100\,\mu\mathrm{s}$ và $T_Q = 1\,\mathrm{ms}$, Node xác nhận ở mẫu thứ 11 vì 11 mẫu có 10 khoảng lấy mẫu.

3. **Chờ tín hiệu xuống dưới ngưỡng.** Node chỉ bắt đầu đếm lại khi $\Delta V_Q$ xuống dưới $V_{\mathrm{on}}$. Nhờ đó, một nguồn sáng liên tục chỉ tạo một sự kiện.

# 4. Phân loại cảnh báo và truyền dữ liệu

## 4.1. Ghép dấu hiệu dòng và quang

Node ghi $t_I$ khi có mẫu dòng đạt ngưỡng và ghi $t_Q$ khi xác nhận chớp sáng. Đồ án dùng hai dấu hiệu để giảm báo nhầm Mức 2 [9], [10], [15], [16]. Hai dấu hiệu được ghép khi chênh lệch thời gian nằm trong cửa sổ cho phép.

$$
|t_I - t_Q| \le T_{\mathrm{ghép}}.
$$

Trong đó:

- $t_I$ là thời điểm lấy mẫu dòng đạt ngưỡng (ms).
- $t_Q$ là thời điểm xác nhận chớp sáng (ms).
- $T_{\mathrm{ghép}}$ là chênh lệch thời gian tối đa để ghép hai dấu hiệu (ms).

Đồ án chọn thử $T_{\mathrm{ghép}} = 5\,\mathrm{ms}$, tham khảo thời gian giữ cờ quang bằng một phần tư chu kỳ ở 50 Hz của Multilin 350 [16]. Dòng có thể xuất hiện trước hoặc sau chớp sáng tối đa 5 ms. Khi hai dấu hiệu cách nhau quá cửa sổ, Node xét chúng thành hai sự kiện riêng.

## 4.2. Mức cảnh báo

*Bảng 5. Quy tắc phân loại ba mức cảnh báo trên Node.*

| Dấu hiệu | Kết quả |
|---|---|
| Có cả dòng đạt ngưỡng và chớp sáng hợp lệ trong cửa sổ ghép | **Mức 2** — Nghi ngờ hồ quang mức cao |
| Chỉ có dòng đạt ngưỡng | **Mức 1** — Bất thường kênh dòng |
| Chỉ có chớp sáng hợp lệ | **Mức 1** — Bất thường kênh quang |
| Chưa ghi nhận dấu hiệu nào | **Mức 0** — Bình thường |

Node báo Mức 1 khi mới ghi nhận một dấu hiệu. Nếu dấu hiệu còn lại đến trong cửa sổ ghép, Node nâng lên Mức 2.

## 4.3. Truyền bản tin lên máy chủ

- **Node:** gửi bản tin qua UART/RS-485 khi có cảnh báo mới, khi mức cảnh báo tăng hoặc đến kỳ báo trạng thái. Bản tin trạng thái có dòng tải $I_{\mathrm{RMS}}$. Node tiếp tục xử lý các cặp mẫu sau đó.
- **Gateway:** ESP32 DevKit V1 nhận bản tin RS-485, kiểm tra khung rồi gửi dữ liệu tới máy chủ qua MQTT [11].

# 5. Kiểm thử phối hợp và tiêu chí đánh giá trên bo

Đồ án kiểm thử trên bộ tải điện áp thấp và mạch LED với các tham số $K_I$, $I_{\mathrm{ng,d}}$, $V_{\mathrm{on}}$ và $T_Q$ đã xác định.

## 5.1. Kiểm tra dòng sau hiệu chỉnh

Ở các lượt đo độc lập có tải, đồ án đối chiếu dòng RMS sau hiệu chỉnh với $I_{\mathrm{ref}}$ tính theo Mục 2.1.1.

$$
\varepsilon_I = \frac{|I_{\mathrm{RMS,Node\,đã\,chỉnh}} - I_{\mathrm{ref}}|}{I_{\mathrm{ref}}} \times 100\%.
$$

Trong đó:

- $\varepsilon_I$ là sai số tương đối của dòng RMS sau hiệu chỉnh so với dòng tham chiếu (%).
- $I_{\mathrm{RMS,Node\,đã\,chỉnh}}$ là dòng RMS Node tính sau khi áp dụng $K_I$ (A).
- $I_{\mathrm{ref}}$ là dòng RMS tham chiếu ở cùng mức tải (A).

Mục tiêu là $\varepsilon_I \le 5\%$. Khi ngắt tải, đồ án ghi dòng dư theo mA để đánh giá lệch nền.

## 5.2. Kiểm tra cửa sổ ghép và phân loại cảnh báo

Đồ án thử bốn tình huống gồm tải bình thường, chỉ có dòng đạt ngưỡng, chỉ có chớp sáng và có cả hai dấu hiệu. Với tình huống có cả hai, đồ án thử cả thứ tự dòng trước và quang trước. Từ mức thử 5 ms, đồ án chọn cửa sổ ngắn nhất vẫn ghép đúng, rồi thử lại các lượt sát biên và ngoài biên.

- **Nhận đúng Mức 2:** ít nhất 95 trong 100 lượt kích đồng thời dòng và chớp sáng hợp lệ.
- **Báo nhầm Mức 2:** 0 trong 100 lượt đối chứng gồm tải bình thường, bật đèn phòng, chỉ có dòng đạt ngưỡng hoặc chỉ có chớp sáng.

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
