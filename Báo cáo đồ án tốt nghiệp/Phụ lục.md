# Phụ lục 1. Dòng điện hiệu dụng RMS

## 1. Khái niệm

**Dòng điện hiệu dụng** ($I_{\mathrm{RMS}}$) là cường độ của dòng điện một chiều tỏa ra cùng lượng nhiệt với dòng điện xoay chiều đang xét khi hai dòng lần lượt chạy qua cùng một điện trở trong cùng khoảng thời gian.

Theo định luật Joule–Lenz, công suất tỏa nhiệt tại một thời điểm là $p(t)=i^2(t)R$, với $i(t)$ là dòng điện tại thời điểm đó và $R$ là giá trị điện trở. Chẳng hạn, dòng $+1\,\mathrm{A}$ và dòng $-1\,\mathrm{A}$ chạy theo hai chiều ngược nhau nhưng tạo ra cùng công suất tỏa nhiệt trên điện trở vì bình phương của chúng bằng nhau. Do đó, nhiệt lượng trong một chu kỳ là tổng nhiệt lượng của cả hai nửa chu kỳ. Lượng nhiệt này được dùng để xác định dòng một chiều tương đương.

![Sóng điện áp hình sin, mức hiệu dụng và hai nguồn cấp cho cùng tải thuần trở](hinh_phu_luc/pl_01_rms_so_sanh_ac_va_dc.png)

*Hình PL.1. Điện áp xoay chiều hình sin và điện áp một chiều tương đương.*

Hình PL.1 minh họa vì sao có thể dùng giá trị hiệu dụng để tính công suất tỏa nhiệt trên điện trở. Với nguồn xoay chiều, công suất tiêu tán thay đổi trong chu kỳ. Khi thay bằng nguồn một chiều có điện áp bằng giá trị hiệu dụng, công suất tiêu tán trở thành một mức cố định bằng công suất trung bình của nguồn xoay chiều. Vì vậy, trong cùng khoảng thời gian, điện trở tỏa ra cùng lượng nhiệt ở hai trường hợp.

## 2. Chứng minh công thức

Tại mỗi thời điểm $t$, công suất tức thời tiêu tán trên điện trở $R$ là $p(t) = i^2(t) \cdot R$. Tổng nhiệt lượng $Q$ sinh ra trong một chu kỳ $T$ là:

$$
Q = \int_0^T p(t)\,dt = R \int_0^T i^2(t)\,dt\tag{PL-1}
$$

Gọi $I_{\mathrm{eff}}$ là cường độ dòng điện một chiều tương đương (A). Khi dòng này chạy qua cùng điện trở $R$ trong cùng khoảng thời gian $T$, nhiệt lượng tỏa ra là $Q_{\mathrm{DC}} = I_{\mathrm{eff}}^2 \cdot R \cdot T$. Đặt $Q_{\mathrm{DC}} = Q$ để xác định $I_{\mathrm{eff}}$.

$$
I_{\mathrm{eff}}^2 \cdot R \cdot T = R \int_0^T i^2(t)\,dt \implies I_{\mathrm{eff}} = I_{\mathrm{RMS}} = \sqrt{\frac{1}{T} \int_0^T i^2(t)\,dt}\tag{PL-2}
$$

**Ý nghĩa vật lý của 3 bước tính RMS:**
- **Bình phương ($i^2(t)$):** Chiều dòng điện âm hay dương đều sinh nhiệt như nhau (loại bỏ dấu âm).
- **Lấy trung bình ($\frac{1}{T}\int_0^T$):** San phẳng biến thiên theo thời gian thành mức năng lượng trung bình trên cả chu kỳ.
- **Khai căn ($\sqrt{\dots}$):** Đưa thứ nguyên từ $\mathrm{A}^2$ trở lại đúng đơn vị cường độ dòng điện ($\mathrm{A}$).

## 3. Ví dụ minh họa

Công thức tích phân trên đúng cho mọi dạng sóng bất kỳ (sóng sin, xung PWM, sóng méo dạng). Riêng với sóng sin thuần túy $i(t) = I_0 \sin(\omega t)$, kết quả tích phân rút gọn thành:

$$
I_{\mathrm{RMS}} = \frac{I_0}{\sqrt{2}} \approx 0{,}707\,I_0\tag{PL-3}
$$

*Ví dụ:* Một dòng điện xoay chiều hình sin có biên độ đỉnh $I_0 = 10\text{ A}$ sẽ có giá trị hiệu dụng $I_{\mathrm{RMS}} = \frac{10}{\sqrt{2}} \approx 7{,}07\text{ A}$ — tức là sinh nhiệt tương đương dòng một chiều $7{,}07\text{ A}$.

## 4. Áp dụng trong đồ án

Trong hệ thống của đồ án, STM32F103C8T6 tại Node dùng ADC 12 bit để lấy mẫu điện áp kênh dòng. Tần số lấy mẫu ban đầu là $10\,\mathrm{kHz}$, tương ứng chu kỳ $\Delta t=100\,\mu\mathrm{s}$. Node trừ mức nền dịch khoảng $1{,}65\,\mathrm{V}$ rồi quy đổi điện áp còn lại thành dòng điện $i_k$ (A) tại mẫu thứ $k$.

Theo định nghĩa tích phân Riemann, tích phân là giới hạn của tổng các giá trị hàm nhân với độ rộng từng khoảng khi các khoảng chia nhỏ dần. Với $N$ mẫu dòng cách đều trong cửa sổ $T=N\Delta t$, Node dùng tổng Riemann hữu hạn để xấp xỉ tích phân trong công thức RMS.

$$
I_{\mathrm{RMS}}
=\sqrt{\frac{1}{T}\int_0^T i^2(t)\,\mathrm{d}t}
\approx\sqrt{\frac{1}{N}\sum_{k=0}^{N-1}i_k^2}.\tag{PL-4}
$$

Giá trị $I_{\mathrm{RMS}}$ tính được dùng để đánh giá mức dòng tải/sự cố và đóng gói truyền qua RS-485 về Gateway.

<a id="phu-luc-2"></a>

# Phụ lục 2. Bộ lọc thông thấp

Bộ lọc thông thấp (Low-Pass Filter – LPF) là mạch cho phép các thành phần tín hiệu có tần số thấp hơn tần số cắt ($f_c$) đi qua với suy hao nhỏ và làm suy giảm các thành phần có tần số cao hơn $f_c$. Trong kỹ thuật mạch điện tử, mạch lọc một tầng và hai tầng thường tương ứng với bộ lọc bậc 1 và bộ lọc bậc 2 (hoặc ghép nối tiếp hai tầng bậc 1) [1].

## 1. Bộ lọc thông thấp 1 tầng (Bậc 1)

Cấu trúc cơ bản gồm một điện trở $R$ mắc nối tiếp trên đường tín hiệu và một tụ điện $C$ mắc từ ngõ ra xuống GND. Dung kháng của tụ điện biến thiên nghịch đảo với tần số:

$$
X_C = \frac{1}{2\pi fC}\tag{PL-5}
$$

Trong đó:

- $X_C$ là dung kháng của tụ điện (Ω).
- $f$ là tần số của tín hiệu (Hz).
- $C$ là điện dung của tụ điện (F).

Ở tần số thấp, $X_C$ lớn nên tín hiệu đi ra ngõ ra với độ suy giảm nhỏ. Ở tần số cao, $X_C$ giảm làm tụ dẫn bớt thành phần nhiễu cao tần xuống GND [1].

![Sơ đồ mạch và đáp ứng biên độ, pha của bộ lọc thông thấp RC một tầng](hinh_phu_luc/pl_02_dap_ung_bode_loc_RC_mot_tang.png)

*Hình PL.2. Sơ đồ mạch và đáp ứng biên độ, pha của bộ lọc thông thấp RC một tầng.*

Khi bỏ qua trở kháng nguồn và coi đầu ra không có tải, các đại lượng đặc trưng của bộ lọc một tầng được xác định theo [4], [10]:

$$
f_c = \frac{1}{2\pi RC}\tag{PL-6}
$$

$$
K_1(f) = \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = \frac{1}{\sqrt{1 + (f/f_c)^2}}\tag{PL-7}
$$

$$
G_{\mathrm{dB}}(f) = 20\log_{10} K_1(f)\tag{PL-8}
$$

$$
\varphi(f) = -\arctan\left(\frac{f}{f_c}\right)\tag{PL-9}
$$

Trong đó:

- $f_c$ là tần số cắt −3 dB của bộ lọc (Hz).
- $R$ là điện trở của bộ lọc (Ω).
- $C$ là điện dung của tụ điện (F).
- $K_1(f)$ là tỷ số biên độ điện áp đầu ra so với đầu vào tại tần số $f$ (không có đơn vị).
- $G_{\mathrm{dB}}(f)$ là độ lợi điện áp tính theo đơn vị dB (dB). **Độ lợi** là đại lượng cho biết mức khuếch đại hoặc suy giảm biên độ tín hiệu đầu ra so với đầu vào tại tần số $f$: giá trị 0 dB là giữ nguyên biên độ, giá trị âm là suy giảm và giá trị dương là khuếch đại.
- $\varphi(f)$ là độ lệch pha của điện áp đầu ra so với đầu vào (độ); dấu âm cho biết đầu ra trễ pha hơn đầu vào.

Trên Hình PL.2, trục ngang là tần số tín hiệu đầu vào chia theo thang logarit (các mốc tăng 10 lần cách đều nhau). Hai đồ thị lần lượt cho thấy tín hiệu thay đổi như thế nào khi tần số tăng dần:

- **Đồ thị biên độ (trên):** Trục đứng là độ lợi (dB), cho biết biên độ tín hiệu sau lọc còn lại bao nhiêu so với trước lọc ở từng tần số [1], [10].
  - **$f \ll f_c$ (dải thông — Pass Band):** Đường cong đi ngang gần 0 dB, nghĩa là tín hiệu tần số thấp đi qua hầu như nguyên vẹn.
  - **$f = f_c$ (tần số cắt — Corner Frequency):** Đường cong hạ xuống mức −3 dB (biên độ còn $1/\sqrt{2} \approx 70{,}7\%$ đầu vào). Khoảng từ 0 Hz đến $f_c$ là băng thông (Bandwidth).
  - **$f \gg f_c$ (dải suy giảm — Stop Band):** Đường cong dốc xuống với độ dốc tiến tới −20 dB/decade, nghĩa là tần số tăng 10 lần thì biên độ giảm khoảng 10 lần.
- **Đồ thị pha (dưới):** Trục đứng là độ lệch pha (độ), cho biết đỉnh sóng đầu ra bị trễ bao nhiêu so với đỉnh sóng đầu vào [4], [10].
  - **$f \ll f_c$:** Độ lệch pha gần 0°, đầu ra gần như cùng pha với đầu vào.
  - **$f = f_c$:** Đầu ra trễ pha −45° (trễ 1/8 chu kỳ).
  - **$f \gg f_c$:** Độ trễ pha tiến dần tới −90° (trễ gần 1/4 chu kỳ).

## 2. Bộ lọc thông thấp 2 tầng (Bậc 2)

Để tăng độ dốc suy giảm ở vùng tần số cao, có thể ghép nối tiếp hai tầng lọc RC thụ động hoặc dùng bộ lọc bậc 2 chuẩn như RLC, Sallen-Key, MFB (không trình bày chi tiết trong phụ lục này) [1], [2]. Trong phạm vi đồ án, mạch quang sử dụng cấu trúc ghép nối tiếp hai tầng RC thụ động.

![Sơ đồ mạch bộ lọc thông thấp hai tầng](hinh_phu_luc/pl_03_so_do_mach_loc_RC_hai_tang.png)

*Hình PL.3. Sơ đồ mạch bộ lọc thông thấp hai tầng.*

Khi mắc nối tiếp hai khâu $R_1C_1$ và $R_2C_2$, tầng thứ hai lấy dòng từ tầng thứ nhất gây ra hiệu ứng tải (loading effect), làm hàm truyền tổng khác với tích hai hàm truyền độc lập (Hình PL.4) [2].

![Sơ đồ hai tầng RC nối trực tiếp và hàm truyền toàn mạch](hinh_phu_luc/pl_04_ham_truyen_hai_tang_RC_noi_truc_tiep.png)

*Hình PL.4. So sánh cách tính bỏ qua tải (×) và có xét tải giữa hai tầng (✓).*

Trong Hình PL.4, nhánh đánh dấu (×) là cách tính sai do nhân trực tiếp hai hàm truyền một tầng độc lập $\frac{1}{1+sRC}$ (cho mẫu số $1+2sRC+(sRC)^2$). Nhánh đánh dấu (✓) thể hiện hàm truyền đúng khi có xét dòng mà tầng hai lấy từ nút giữa X, làm hệ số trước $sRC$ tăng từ 2 lên 3 [2], [6].

Theo Texas Instruments SPRAA88A [6, phương trình (9)–(11)], hàm truyền chuẩn của hai tầng RC nối trực tiếp là:

$$
H_2(s) = \frac{1}{s^2 R_1 R_2 C_1 C_2 + s(R_1 C_1 + R_2 C_2 + R_1 C_2) + 1}\tag{PL-10}
$$

Trường hợp hai tầng có cùng giá trị linh kiện ($R_1 = R_2 = R$, $C_1 = C_2 = C$), hàm truyền rút gọn thành $H_2(s) = \frac{1}{1 + 3sRC + (sRC)^2}$, tỷ số biên độ là $K_2(f) = \frac{1}{\sqrt{(1-x^2)^2 + 9x^2}}$ với $x = 2\pi fRC$, và tần số cắt −3 dB thực tế dịch xuống còn [6]:

$$
f_{c,\mathrm{total}} = \frac{1}{2\pi RC}\sqrt{\frac{\sqrt{53}-7}{2}} \approx \frac{0{,}3742}{2\pi RC}\tag{PL-11}
$$

*Bảng PL.2.1. So sánh đặc tính kỹ thuật giữa bộ lọc thông thấp bậc 1 và bậc 2.*

| Tham số kỹ thuật                     | Bộ lọc 1 tầng (Bậc 1)                                       | Bộ lọc 2 tầng (Bậc 2)                                      |
| ------------------------------------ | ----------------------------------------------------------- | ---------------------------------------------------------- |
| Số phần tử lưu trữ năng lượng        | 1 (1 tụ C hoặc 1 cuộn cảm L)                                | 2 (2 tụ C, hoặc 1 L + 1 C)                                 |
| Độ dốc suy giảm dải chặn             | −20 dB/decade (−6 dB/octave)                                | −40 dB/decade (−12 dB/octave)                              |
| Độ lệch pha cực đại ($f \to \infty$) | −90°                                                        | −180°                                                      |
| Ứng dụng điển hình                   | Lọc nhiễu cơ bản, khử rung phím, giữ dạng sóng tần số thấp. | Tăng suy giảm nhiễu cao tần trước ADC, lọc chống răng cưa. |

## 3. Áp dụng và tính toán trong đồ án

### 3.1. Khối đo dòng (một tầng RC)

Với tải thuần trở lý tưởng, dòng điện xoay chiều có dạng hình sin thuần ở tần số cơ bản 50/60 Hz. Tuy nhiên, trong thực tế khi có tải phi tuyến (nguồn xung, đèn LED, động cơ) hoặc xảy ra sự cố, dòng điện bị méo dạng và theo phân tích Fourier sẽ xuất hiện thêm các thành phần sóng hài ở tần số gấp bội (ví dụ với lưới 50 Hz có hài bậc 3 là 150 Hz, bậc 5 là 250 Hz, bậc 10 là 500 Hz). Do đó, mạch chọn bộ lọc thông thấp RC **một tầng** gồm R3 = 1 kΩ và C12 = 100 nF đặt trước chân PA0 nhằm hạ nhiễu cao tần nhưng vẫn giữ được dạng sóng và hạn chế suy giảm sóng hài. Tần số cắt của mạch là:

$$
f_{c,\mathrm{dòng}} = \frac{1}{2\pi R_3 C_{12}} = \frac{1}{2\pi \times 10^3 \times 100 \times 10^{-9}} \approx 1591{,}55\,\mathrm{Hz} \approx 1{,}59\,\mathrm{kHz}\tag{PL-12}
$$

Chọn ba mốc đại diện gồm **50 Hz, 60 Hz** (tần số lưới AC cơ bản) và **500 Hz** (hài bậc 10 của lưới 50 Hz) để kiểm tra khả năng giữ dạng sóng. Thay $f_{c,\mathrm{dòng}} = 1591{,}55\,\mathrm{Hz}$ vào công thức $K_1(f) = \frac{1}{\sqrt{1 + (f/f_c)^2}}$:

$$
K_1(50\,\mathrm{Hz}) = \frac{1}{\sqrt{1 + (50/1591{,}55)^2}} \approx 99{,}95\%\tag{PL-13}
$$

$$
K_1(60\,\mathrm{Hz}) = \frac{1}{\sqrt{1 + (60/1591{,}55)^2}} \approx 99{,}93\%\tag{PL-14}
$$

$$
K_1(500\,\mathrm{Hz}) = \frac{1}{\sqrt{1 + (500/1591{,}55)^2}} \approx 95{,}4\%\tag{PL-15}
$$

Kết quả cho thấy mạch giữ lại gần nguyên biên độ sóng cơ bản 50/60 Hz và hạn chế suy giảm các sóng hài thấp, đồng thời giảm nhiễu cao tần trước ADC.

### 3.2. Khối đo quang (mạng hồi tiếp TIA và hai tầng RC)

Tín hiệu cần phát hiện ở khối quang là các xung ánh sáng ngắn có sườn thay đổi nhanh; do đó nhiễu cao tần rất dễ tạo ra các đỉnh nhọn giả giống với xung sáng hồ quang. Vì vậy, mạch dùng tụ nhỏ (10 nF) để giữ băng thông cao hơn khối dòng và mắc nối tiếp **hai tầng** lọc RC nhằm suy giảm mạnh nhiễu cao tần trước ADC.

Trong mạch chuyển dòng–áp (TIA), điện trở hồi tiếp R6 = 10 kΩ mắc song song với tụ C15 = 100 pF vừa chuyển dòng quang thành điện áp, vừa ổn định mạch ở tần số cao [11], [13]. Tần số cắt của riêng mạng R6–C15 là:

$$
f_{\mathrm{fb}} = \frac{1}{2\pi R_6 C_{15}} = \frac{1}{2\pi \times 10^4 \times 100 \times 10^{-12}} \approx 159\,\mathrm{kHz}\tag{PL-16}
$$

Sau TIA, tín hiệu đi qua hai tầng lọc thông thấp RC nối trực tiếp gồm R11/C17 và R12/C18 (mỗi tầng 1 kΩ và 10 nF) trước khi vào chân PA1. Tần số cắt một tầng đứng riêng là $f_c = \frac{1}{2\pi \times 10^3 \times 10^{-8}} \approx 15{,}915\,\mathrm{kHz}$, và tần số cắt tổng hợp của cả hai tầng là:

$$
f_{c,\mathrm{quang}} \approx 0{,}3742 \times 15{,}915 \approx 5{,}96\,\mathrm{kHz}\tag{PL-17}
$$

Chọn ba mốc cách nhau 10 lần quanh tần số cắt 5,96 kHz gồm **1 kHz** (dải thông), **10 kHz** (vùng chuyển tiếp ngay sau tần số cắt) và **100 kHz** (vùng nhiễu cao tần) để minh họa đáp ứng lọc. Thay $x = 2\pi fRC$ (với $RC = 10^3 \times 10^{-8} = 10^{-5}\,\mathrm{s}$) vào công thức $K_2(f) = \frac{1}{\sqrt{(1 - x^2)^2 + 9x^2}}$:

- Tại 1 kHz ($x \approx 0{,}0628$): $K_2(1\,\mathrm{kHz}) \approx 0{,}986 = 98{,}6\%$.
- Tại 10 kHz ($x \approx 0{,}6283$): $K_2(10\,\mathrm{kHz}) \approx 0{,}505 = 50{,}5\%$.
- Tại 100 kHz ($x \approx 6{,}283$): $K_2(100\,\mathrm{kHz}) \approx 0{,}0233 = 2{,}33\%$.

Để đối chiếu tại 100 kHz, nếu chỉ dùng một tầng 1 kΩ/10 nF thì $K_1(100\,\mathrm{kHz}) = \frac{1}{\sqrt{1 + (100/15{,}915)^2}} \approx 0{,}157 = 15{,}7\%$. Như vậy, cấu trúc hai tầng giảm biên độ nhiễu cao tần ở 100 kHz mạnh hơn khoảng $15{,}7 / 2{,}33 \approx 6{,}7$ lần so với một tầng cùng giá trị R, C.

*Bảng PL.2.2. So sánh cấu hình bộ lọc thông thấp giữa khối dòng và khối quang.*

| Nội dung                  | Khối dòng (1 tầng 1 kΩ/100 nF)                       | Khối quang (2 tầng 1 kΩ/10 nF)                                                                                                           |
| ------------------------- | ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Tần số cắt (−3 dB)        | Khoảng 1,59 kHz                                      | Khoảng 5,96 kHz                                                                                                                          |
| Mức giữ biên độ tiêu biểu | 50 Hz: 99,95%; 60 Hz: 99,93%; 500 Hz: 95,4%          | 1 kHz: 98,6%; 10 kHz: 50,5%; 100 kHz: 2,33%                                                                                              |
| Lý do lựa chọn            | Giữ dạng sóng 50/60 Hz và hạn chế suy giảm sóng hài. | Giữ băng thông cao hơn khối dòng nhờ tụ nhỏ 10 nF, đồng thời tăng suy giảm nhiễu cao tần khoảng 6,7 lần ở 100 kHz so với 1 tầng (15,7%). |

## Tài liệu tham khảo

[1] Analog Devices, [A Beginner’s Guide to Filter Topologies](https://www.analog.com/en/resources/technical-articles/a-beginners-guide-to-filter-topologies.html).

[2] Analog Devices University Program, [Cascaded RC low pass filters – ADALM2000](https://wiki.analog.com/university/labs/cascaded_rc_adalm2000).

[4] Texas Instruments, *Op Amps for Everyone Design Guide*, Rev. B, chương 16, mục First-Order Low-Pass Filter. [Đọc tài liệu](https://e2echina.ti.com/cfs-file/__key/telligent-evolution-components-attachments/00-52-01-00-00-04-59-46/OP-amp-for-everyone.pdf).

[6] David M. Alter, Texas Instruments, [Using PWM Output as a Digital-to-Analog Converter on a TMS320F280x Digital Signal Controller](https://www.ti.com/lit/an/spraa88a/spraa88a.pdf), SPRAA88A, mục 4–4.2, trang 8–10.

[10] University of Colorado Boulder, Physics Undergraduate Labs, [Lab 3: Filters](https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab3/).

[11] Hamamatsu Photonics, [Si photodiodes — Technical note](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/si_pd_kspd9001e.pdf), mục 1-1, 2-6 và 3-1.

[13] Luis Orozco, Analog Devices, [Optimizing Precision Photodiode Sensor Circuit Design](https://www.analog.com/en/resources/technical-articles/optimizing-precision-photodiode-sensor-circuit-design.html), mục “AC Considerations”.

<a id="phu-luc-3"></a>

# Phụ lục 3. Điện áp BIAS

## 1. Khái niệm và tác dụng của điện áp BIAS

**Điện áp BIAS** là mức điện áp một chiều (DC) dùng để đặt điểm làm việc của mạch. Trong mạch đo tín hiệu xoay chiều, BIAS tạo mức nền để tín hiệu nằm trong dải điện áp đầu vào cho phép [1], [2]:

$$
v_{\mathrm{đo}}(t)=V_{\mathrm{BIAS}}+v_{\mathrm{tín\ hiệu}}(t)\tag{PL-18}
$$

Sau khi cộng BIAS, tín hiệu dao động quanh mức nền mới, còn **biên độ và hình dạng sóng giữ nguyên**.

## 2. Ảnh hưởng của BIAS đến dạng sóng

![Tín hiệu xoay chiều trước và sau khi cộng điện áp nền DC](hinh_phu_luc/pl_05_tin_hieu_AC_truoc_va_sau_BIAS.png)

*Hình PL.5. Ví dụ tín hiệu AC trước và sau khi cộng DC bias.*

Trong hình này, DC bias và DC offset cùng chỉ mức nền DC 2 V được cộng vào tín hiệu, nên có thể hiểu tương đương [2]. “Bias” nhấn mạnh điện áp dùng để đặt điểm làm việc của mạch; “offset” nhấn mạnh mức lệch của tín hiệu so với 0 V. Vì vậy, “AC signal with DC offset” là tín hiệu AC có thêm mức nền DC, còn biên độ sóng giữ nguyên [1], [2].

Trong Hình PL.5, tín hiệu ban đầu từ −1 đến +1 V. Sau khi cộng BIAS = 2 V, tín hiệu từ 1 đến 3 V. Với $V_H$, $V_L$ là điện áp lớn nhất và nhỏ nhất, biên độ $A$ được tính bằng:

$$
A=\frac{V_H-V_L}{2}\tag{PL-19}
$$

$$
A_{\mathrm{trước}}=\frac{1-(-1)}{2}=1\,\mathrm{V}\tag{PL-20}
$$

$$
A_{\mathrm{sau}}=\frac{3-1}{2}=1\,\mathrm{V}\tag{PL-21}
$$

Như vậy, biên độ vẫn là 1 V và điện áp đỉnh–đỉnh vẫn là 2 V. Sóng dưới trông thấp hơn vì trục đứng trải từ 0 đến 3 V, còn đồ thị trên chỉ trải từ −1 đến +1 V. Sự khác biệt nằm ở thang hiển thị, không phải biên độ tín hiệu.

## 3. Lựa chọn và tạo điện áp BIAS

Theo hướng dẫn thiết kế mạch nguồn đơn trong *AN-581* của Analog Devices [1], để tín hiệu xoay chiều đối xứng có khoảng dao động bằng nhau về hai phía ($V_{\mathrm{BIAS}} - V_{\min} = V_{\max} - V_{\mathrm{BIAS}}$), điện áp BIAS được đặt ở giữa dải điện áp sử dụng được:

$$
V_{\mathrm{BIAS}}=\frac{V_{\min}+V_{\max}}{2}\tag{PL-22}
$$

Ví dụ, dải 0–3,3 V cho $V_{\mathrm{BIAS}}=(0+3{,}3)/2=1{,}65$ V. Biên độ tín hiệu phải được giới hạn để điện áp sau khi cộng nền không vượt dải này.

Mức nền có thể được tạo bằng cầu chia áp: R1 nối từ nguồn đến điểm giữa, R2 nối từ điểm giữa xuống GND. Khi chưa có tải [2]:

$$
V_M=V_{\mathrm{CC}}\frac{R2}{R1+R2}\tag{PL-23}
$$

Với R1 = R2, mức nền bằng nửa nguồn. Nếu tải làm sụt điện áp cầu chia, dùng **bộ đệm op-amp** để hạn chế ảnh hưởng của tải [3]; tụ lọc giúp giảm nhiễu nguồn tại mức nền [1]. Mức nền ổn định giúp giảm sai lệch khi đo và khi trừ BIAS khỏi kết quả.

**Tài liệu tham khảo**

[1] Charles Kitchin, Analog Devices, [AN-581: Biasing and Decoupling Op Amps in Single Supply Applications](https://www.analog.com/en/resources/app-notes/an-581.html). Đặt điểm làm việc giữa nguồn và lọc nhiễu mức nền.

[2] Anyes Taffard, University of California, Irvine, [Voltage Divider, Capacitor, RC Circuits](https://cpb-us-e2.wpmucdn.com/sites.uci.edu/dist/b/1759/files/2017/12/Week1_VoltageDivider_Cap_RC.pdf), trang 2–3 và 13–14. Cầu chia áp, ảnh hưởng của tải và tín hiệu AC có mức lệch DC.

[3] Microchip, [MCP6001/1R/1U/2/4 — DS20001733L](https://ww1.microchip.com/downloads/aemDocuments/documents/MSLD/ProductDocuments/DataSheets/MCP6001-1R-1U-2-4-1-MHz-Low-Power-Op-Amp-DS20001733L.pdf), mục 4.7.1 “Unity Gain Buffer”. Nguyên lý sử dụng op-amp làm bộ đệm.

<a id="phu-luc-4"></a>

# Phụ lục 4. Hồi tiếp âm trong mạch dùng op-amp

## 1. Hồi tiếp âm trong mạch đệm điện áp

Op-amp khuếch đại chênh lệch giữa điện áp chân (+) và chân (−). Trong vùng tuyến tính:

$$
V_{\mathrm{out}}=A\times(V_+-V_-)\tag{PL-24}
$$

Trong đó:

- $V_{\mathrm{out}}$ là điện áp đầu ra của op-amp (V).
- $V_+$ và $V_-$ là điện áp tại chân không đảo và chân đảo (V).
- $A$ là hệ số khuếch đại vòng hở (open-loop gain) khi chưa có hồi tiếp.

Ở tần số thấp, độ lợi này có thể đạt cỡ $10^5$–$10^6$ lần, tùy op-amp và điều kiện hoạt động. Ví dụ, MCP6002 có độ lợi DC điển hình 112 dB, tương ứng $A=10^{112/20}\approx4\times10^5$ lần trong điều kiện thử của hãng [3]. Với độ lợi lớn như vậy, chênh lệch đầu vào nhỏ cũng có thể làm đầu ra bão hòa [1].

**Hồi tiếp âm** được thực hiện bằng cách đưa điện áp đầu ra trở về **đầu vào đảo (−)** để giảm chênh lệch với **đầu vào không đảo (+)** [1]. Cách hoạt động này được minh họa bằng mạch đệm điện áp dưới đây.

![Mạch khuếch đại không đảo và cấu hình bộ đệm điện áp](hinh_phu_luc/pl_06_hoi_tiep_am_mach_dem_op_amp.png)

*Hình PL.6. Từ mạch khuếch đại không đảo (trái) đến mạch đệm điện áp (phải).*

Ở mạch bên trái, R1 đưa điện áp đầu ra về chân (−), còn R2 nối chân này xuống GND. Khi thay R1 bằng dây nối và bỏ nhánh R2, ta được mạch đệm bên phải: đầu ra nối trực tiếp về chân (−), tín hiệu $V_{\mathrm{in}}$ đưa vào chân (+) [2]. Ký hiệu $V_{\mathrm{OUT}}$ trong hình tương ứng với $V_{\mathrm{out}}$ trong công thức.

Trong mạch đệm, $V_-=V_{\mathrm{out}}$. Nếu điện áp chân (−) cao hơn chân (+), đầu ra giảm; nếu thấp hơn, đầu ra tăng. Nhờ hồi tiếp này, khi mạch ổn định và hoạt động tuyến tính, $V_-\approx V_+$ [1]. Thay $V_-=V_{\mathrm{out}}$ vào công thức op-amp:

$$
V_{\mathrm{out}}=A\times(V_+-V_{\mathrm{out}})\tag{PL-25}
$$

Thu gọn được:

$$
\frac{V_{\mathrm{out}}}{V_+}=\frac{A}{1+A}\approx1\tag{PL-26}
$$

Bộ đệm **giữ điện áp đầu ra gần bằng đầu vào**. Do op-amp có **trở kháng đầu vào rất lớn**, dòng từ nguồn tín hiệu đi vào chân (+) rất nhỏ; với op-amp lý tưởng, dòng này bằng 0 [1]. Dòng cấp cho tải được cung cấp từ đầu ra op-amp trong giới hạn IC, giúp hạn chế tải làm sụt điện áp của nguồn tín hiệu nối vào **chân không đảo (+)** [2].

## 2. Vai trò trong sơ đồ nguyên lý của đồ án

*Bảng PL.4.1. Vai trò của các kênh op-amp trong sơ đồ nguyên lý.*

| Kênh                        | Cách hồi tiếp                                    | Tác dụng                                                                   |
| --------------------------- | ------------------------------------------------ | -------------------------------------------------------------------------- |
| **U3B — đệm BIAS**          | Chân 7 nối chân 6; chân 5 nhận mức giữa cầu chia | Hạn chế tải làm sụt điện áp cầu chia BIAS, giữ nền gần 1,65 V.             |
| **U3A — đệm tín hiệu dòng** | Chân 1 nối chân 2; chân 3 nhận tín hiệu          | Hạn chế đường đo phía sau ảnh hưởng tín hiệu đầu vào.                      |
| **U4B — kênh không dùng**   | Chân 7 nối chân 6; chân 5 nhận BIAS              | Giữ kênh ở trạng thái xác định, hạn chế nhiễu chéo [3].                    |
| **U4A — TIA quang**         | Điện trở và tụ hồi tiếp từ đầu ra về chân (−)    | Giữ chân (−) gần BIAS; đầu ra thay đổi để bù dòng quang qua mạng hồi tiếp. |

**U4A chuyển dòng quang của BPW34 thành điện áp.** Với cách nối trong đồ án, khi mạch hoạt động tuyến tính, dòng quang càng lớn thì điện áp đầu ra càng cao so với mức BIAS. Điện áp này qua **hai tầng lọc thông thấp** rồi tới **PA1 (ADC_LIGHT)** để bộ ADC trong MCU chuyển thành giá trị số, phục vụ nhận biết thay đổi ánh sáng.

Xem thêm: [Điện áp BIAS](#phu-luc-3).

## 3. Bản chất dòng quang và phân cực Photodiode BPW34 trong mạch TIA

- **Chiều dòng quang:** Ánh sáng hấp thụ tạo ra cặp electron–lỗ trống; điện trường vùng tiếp giáp phân tách hạt mang điện tạo dòng quang $I_{\mathrm{ph}}$ có chiều quy ước từ **cathode (K) sang anode (A)**.
- **Điều kiện phân cực:** Mạch đo giữ photodiode ở trạng thái không phân cực ($V_K = V_A$) hoặc phân cực ngược ($V_K > V_A$) để tránh dòng dẫn thuận lấn át dòng quang vốn rất nhỏ (mức $\mu\mathrm{A}$). Trong mạch TIA U4A, $V_K \approx 1{,}65\,\mathrm{V}$ và $V_A = 0\,\mathrm{V}$ nên BPW34 luôn phân cực ngược.
- **Điện dung tiếp giáp:** Cấu trúc bán dẫn PIN của BPW34 có điện dung tiếp giáp điển hình 70 pF khi không phân cực và 25 pF khi phân cực ngược 3 V (tại 1 MHz), kết hợp với điện dung ký sinh tạo trễ pha trong vòng hồi tiếp — là lý do cần mắc tụ bù pha C15 = 100 pF song song R6 = 10 kΩ.

## Tài liệu tham khảo

[1] Analog Devices, [MT-032: Ideal Voltage Feedback Op Amp](https://www.analog.com/media/en/training-seminars/tutorials/MT-032.pdf). Nguyên lý op-amp và hồi tiếp âm.

[2] Microchip, [Voltage Follower](https://developerhelp.microchip.com/xwiki/bin/view/products/amplifiers-linear/operational-amplifier-ics/introduction/basic-configurations/closed-loop/voltage-follower/). Nguyên lý bộ đệm điện áp và quan hệ với cấu hình khuếch đại không đảo.

[3] Microchip, [MCP6001/1R/1U/2/4 — DS20001733L](https://ww1.microchip.com/downloads/aemDocuments/documents/MSLD/ProductDocuments/DataSheets/MCP6001-1R-1U-2-4-1-MHz-Low-Power-Op-Amp-DS20001733L.pdf), mục 4.5 và 4.7.1. Kênh không dùng và cấu hình đệm.

<a id="phu-luc-5"></a>

# Phụ lục 5. So sánh các loại tụ điện SMD phổ biến

*Bảng PL.5.1. So sánh tụ gốm, tụ hóa nhôm và tụ tantalum dạng SMD.*

| Đặc tính / Thông số | Tụ gốm (MLCC) <br><img src="hinh_phu_luc/09_tu_gom_smd.png" alt="Tụ gốm SMD" height="90"> [1] | Tụ hóa nhôm <br><img src="hinh_phu_luc/12_tu_hoa_nhom_smd.png" alt="Tụ hóa nhôm SMD" height="90"> [2] | Tụ tantalum <br><img src="hinh_phu_luc/07_tantalum_smd.png" alt="Tụ tantalum SMD" height="90"> [3] |
| --- | --- | --- | --- |
| **Dải điện dung** | Từ cỡ pF đến hàng chục µF, phù hợp lọc và xử lý tín hiệu [1], [4], [9]. | Từ cỡ µF đến hàng nghìn µF, phù hợp dự trữ điện tích nguồn [2], [5]. | Từ dưới 1 µF đến hàng trăm µF; nhỏ gọn hơn tụ hóa nhôm cùng trị số [3], [9]. |
| **Dải điện áp** | Rộng, từ vài V đến hàng trăm V [1], [9]. | Rộng, từ vài V đến hàng trăm V [2], [10]. | Hẹp hơn, chủ yếu từ vài V đến vài chục V [3], [9]. |
| **Độ ổn định nhiệt độ** | Rất ổn định với nhóm C0G/NP0; nhóm điện dung lớn biến thiên nhiều hơn [4]. | Kém hơn ở nhiệt độ thấp do chất điện phân giảm độ dẫn [5], [9]. | Ổn định hơn tụ hóa nhôm nhờ dùng chất điện phân rắn [9]. |
| **Điện trở ESR** | Rất thấp, phù hợp lọc nhiễu cao tần [6], [9]. | Thường cao hơn, nhất là ở nhiệt độ thấp [2], [5], [9]. | Ở mức giữa tụ gốm và tụ hóa nhôm thông dụng [9]. |
| **Chịu dòng gợn sóng** | Hiệu quả ở tần số cao, ít phát nhiệt [6], [7]. | Phù hợp dòng gợn lớn tần số thấp; dòng cao làm giảm tuổi thọ [2], [5]. | Có giới hạn về nhiệt và dòng xung khi cấp nguồn [3], [9]. |
| **Phân cực** | Không phân cực, lắp hai chiều [9]. | Có phân cực; vạch “−” chỉ cực âm [2], [5]. | Có phân cực; vạch trên vỏ thường chỉ cực dương (+) [3]. |
| **Tuổi thọ & Độ tin cậy** | Điện môi rắn bền; cần tránh nứt thân gốm do uốn PCB [8], [9]. | Điện phân lỏng hao hụt theo thời gian, nhanh lão hóa khi nóng [5], [9]. | Không bị khô dung dịch nhưng nhạy với quá áp và ngược cực [3], [9]. |
| **Giá thành** | Thấp với các trị số phổ thông [9]. | Kinh tế khi cần điện dung lớn [9]. | Cao hơn tụ gốm và tụ hóa nhôm thông dụng [9]. |
| **Ứng dụng** | Lọc nguồn sát chân IC, lọc nhiễu cao tần và mạch RC [4], [6]. | San phẳng sau chỉnh lưu và dự trữ điện tích tải lớn [2], [5]. | Lọc và ổn định nguồn DC nơi cần tụ SMD nhỏ gọn [3], [9]. |

*Nhận xét:* Trong đồ án, bo Node dùng tụ gốm (MLCC) để lọc nhiễu cao tần sát chân IC và làm tụ lọc tín hiệu RC; dùng tụ tantalum cho C1 (10 µF) và C2 (22 µF) ở khối nguồn LD1117S33TR để ổn định đầu ra và tiết kiệm diện tích PCB.

### Tài liệu tham khảo

[1] Vishay, [VJ Commercial Series](https://www.vishay.com/docs/45199/vjcommercialseries.pdf), trang 1–2.

[2] Vishay, [142 CVZ — Aluminum Electrolytic Capacitors SMD](https://www.vishay.com/docs/28577/142cvz.pdf), trang 1, 5–6.

[3] Vishay, [293D — Solid Tantalum Surface Mount Chip Capacitors](https://www.vishay.com/docs/40002/293d.pdf), trang 1, 3–11.

[4] Murata, [Đặc tính và ứng dụng của các nhóm điện môi gốm](https://www.murata.com/en-eu/support/faqs/capacitor/ceramiccapacitor/char/0017).

[5] Nichicon, [General Descriptions of Aluminum Electrolytic Capacitors](https://www.nichicon.co.jp/english/products/pdf/aluminum-e.pdf).

[6] Analog Devices, [MT-101: Decoupling Techniques](https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf#page=4).

[7] Murata, [Dòng gợn cho phép đối với tụ gốm](https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/char/0001).

[8] Murata, [Nứt tụ gốm đa lớp do uốn PCB](https://article.murata.com/en-eu/article/layout-helps-prevent-chip-mlcc-from-cracking).

[9] Texas Instruments, [So sánh tụ gốm, tụ hóa nhôm và tụ tantalum rắn — SLVA759](https://www.ti.com/lit/an/slva759/slva759.pdf#page=3), mục 2.1–2.4 và Bảng 1.

[10] Nichicon, [Danh mục tụ hóa nhôm SMD điện áp cao](https://www.nichicon.co.jp/english/_assets/images/products/catalog/corporate/digital/e-chip.pdf#page=49).
