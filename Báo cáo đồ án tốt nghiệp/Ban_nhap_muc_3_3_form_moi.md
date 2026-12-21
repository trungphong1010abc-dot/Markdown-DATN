# 3.3.1. Thiết kế sơ đồ nguyên lý Node

Sơ đồ nguyên lý của Node được chia thành năm khối chức năng gồm khối nguồn, khối vi điều khiển, khối đo dòng, khối đo quang và khối truyền thông. Bảng 3.12 tổng hợp các nhãn tín hiệu và chức năng tương ứng trên các chân sử dụng của vi điều khiển STM32F103C8T6.

| Nhãn (chân MCU) | Ý nghĩa | Giải thích tên nhãn bằng tiếng Anh | Chân U5 MAX3485 liên quan |
|---|---|---|---|
| **ADC_CURRENT (PA0)** | ADC đọc điện áp kênh dòng sau lọc. Điện áp dao động quanh 1,65 V theo dòng điện trên dây tải xuyên CT. | **ADC = Analog-to-Digital Converter:** bộ chuyển đổi tương tự sang số; **Current:** dòng điện. | — [2] |
| **ADC_LIGHT (PA1)** | ADC đọc điện áp kênh quang sau hai tầng lọc. Điện áp tăng khi photodiode nhận xung sáng. | **ADC = Analog-to-Digital Converter:** bộ chuyển đổi tương tự sang số; **Light:** ánh sáng. | — [2] |
| **UART_TX (PA9)** | Phát dữ liệu tới DI U5 MAX3485. | **UART = Universal Asynchronous Receiver/Transmitter:** bộ thu/phát nối tiếp không đồng bộ; **TX = Transmit:** phát dữ liệu. | **DI (Driver Input):** dữ liệu từ UART TX đưa vào U5. [2], [7], [4] |
| **UART_RX (PA10)** | Nhận dữ liệu từ RO U5 MAX3485. | **UART = Universal Asynchronous Receiver/Transmitter:** bộ thu/phát nối tiếp không đồng bộ; **RX = Receive:** nhận dữ liệu. | **RO (Receiver Output):** dữ liệu từ U5 đưa về UART RX. [2], [4] |
| **RS485_DIR (PB0)** | Điều khiển DE và /RE để chọn phát hoặc nhận. | **RS = Recommended Standard:** tên gọi tiêu chuẩn; **485:** số hiệu tiêu chuẩn giao tiếp điện; **DIR = Direction:** chiều truyền dữ liệu. | **DE (Driver Enable):** cho phép truyền dữ liệu khi **chân DE ở mức HIGH (logic 1)**. **/RE (Receiver Enable):** cho phép nhận dữ liệu khi **chân /RE ở mức LOW (logic 0)**. [4] |
| **SWDIO (PA13), SWCLK (PA14)** | Dữ liệu và xung nhịp để nạp, gỡ lỗi bằng ST-Link. | **SWDIO = Serial Wire Debug Input/Output:** đường dữ liệu vào/ra của giao diện gỡ lỗi SWD; **SWCLK = Serial Wire Clock:** đường xung nhịp của giao diện này. | — [2] |

*Bảng 3.12. Nhãn tín hiệu và chức năng các chân của STM32F103C8T6.*

## 3.3.1.1. Thiết kế khối nguồn

Khối nguồn có nhiệm vụ nhận điện áp 5 V DC từ adapter ngoài và hạ áp xuống 3,3 V DC ổn định để cấp cho vi điều khiển, các mạch đo tương tự và khối truyền thông trên Node. Sơ đồ nguyên lý khối nguồn được trình bày trên Hình 3.2.

![Khối nguồn PCB](hinh_chuong_3/3_02_khoi_nguon.png)

*Hình 3.2. Sơ đồ nguyên lý khối nguồn PCB.*

**IC ổn áp tuyến tính U1 (LD1117S33TR)**

Nguồn 5 V từ jack DC J1 được đưa vào chân IN của IC ổn áp tuyến tính LD1117S33TR để tạo ra mức điện áp 3,3 V cấp cho toàn bộ mạch Node. Trong quá trình hoạt động, công suất tỏa nhiệt trên U1 được xác định từ điện áp vào, điện áp ra và dòng tải đo đồng thời:

$$
P_{\mathrm{U1}} \approx (V_{\mathrm{in}} - V_{\mathrm{out}}) I_{\mathrm{out}}
$$

Công suất cho phép của IC phụ thuộc vào nhiệt độ môi trường và khả năng tản nhiệt thực tế của lớp đồng trên PCB [1, Bảng 1–2].

**Tụ lọc đầu vào và đầu ra**

Tại đầu vào của U1 bố trí song song tụ tantalum C1 (10 µF) giúp giảm sụt áp khi tải tăng và tụ gốm C19 (100 nF, X7R) để lọc nhiễu cao tần. Cặp giá trị này được lựa chọn theo mạch nguồn mẫu STEVAL-HILE1G4K1 của ST [21]. Ở đầu ra, tụ tantalum C2 (22 µF) được đặt sát chân OUT nhằm giữ ổn định cho bộ ổn áp. Mặc dù nhà sản xuất chỉ yêu cầu giá trị tối thiểu 10 µF, việc chọn 22 µF giúp tụ cấp bù điện tích tốt hơn khi dòng tải thay đổi đột ngột [1].

Cả hai tụ phân cực C1 và C2 đều chọn định mức điện áp 16 V để đảm bảo độ dự phòng an toàn khi nguồn đầu vào dao động. Theo khuyến nghị giảm tải 50% của KYOCERA AVX [20], điện áp làm việc cho phép trên tụ được tính:

$$
0{,}5 \times 16 = 8\text{ V} > 5\text{ V}
$$

Về kích thước vỏ, C19 dùng vỏ 0805 (khoảng 2,0 × 1,25 mm) để đặt sát chân IN với đường mạch ngắn. C1 dùng vỏ 3528 (3,5 × 2,8 mm), còn C2 dùng vỏ 6032 (6,0 × 3,2 mm) vì ở cùng mức 22 µF/16 V trong dòng TAJ tham khảo, vỏ 6032 có điện trở nối tiếp tương đương (ESR) thấp hơn, giúp giảm sụt áp tức thời khi tụ cấp bù dòng [19].

## 3.3.1.2. Thiết kế khối MCU

Khối vi điều khiển sử dụng STM32F103C8T6 làm bộ xử lý trung tâm, đảm nhiệm việc lấy mẫu ADC từ hai kênh đo dòng và quang, đóng gói dữ liệu và gửi sang bộ thu phát RS-485. Sơ đồ nguyên lý khối MCU được thể hiện trên Hình 3.3.

![Khối MCU PCB](hinh_chuong_3/3_03_khoi_mcu.png)

*Hình 3.3. Sơ đồ nguyên lý khối MCU PCB.*

**Nguồn cấp và tụ lọc cho vi điều khiển**

Bộ chuyển đổi ADC 12 bit của STM32F103C8T6 đọc điện áp kênh dòng tại PA0 và kênh quang tại PA1 [2]. Với điện áp tham chiếu $V_{\mathrm{ref}}$ được xác định bằng cách đo VDDA so với GND analog, mỗi mức lượng tử ADC tương ứng với bước điện áp lý tưởng:

$$
q = \frac{V_{\mathrm{ref}}}{2^{12}}
$$

Các tụ lọc nguồn được bố trí theo khuyến nghị của ST [29]. Trên nguồn số VDD, mỗi chân cấp nguồn đi kèm một tụ gốm 100 nF (C3, C4, C5) đặt sát chân để cấp dòng tức thời, kết hợp cùng tụ C9 (10 µF) dự trữ điện tích chung. Trên nguồn analog VDDA, hai tụ C6 (100 nF) và C10 (1 µF) được mắc song song để giảm nhiễu cho điện áp tham chiếu của ADC [2].

**Mạch tạo xung nhịp HSE**

Thạch anh Y1 (YXC YSX531SL, 8 MHz) nối giữa chân 5 (PD0_OSC_IN) và chân 6 (PD1_OSC_OUT) của U2, kết hợp với hai tụ tải C8, C11 và mạch dao động nội để tạo nguồn xung HSE 8 MHz [2]. Khi sử dụng bộ nhân tần vòng khóa pha (PLL) bên trong vi điều khiển để tạo xung hệ thống từ HSE, tần số hệ thống được xác định theo [2], [7]:

$$
f_{\mathrm{sys}} = f_{\mathrm{HSE}} M_{\mathrm{PLL}}
$$

Trong đó:

- $f_{\mathrm{sys}}$ là tần số xung hệ thống của STM32F103C8T6 (Hz).
- $f_{\mathrm{HSE}}$ là tần số xung từ mạch thạch anh Y1 (Hz).
- $M_{\mathrm{PLL}}$ là hệ số nhân đặt trong firmware.

Thạch anh Y1 được hiệu chỉnh ở điện dung tải danh định $C_L = 20\,\mathrm{pF}$. Điện dung tải hiệu dụng mà thạch anh nhìn thấy giữa hai chân là:

$$
C_{\mathrm{L,eff}} = \frac{C_8 C_{11}}{C_8 + C_{11}} + C_S
$$

Với $C_S$ là điện dung ký sinh tương đương của chân vi điều khiển và đường mạch PCB. Khi hai tụ tải bằng nhau, giá trị mỗi tụ được chọn theo [30]:

$$
C_8 = C_{11} = 2(C_L - C_S)
$$

Trong thiết kế hiện tại, C8 và C11 đều dùng giá trị 27 pF, đóng góp 13,5 pF vào tải hiệu dụng; phần còn lại được đối chiếu với điện dung ký sinh $C_S$ của chân dao động và bố trí PCB [30].

**Mạch reset, chọn chế độ khởi động và nạp chương trình**

Chân NRST tác động mức thấp được nối với nút nhấn BT1 xuống GND để cho phép khởi động lại vi điều khiển bằng tay; khi nhả nút, điện trở kéo lên nội đưa NRST về mức cao. Tụ C7 (100 nF) được mắc song song nhằm lọc các xung nhiễu ngắn trên đường reset theo mạch khuyến nghị của ST [2, Hình 31].

Chân BOOT0 dùng để xác định chế độ khởi động khi cấp nguồn hoặc reset. Điện trở R1 (10 kΩ) kéo BOOT0 xuống GND để vi điều khiển luôn ở mức logic 0 ổn định và khởi động từ bộ nhớ Flash nội [2], [29, Hình 10 và Bảng 2]. Khi cần vào chế độ nạp chương trình hoặc khởi động từ SRAM, trạng thái được xác định kết hợp với chân BOOT1 (PB2, chân số 20 trên vỏ LQFP-48).

Việc nạp và gỡ lỗi được thực hiện qua đầu nối SWD H1 loại 5 chân, bước 2,54 mm, tương thích với mạch ST-Link V2. Toàn bộ điện trở R1 và các tụ C3–C11 đều dùng vỏ 0805 để bố trí gọn quanh vi điều khiển.

## 3.3.1.3. Thiết kế khối dòng

Khối đo dòng có nhiệm vụ chuyển đổi dòng điện xoay chiều trên dây tải xuyên qua biến dòng CT thành điện áp xoay chiều dao động quanh mức nền 1,65 V, sau đó lọc nhiễu trước khi đưa vào chân PA0 của ADC. Sơ đồ nguyên lý khối dòng và mạch tạo điện áp nền BIAS được trình bày trên Hình 3.4.

![Khối dòng và BIAS](hinh_chuong_3/3_04_khoi_dong.png)

*Hình 3.4. Sơ đồ nguyên lý khối dòng và BIAS.*

**Biến dòng CT và điện trở gánh R2**

Biến dòng CT có tỷ số 1000:1 với một lượt dây sơ cấp. Điện trở gánh R2 (150 Ω, 1%) được mắc ở hai đầu thứ cấp để chuyển đổi dòng điện thứ cấp thành điện áp xoay chiều:

$$
I_{\mathrm{s,rms}} = \frac{I_{\mathrm{p,rms}}}{1000}, \qquad V_{\mathrm{R2,rms}} = I_{\mathrm{s,rms}} R_2
$$

Từ đó, độ nhạy danh định tại hai đầu R2 tính theo dòng sơ cấp là:

$$
S_V = \frac{V_{\mathrm{R2,rms}}}{I_{\mathrm{p,rms}}} = \frac{R_2}{1000} = \frac{150}{1000} = 0{,}15\,\mathrm{V/A}
$$

**Mạch tạo mức nền 1,65 V và đệm tín hiệu**

Vì ADC của STM32F103C8T6 chỉ đo điện áp trong khoảng 0–3,3 V so với GND, mạch sử dụng cầu chia áp gồm R4 và R5 (cùng bằng 10 kΩ) để tạo mức điện áp nền ở giữa dải đo:

$$
V_{\mathrm{chia}} = V_{\mathrm{nguồn}} \frac{R_4}{R_5 + R_4} = 3{,}3 \times \frac{10}{10 + 10} = 1{,}65\,\mathrm{V}
$$

Mức 1,65 V này được đưa qua bộ đệm U3B (MCP6002-I/SN). Do ngõ vào op-amp có trở kháng rất cao nên hầu như không làm sụt áp cầu chia, trong khi ngõ ra BIAS_1V65 cung cấp dòng ổn định cho các tầng phía sau [3], [13], [14].

Đầu dưới của điện trở gánh R2 được nối vào đường BIAS_1V65 nên điện áp tại đầu trên của R2 dao động quanh mức 1,65 V so với GND:

$$
v_{\mathrm{đo}}(t) = V_{\mathrm{BIAS}} + v_{\mathrm{R2}}(t)
$$

Tín hiệu này được đưa qua bộ đệm U3A để cách ly trở kháng với mạch lọc và tụ lấy mẫu của ADC, giúp biên độ điện áp trên R2 ít bị ảnh hưởng bởi dòng nạp tụ [2], [3], [13]. Với độ nhạy 0,15 V/A và biên độ dao động tối đa ±1,65 V quanh mức nền trong dải 0–3,3 V, giới hạn dòng sơ cấp lý thuyết tính theo ADC là:

$$
I_{\mathrm{đỉnh}} = \frac{1{,}65}{0{,}15} = 11\,\mathrm{A}, \qquad I_{\mathrm{RMS}} = \frac{11}{\sqrt{2}} \approx 7{,}78\,\mathrm{A}
$$

*Nhận xét:* Giá trị 7,78 A RMS là giới hạn trên tính theo dải điện áp của ADC. Trên thực tế, dải đo tuyến tính còn phụ thuộc vào điểm bão hòa của biến dòng CT và giới hạn điện áp ra của op-amp U3A.

**Mạch lọc thông thấp R3–C12**

Trước khi đưa vào chân PA0, tín hiệu sau bộ đệm U3A đi qua bộ lọc thông thấp RC một tầng gồm R3 (1 kΩ) và C12 (100 nF) có tần số cắt [16]:

$$
f_c = \frac{1}{2\pi R_3 C_{12}} = \frac{1}{2\pi \times 10^3 \times 100 \times 10^{-9}} \approx 1{,}59\,\mathrm{kHz}
$$

Tần số cắt này cho phép thành phần cơ bản 50/60 Hz và các sóng hài cần quan sát đi qua với độ suy giảm nhỏ, đồng thời làm giảm các thành phần nhiễu cao tần. Tụ gốm C13 (100 nF) được đặt sát chân nguồn của U3 để lọc nhiễu cục bộ [3], [16], [18]. Các linh kiện R2–R5, C12 và C13 đều dùng vỏ 0805 để bố trí gọn mạch đo.

## 3.3.1.4. Thiết kế khối quang

Khối đo quang có nhiệm vụ chuyển đổi tín hiệu xung ánh sáng thu được từ photodiode thành điện áp phù hợp với dải đo của ADC (0–3,3 V), đồng thời hạn chế nhiễu cao tần trước khi đưa về chân PA1 của vi điều khiển STM32F103C8T6. Sơ đồ nguyên lý của khối được thể hiện trên Hình 3.5.

![Khối quang với hai tầng RC](hinh_chuong_3/3_05_khoi_quang.png)

*Hình 3.5. Sơ đồ nguyên lý khối quang với hai tầng RC.*

**Mạch chuyển dòng–áp (TIA) sử dụng photodiode BPW 34 S và U4A**

Trong sơ đồ, photodiode D1 (BPW 34 S) được mắc theo chế độ phân cực ngược với anode nối GND và cathode nối vào chân đảo (chân 2) của op-amp U4A (MCP6002-I/SN). Điện áp nền 1,65 V được đưa vào chân không đảo giúp giữ điện áp tại cathode gần mức 1,65 V, hạn chế dòng dẫn thuận ảnh hưởng đến phép đo dòng quang [9], [22]. Khi có ánh sáng chiếu vào, dòng quang $I_{\mathrm{ph}}$ chạy từ cathode sang anode và được chuyển đổi thành điện áp thông qua mạng hồi tiếp gồm điện trở R6 (10 kΩ) mắc song song với tụ C15 (100 pF) [3], [8], [9].

Với các thành phần tần số thấp, dung kháng của C15 lớn nên dòng hồi tiếp chủ yếu đi qua R6. Điện áp đầu ra tại chân 1 của U4A tăng tỷ lệ thuận với dòng quang theo biểu thức:

$$
V_{\mathrm{out}} \approx V_{\mathrm{BIAS}} + I_{\mathrm{ph}} R_6
$$

Trong đó:

- $I_{\mathrm{ph}}$ là dòng quang qua D1 (A).
- $V_{\mathrm{out}}$ là điện áp tại đầu ra U4A so với GND (V).
- $V_{\mathrm{BIAS}}$ là điện áp nền 1,65 V tại chân không đảo của U4A (V).
- $R_6$ là điện trở hồi tiếp, bằng 10 kΩ (Ω).

Ở tần số cao, dung kháng của C15 giảm giúp dẫn thành phần biến thiên nhanh qua nhánh tụ, từ đó ổn định mạch TIA và hạn chế hiện tượng rung hoặc tự dao động. Tần số cắt của nhánh hồi tiếp R6–C15 được xác định [8], [9], [22]:

$$
f_{\mathrm{fb}} = \frac{1}{2\pi R_6 C_{15}} = \frac{1}{2\pi \times 10 \times 10^3 \times 100 \times 10^{-12}} \approx 159\,\mathrm{kHz}
$$

Nhờ tần số cắt cao, mạch TIA vẫn đáp ứng tốt với các xung sáng có sườn thay đổi nhanh mà không làm suy giảm đáng kể biên độ tại đầu ra.

**Mạch lọc thông thấp hai tầng RC trước ADC**

Tín hiệu sau mạch TIA tiếp tục đi qua hai tầng lọc thông thấp RC mắc nối tiếp gồm R11/C17 và R12/C18, với giá trị mỗi tầng là 1 kΩ và 10 nF, trước khi đưa vào chân PA1 [17], [18]. Tần số cắt tổng hợp của bộ lọc hai tầng được tính theo công thức:

$$
f_c = \frac{\sqrt{(\sqrt{53}-7)/2}}{2\pi RC} \approx 5{,}96\,\mathrm{kHz}
$$

*Nhận xét:* Khối đo quang sử dụng hai tầng lọc thay vì một tầng như khối đo dòng do đặc điểm tín hiệu cần thu nhận khác nhau. Ở khối dòng, tín hiệu chủ yếu nằm ở tần số 50/60 Hz và các sóng hài thấp nên chỉ cần một tầng lọc 1 kΩ/100 nF là đủ giảm nhiễu cao tần mà vẫn giữ dạng sóng [16], [18]. Ngược lại, ở khối quang, nhiễu cao tần rất dễ tạo ra các đỉnh nhọn giả giống với xung sáng hồ quang. Việc mắc nối tiếp hai tầng lọc giúp suy giảm nhiễu cao tần mạnh hơn ở cả nút trung gian (C17) và ngay trước ngõ vào ADC (C18) [17], [18].

> Xem thêm ở [Phụ lục — Bộ lọc thông thấp](Phụ%20lục.md#phu-luc-2).

**Bố trí kênh U4B và tụ lọc nguồn**

Kênh op-amp còn lại (U4B) được mắc theo cấu hình đệm điện áp tại mức BIAS_1V65 và không nối tải ngoài nhằm giữ ổn định cho IC. Tụ gốm C14 (100 nF) được đặt sát chân nguồn của U4 để lọc nhiễu cục bộ [3], [13], [14]. Các điện trở R6, R11, R12 và tụ C14, C15, C17, C18 đều dùng vỏ 0805 để bố trí gọn trên PCB, rút ngắn đường hồi tiếp của U4A và đường dẫn tín hiệu tới PA1.

## 3.3.1.5. Thiết kế khối truyền thông

Khối truyền thông dùng IC MAX3485ESA+ (U5) để chuyển đổi tín hiệu UART mức 3,3 V từ STM32F103C8T6 sang tín hiệu vi sai RS-485 trên cặp dây A/B nối tới Gateway. Sơ đồ nguyên lý của khối được thể hiện trên Hình 3.6.

![Khối truyền thông PCB](hinh_chuong_3/3_06_khoi_truyen_thong.png)

*Hình 3.6. Sơ đồ nguyên lý khối truyền thông PCB.*

**Hoạt động thu phát và điều khiển chiều truyền**

Vì Node và Gateway dùng chung cặp dây vi sai A/B ở chế độ bán song công, mỗi thời điểm chỉ có một bên phát dữ liệu. Chân PB0 của vi điều khiển được nối với hai chân DE và /RE của U5 để chọn chế độ làm việc [4], [5]:

- Khi PB0 = 0 (chế độ nhận), U5 đọc chênh lệch điện áp trên cặp A/B và xuất dữ liệu qua chân RO về chân RX của STM32F103C8T6 [4].
- Khi PB0 = 1 (chế độ phát), dữ liệu từ chân TX đi vào chân DI của U5 và được đưa lên cặp dây A/B. Vi điều khiển chỉ kéo PB0 về 0 sau khi cờ TC (Transmission Complete) báo đã truyền xong bit cuối cùng [7].

Trong giai đoạn mới cấp nguồn khi PB0 chưa được cấu hình, điện trở kéo xuống R7 (10 kΩ) giữ chân này ở mức 0 để mạch mặc định ở trạng thái nhận, tránh chiếm dụng đường truyền [4]. Khi Node phát ở mức cao, dòng tiêu thụ qua R7 là $I_{\mathrm{R7}} = V_{\mathrm{PB0,H}} / R_7$.

**Điện trở kết thúc đường truyền R9**

Điện trở kết thúc R9 (120 Ω, định mức 0,25 W, vỏ 1206) được mắc song song giữa hai dây A và B tại đầu cáp phía Node để hạn chế sóng phản xạ. Trong mô hình đường truyền đơn giản, hệ số phản xạ điện áp được xác định theo:

$$
\Gamma = \frac{R_9 - Z_0}{R_9 + Z_0}
$$

Với $Z_0 = 120\,\Omega$ là trở kháng đặc trưng của cáp RBTF 2P22L2, lựa chọn R9 = 120 Ω cho hệ số phản xạ $\Gamma = 0$, giúp giảm xung dội ngược trên đường truyền [5]. Công suất tỏa nhiệt trung bình trên R9 được kiểm tra theo chênh áp hiệu dụng giữa A và B:

$$
P_{\mathrm{R9}} = \frac{V_{\mathrm{AB,rms}}^2}{R_9}
$$

**Mạch phân cực tạo mức chờ R8 và R10**

Khi cả Node và Gateway đều ngừng phát, cặp dây A/B rơi vào trạng thái thả nổi. Để giữ chênh áp ổn định ở mức logic 1 (yêu cầu $V_A - V_B \ge 0{,}2\,\mathrm{V}$ đối với MAX3485) và tránh nhiễu sinh dữ liệu rác, R8 (330 Ω) kéo dây A lên nguồn 3,3 V và R10 (330 Ω) kéo dây B xuống GND [4], [5].

Xét riêng mạng điện trở trên Node khi bỏ qua dòng vào của bộ thu, dòng chạy theo vòng 3,3 V → R8 → A → R9 → B → R10 → GND được tính:

$$
I_{\mathrm{bias}} = \frac{V_{\mathrm{CC}}}{R_8 + R_9 + R_{10}} = \frac{3{,}3}{330 + 120 + 330} \approx 4{,}23\,\mathrm{mA}
$$

Chênh lệch điện áp chờ giữa hai dây A và B trên điện trở kết thúc R9 là:

$$
V_{\mathrm{AB,chờ}} = I_{\mathrm{bias}} R_9 = 4{,}23 \times 10^{-3} \times 120 \approx 0{,}508\,\mathrm{V}
$$

*Nhận xét:* So với GND, điện áp danh định tại A là 1,904 V và tại B là 1,396 V, cho chênh áp chờ khoảng 0,508 V, lớn hơn ngưỡng tối thiểu +0,2 V của MAX3485. Khi nối thêm Gateway vào đường truyền, giá trị thực tế còn phụ thuộc vào tải và mạch phân cực ở đầu bên kia [4], [5].

Bên cạnh đó, tụ gốm C16 (100 nF) được đặt sát chân nguồn U5 để lọc nhiễu cao tần, còn cầu đấu J2 loại 3 cực bước 5 mm dùng để kết nối cáp A, B và GND. Các linh kiện R7, R8, R10 và C16 dùng vỏ 0805 để bố trí gọn quanh U5.

# 3.3.2. Thiết kế sơ đồ nguyên lý Gateway

Tại phía Gateway, hệ thống sử dụng bo ESP32 DevKit V1 kết hợp với module thu phát RS-485 MAX3485 để tiếp nhận dữ liệu đo từ Node rồi chuyển tiếp lên máy tính qua cổng USB. Sơ đồ kết nối giữa các thiết bị được thể hiện trên Hình 3.7.

![Sơ đồ kết nối ESP32 DevKit V1, module MAX3485 và cầu đấu Gateway](hinh_chuong_3/3_07_gateway_max3485_esp32_devkit_v1.png)

*Hình 3.7. Sơ đồ kết nối các linh kiện tại Gateway.*

Bo ESP32 DevKit V1 nhận nguồn 5 V trực tiếp từ laptop thông qua cáp USB Micro-B, đồng thời sử dụng chính cáp này để truyền dữ liệu qua cầu USB–UART tích hợp trên bo [11]. Chân 3V3 của ESP32 DevKit V1 cấp nguồn cho chân VCC của module MAX3485.

Giao tiếp giữa ESP32 DevKit V1 và module MAX3485 được thực hiện qua kênh UART2, với chân GPIO21 nối vào chân EN để điều khiển chiều truyền nhận [12]. Khi EN ở mức 0, module đọc tín hiệu vi sai trên cặp A/B và đưa dữ liệu từ TXD về chân RX2 (GPIO16). Khi EN ở mức 1, dữ liệu từ chân TX2 (GPIO17) được đưa vào RXD để phát lên đường cáp RS-485 về phía Node. Cầu đấu 3 cực bước 5 mm dùng để cố định các dây A, B và GND của cáp nối giữa Gateway và Node [5].
