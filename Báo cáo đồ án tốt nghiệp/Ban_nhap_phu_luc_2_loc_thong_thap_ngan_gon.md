# 1. Bộ lọc thông thấp RC một tầng

Mạch lọc thông thấp RC gồm điện trở R mắc nối tiếp từ đầu vào $V_i$ đến đầu ra $V_o$, tụ C nối từ $V_o$ xuống GND. Khi tần số tăng, dung kháng của tụ $X_C = 1/(2\pi fC)$ giảm khiến sụt áp trên R tăng và điện áp đầu ra giảm. Nhờ vậy, mạch cho tín hiệu tần số thấp đi qua với độ suy giảm nhỏ và hạn chế các thành phần nhiễu tần số cao [1].

![Sơ đồ mạch và đáp ứng biên độ, pha của bộ lọc thông thấp RC một tầng](hinh_phu_luc/01_dap_ung_bode_loc_RC_mot_tang.png)

*Hình PL.2.1. Sơ đồ mạch và đáp ứng biên độ, pha của bộ lọc thông thấp RC một tầng.*

Khi bỏ qua trở kháng nguồn và tải ngoài, tỷ số biên độ, tần số cắt −3 dB và độ lệch pha của bộ lọc một tầng lần lượt được xác định theo [4], [10]:

$$
K_1(f) = \frac{1}{\sqrt{1 + (f/f_c)^2}}, \qquad f_c = \frac{1}{2\pi RC}, \qquad \varphi(f) = -\arctan\left(\frac{f}{f_c}\right)
$$

Trong đó:

- $K_1(f)$ là tỷ số biên độ đầu ra so với đầu vào tại tần số $f$ (không có đơn vị).
- $f_c$ là tần số cắt −3 dB, tại đó biên độ đầu ra còn khoảng 70,7% đầu vào (Hz).
- $\varphi(f)$ là độ lệch pha của đầu ra so với đầu vào (độ).

Trong vùng tần số cao ($f \gg f_c$), độ lợi điện áp $G_{\mathrm{dB}}(f) = 20\log_{10} K_1(f)$ giảm với độ dốc tiến tới −20 dB/decade (tần số tăng 10 lần thì biên độ giảm khoảng 10 lần) [1], [10].

# 2. Bộ lọc thông thấp RC hai tầng nối trực tiếp

![Sơ đồ mạch bộ lọc thông thấp hai tầng](hinh_phu_luc/02_so_do_mach_loc_RC_hai_tang.png)

*Hình PL.2.2. Sơ đồ mạch bộ lọc thông thấp hai tầng.*

Khi mắc nối tiếp trực tiếp hai tầng lọc RC có cùng giá trị linh kiện ($R_1 = R_2 = R$, $C_1 = C_2 = C$), tầng hai lấy dòng từ nút giữa X làm thay đổi đáp ứng của tầng một [2]. Vì vậy, hàm truyền toàn mạch khác với tích đơn giản của hai tầng đứng riêng (Hình PL.2.3).

![Sơ đồ hai tầng RC nối trực tiếp và hàm truyền toàn mạch](hinh_phu_luc/03_ham_truyen_hai_tang_RC_noi_truc_tiep.png)

*Hình PL.2.3. So sánh cách tính bỏ qua tải (×) và có xét tải giữa hai tầng (✓).*

Theo tài liệu ứng dụng SPRAA88A của Texas Instruments [6, phương trình (9)–(11)], hàm truyền chuẩn, tỷ số biên độ tại tần số $f$ và tần số cắt −3 dB của hai tầng RC giống nhau nối trực tiếp là:

$$
H_2(s) = \frac{1}{1 + 3sRC + (sRC)^2}, \qquad K_2(f) = \frac{1}{\sqrt{(1 - x^2)^2 + 9x^2}}, \qquad x = 2\pi fRC
$$

$$
f_{c,\mathrm{total}} = \frac{1}{2\pi RC}\sqrt{\frac{\sqrt{53}-7}{2}} \approx 0{,}3742\,f_c
$$

*Nhận xét:* Với mỗi tầng 1 kΩ/10 nF, tần số cắt của một tầng đứng riêng là $f_c \approx 15{,}92\,\mathrm{kHz}$, còn tần số cắt tổng hợp của hai tầng nối trực tiếp là:

$$
f_{c,\mathrm{total}} \approx 0{,}3742 \times 15{,}915 \approx 5{,}96\,\mathrm{kHz}
$$

# 3. Áp dụng và so sánh trong đồ án

## 3.1. Đặc tính lọc của mạng hồi tiếp R6–C15 (TIA)

Trong khối quang, mạng hồi tiếp R6 = 10 kΩ song song C15 = 100 pF chuyển dòng quang $I_{\mathrm{ph}}$ thành điện áp $V_{\mathrm{out}} \approx V_{\mathrm{BIAS}} + I_{\mathrm{ph}}R_6$ ở tần số thấp và hỗ trợ bù pha, ổn định mạch TIA ở tần số cao [11], [13]. Hằng số thời gian và tần số cắt của riêng mạng R6–C15 là:

$$
\tau_f = R_6 C_{15} = 1\,\mathrm{\mu s}, \qquad f_{\mathrm{RC}} = \frac{1}{2\pi \tau_f} \approx 159\,\mathrm{kHz}
$$

## 3.2. Đáp ứng xung tính toán của đường đo quang

Hình PL.2.4 minh họa sự thay đổi dạng xung giả định 10 µA/10 µs khi đi qua TIA và hai tầng lọc 1 kΩ/10 nF [3], [6], [11].

![Dòng quang, điện áp trước và sau hai tầng lọc RC](hinh_phu_luc/06_dap_ung_xung_duong_do_quang.png)

*Hình PL.2.4. Đáp ứng tính toán của đường đo quang trước và sau hai tầng lọc RC [3], [11].*

- **Trước lọc (chân 1 U4A):** Do $\tau_f = 1\,\mathrm{\mu s}$ nhỏ hơn độ rộng xung 10 µs, điện áp tăng nhanh và đạt gần 100 mV so với BIAS trước khi xung kết thúc.
- **Sau lọc hai tầng (PA1):** Tụ C17 và C18 nạp chậm hơn nên điện áp đạt đỉnh 26,28 mV tại 15,96 µs (muộn hơn thời điểm kết thúc xung) rồi giảm dần thành đuôi xung (còn 8,39 mV tại 50 µs và 1,24 mV tại 100 µs).

*Nhận xét:* Hai tầng lọc làm giảm đỉnh xung và kéo dài đuôi xung, nhưng đổi lại giảm mạnh nhiễu cao tần trước ADC [13]. Phép đo thực tế đồng thời tại chân 1 U4A và PA1 sẽ được dùng làm cơ sở chọn ngưỡng phát hiện xung sáng phù hợp.

## 3.3. So sánh bộ lọc khối dòng và khối quang

Sử dụng các công thức biên độ $K_1(f)$ và $K_2(f)$, bảng dưới đây đối chiếu cấu hình và mức giữ biên độ của hai khối đo trong đồ án:

| Nội dung | Khối dòng (một tầng 1 kΩ/100 nF) | Khối quang (hai tầng 1 kΩ/10 nF) |
|---|---|---|
| Tín hiệu cần giữ | Sóng chính 50/60 Hz và các sóng hài thấp. | Xung sáng ngắn (biên độ và thời điểm vượt ngưỡng). |
| Tần số cắt (−3 dB) | Khoảng 1,59 kHz. | Khoảng 5,96 kHz. |
| Mức giữ biên độ tiêu biểu | 50 Hz: 99,95%; 60 Hz: 99,93%; 500 Hz: 95,4% (nếu dùng 2 tầng cùng R, C chỉ còn 76,7%). | 1 kHz: 98,6%; 10 kHz: 50,5%; 100 kHz: 2,33% (nếu dùng 1 tầng cùng R, C còn 15,7%). |
| Lý do chọn | Hạn chế suy giảm sóng hài trong khi vẫn giảm nhiễu cao tần (tại 10 kHz còn 15,7%). | Giữ băng thông cao hơn khối dòng nhờ tụ nhỏ 10 nF, đồng thời tăng suy giảm nhiễu cao tần khoảng 6,7 lần ở 100 kHz nhờ mắc hai tầng. |

# Tài liệu tham khảo

[1] Analog Devices, [A Beginner’s Guide to Filter Topologies](https://www.analog.com/en/resources/technical-articles/a-beginners-guide-to-filter-topologies.html).

[2] Analog Devices University Program, [Cascaded RC low pass filters – ADALM2000](https://wiki.analog.com/university/labs/cascaded_rc_adalm2000).

[3] Analog Devices, [Transient Response of RC Circuit](https://www.analog.com/en/resources/analog-dialogue/studentzone/2019/07/25/14/46/studentzone-april-2018.html).

[4] Texas Instruments, *Op Amps for Everyone Design Guide*, Rev. B, chương 16, mục First-Order Low-Pass Filter. [Đọc tài liệu](https://e2echina.ti.com/cfs-file/__key/telligent-evolution-components-attachments/00-52-01-00-00-04-59-46/OP-amp-for-everyone.pdf).

[6] David M. Alter, Texas Instruments, [Using PWM Output as a Digital-to-Analog Converter on a TMS320F280x Digital Signal Controller](https://www.ti.com/lit/an/spraa88a/spraa88a.pdf), SPRAA88A, mục 4–4.2, trang 8–10.

[10] University of Colorado Boulder, Physics Undergraduate Labs, [Lab 3: Filters](https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab3/).

[11] Hamamatsu Photonics, [Si photodiodes — Technical note](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/si_pd_kspd9001e.pdf), mục 1-1, 2-6 và 3-1.

[13] Luis Orozco, Analog Devices, [Optimizing Precision Photodiode Sensor Circuit Design](https://www.analog.com/en/resources/technical-articles/optimizing-precision-photodiode-sensor-circuit-design.html), mục “AC Considerations”.
