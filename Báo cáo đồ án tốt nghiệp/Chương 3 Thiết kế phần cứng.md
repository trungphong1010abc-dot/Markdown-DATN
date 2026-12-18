# CHƯƠNG 3: THIẾT KẾ PHẦN CỨNG

## 3.1. Yêu cầu và sơ đồ khối phần cứng

Dựa trên nguyên lý ở Chương 2, các mạch đo chuyển dòng điện và ánh sáng thành tín hiệu điện áp phù hợp với đầu vào của Node. Node số hóa tín hiệu rồi gửi dữ liệu đến Gateway. Đường đi của tín hiệu là cơ sở để xác định yêu cầu và điểm đo kiểm của từng khối phần cứng.

### 3.1.1. Yêu cầu thiết kế và kế hoạch đánh giá

Bảng 3.1 trình bày yêu cầu thiết kế của từng khối trên Node và phép đo tương ứng để kiểm tra các yêu cầu đó.

| Khối chức năng    | Đầu vào                                | Đầu ra                                               | Chức năng và yêu cầu thiết kế                                                                                 | Phương thức đo kiểm                                                                                                                                                                                   | Mục đích                                                                                                        |
| ----------------- | -------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Khối nguồn        | 5 V DC từ adapter                      | 3,3 V DC ±1%                                         | Hạ áp và lọc nguồn cho Node.                                                                                  | Dùng VOM đo điện áp đầu ra khối nguồn khi không tải và có tải; dùng máy hiện sóng đo độ gợn nguồn.                                                                                                    | Xác nhận nguồn 3,3 V ổn định và ít nhiễu để cấp cho vi điều khiển, cảm biến.                                    |
| Khối dòng         | Dòng sơ cấp qua CT                     | Điện áp kênh dòng dao động quanh 1,65 V, đưa vào ADC | CT có tỷ số 1000:1. Điện trở gánh chuyển dòng thứ cấp thành điện áp. Mạch dịch mức và lọc tín hiệu trước ADC. | Cấp dòng tải mẫu qua biến dòng; dùng máy hiện sóng đo điện áp trên điện trở gánh và tại đầu ra khối đo dòng.                                                                                          | Kiểm tra tỷ lệ chuyển dòng–áp, mức nền 1,65 V và dạng sóng không bị cắt đỉnh.                                   |
| Khối quang        | Xung ánh sáng chiếu vào cảm biến quang | Điện áp kênh quang sau lọc (1,65–3,3 V), đưa vào ADC | Chuyển dòng quang thành điện áp và lọc tín hiệu để phát hiện xung sáng hồ quang.                              | Chiếu xung sáng mẫu vào cảm biến quang; dùng máy hiện sóng đo điện áp trước và sau mạch lọc.                                                                                                          | Xác nhận mạch phản ứng nhanh với xung sáng và tự trở về mức nền khi tắt sáng.                                   |
| Khối MCU          | Điện áp kênh dòng và kênh quang        | Dữ liệu số qua USART                                 | Lấy mẫu ADC 12 bit, xử lý và đóng gói dữ liệu.                                                                | Dùng VOM đo điện áp tại hai chân đầu vào ADC rồi so sánh với mã số đọc được qua mạch nạp gỡ lỗi ST-Link (ví dụ 1,65 V tương ứng mã ADC khoảng 2048); kiểm tra giá trị dòng, quang trong bản tin UART. | Kiểm tra độ chính xác số hóa ADC và việc đóng gói đúng giá trị dòng, quang.                                     |
| Khối truyền thông | UART 3,3 V từ STM32F103C8T6            | Tín hiệu vi sai A/B                                  | Truyền nhận bán song công qua RS-485 với Gateway ESP32 DevKit V1.                                             | Đặt cả Node và Gateway ở chế độ nhận (ngừng phát), dùng VOM thang DC đo áp chờ giữa hai dây RS-485 ($\ge +0{,}2\text{ V}$); gửi gói tin mẫu từ Node qua Gateway lên máy tính.                         | Giữ đường truyền ở mức logic 1 ổn định khi rảnh (tránh nhiễu sinh dữ liệu rác) và xác nhận truyền đúng bản tin. |

*Bảng 3.1. Đầu vào, đầu ra, yêu cầu thiết kế phần cứng và phương thức đo kiểm các khối của Node.*

**Kế hoạch đánh giá theo yêu cầu**

Mẫu thử được đánh giá theo các yêu cầu về nguồn cấp, thu tín hiệu dòng điện và ánh sáng, và truyền dữ liệu trong điều kiện phòng thí nghiệm. Ở giai đoạn phát triển tiếp theo, dự kiến rà soát thiết kế PCB theo IPC, thử phát xạ và khả năng chịu nhiễu điện từ, rồi xác định yêu cầu CE hoặc FCC nếu thương mại hóa. Các hạng mục này chưa được thực hiện trong đồ án.

### 3.1.2. Sơ đồ khối và kịch bản kiểm thử hệ thống

Hệ thống được tổ chức theo mô hình Node–Gateway. Node thu thập tín hiệu dòng điện và ánh sáng, sau đó gửi dữ liệu đo đến Gateway qua RS-485. Gateway chuyển tiếp dữ liệu qua USB để laptop giám sát và lưu kết quả. Hình 3.1 thể hiện các khối chức năng và kết nối giữa các thiết bị.

![Sơ đồ khối hệ thống Node–Gateway](hinh_chuong_3/3_01_so_do_khoi_node_gateway_devkit_v1.png)

*Hình 3.1. Sơ đồ khối hệ thống Node–Gateway.*

Trong sơ đồ, các đường màu nâu biểu diễn đường cấp nguồn. Các đường màu xanh nét liền biểu diễn đường tín hiệu đo và giao tiếp. Các đường nét đứt biểu diễn kết nối dùng để nạp chương trình và gỡ lỗi.

- **Nguồn cấp:** Adapter cấp 5 V cho Node, bộ ổn áp tạo nguồn 3,3 V. Laptop cấp 5 V qua USB cho ESP32 DevKit V1 và ST-Link V2. ESP32 DevKit V1 cấp 3,3 V cho module RS-485 của Gateway.
- **Đường tín hiệu:** Tín hiệu đo dòng và ánh sáng đi vào hai kênh ADC của STM32F103C8T6. UART nối vi điều khiển với bộ thu phát RS-485, còn cặp dây A/B nối Node với Gateway.
- **Nạp chương trình:** ST-Link V2 kết nối với STM32F103C8T6 qua SWD. SWD (Serial Wire Debug) là giao diện dùng để nạp chương trình và gỡ lỗi. SWDIO truyền dữ liệu hai chiều, SWCLK mang xung nhịp từ ST-Link và GND là mốc điện áp chung. Có thể dùng dây jumper để nối các chân tương ứng giữa ST-Link V2 và đầu nối SWD trên Node.

Khi hệ thống hoạt động, STM32F103C8T6 số hóa tín hiệu từ các khối đo rồi gửi dữ liệu qua Gateway đến máy tính. Bảng 3.2 mô tả cách tín hiệu được truyền trên từng chặng.

| Chặng                               | Tên        | Bản chất và vai trò trong hệ thống                                                                                                                                                                                    | Chế độ truyền                                                                                                                                                                            |
| ----------------------------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Khối đo → STM32F103C8T6                     | **Analog** | **Dạng tín hiệu tương tự.** Hai điện áp từ khối đo dòng và khối đo quang đi vào hai kênh ADC của STM32F103C8T6. ADC lấy mẫu và chuyển mỗi mức điện áp thành giá trị số để STM32F103C8T6 xử lý.                                             | **Đơn công (một chiều).** Tín hiệu đo đi từ các khối đo vào ADC của STM32F103C8T6.                                                                                                                          |
| STM32F103C8T6 ↔ IC MAX3485 trong Node  | **UART**   | **Giao tiếp số nối tiếp không đồng bộ.** Khi phát, chân TX của STM32F103C8T6 gửi dữ liệu đến bộ thu phát RS-485. Khi thu, bộ thu phát đưa dữ liệu về chân RX của STM32F103C8T6.                                                       | **Toàn song công.** TX và RX là hai đường riêng nên giao diện có thể phát và nhận đồng thời. Trong mạch này, MAX3485 được điều khiển để luân phiên phát và thu trên bus A/B. |
| Node ↔ Gateway                      | **RS-485** | **Chuẩn điện ở lớp vật lý.** IC MAX3485 ở Node và module RS-485 ở Gateway truyền các bit qua cặp dây A/B. Bộ thu đọc bit dựa trên chênh lệch điện áp giữa hai dây. Nội dung và cấu trúc bản tin do phần mềm quy định. | **Bán song công.** Hai đầu dùng chung cặp A/B, nên mỗi thời điểm chỉ một đầu phát. Node và Gateway đổi lượt để gửi dữ liệu theo hai chiều.                                               |
| Module RS-485 ↔ ESP32 DevKit V1 trong Gateway | **UART**   | **Giao tiếp số nối tiếp không đồng bộ.** TX của mỗi bên nối với RX của bên kia. Hai bên truyền từng bit, dùng cùng tốc độ và định dạng khung.                                                                         | **Toàn song công.** TX và RX tách riêng. ESP32 DevKit V1 điều khiển module đổi lượt phát và thu trên bus RS-485 bán song công. |
| Gateway → laptop                    | **USB**    | **Chuẩn giao tiếp số quy định cả tín hiệu điện và giao thức truyền dữ liệu.** Cầu USB–UART trên bo chuyển dữ liệu từ UART của ESP32 DevKit V1 sang USB để laptop đọc qua cổng nối tiếp ảo.                                      | **Bán song công trên đường USB 2.0.** Laptop và Gateway luân phiên truyền trên cặp D+/D−. Riêng dữ liệu đo đi một chiều từ Gateway đến laptop.                                    |

*Bảng 3.2. Dạng tín hiệu, chuẩn giao tiếp và chế độ truyền trong hệ thống Node–Gateway.*

**Kịch bản kiểm thử hệ thống**

Cấp dòng tải mẫu qua CT và chiếu xung sáng mẫu vào cảm biến. Cho Node gửi dữ liệu qua RS-485 đến Gateway, sau đó kiểm tra dữ liệu nhận trên máy tính qua USB. Phép thử đạt khi bản tin trên máy tính có đủ trường và nội dung khớp với bản tin Node gửi.

## 3.2. Linh kiện và thiết bị sử dụng

Sơ đồ nguyên lý của Node được chia thành năm khối theo chức năng để dễ theo dõi khi thiết kế và kiểm tra từng phần.

- **Khối nguồn** chuyển 5 V từ adapter thành 3,3 V để cấp cho mạch.
- **Khối MCU** dùng STM32F103C8T6 để lấy mẫu và xử lý dữ liệu đo.
- **Khối đo dòng** chuyển dòng thứ cấp của biến dòng thành điện áp phù hợp với ADC.
- **Khối đo quang** chuyển dòng quang của photodiode thành điện áp và lọc tín hiệu trước khi đưa vào ADC.
- **Khối truyền thông** dùng IC MAX3485 để chuyển đổi giữa UART của STM32F103C8T6 và đường truyền RS-485.

Ở Gateway, bo ESP32 DevKit V1 và module MAX3485 tích hợp sẵn các mạch cần thiết cho giao tiếp USB và RS-485, giúp đơn giản hóa việc lắp ráp. Module đưa dữ liệu từ đường RS-485 vào UART của ESP32 DevKit V1, sau đó ESP32 DevKit V1 chuyển dữ liệu đến laptop qua USB.

### 3.2.1. Bo mạch Node

#### 3.2.1.1. Khối nguồn

| Mã  | Linh kiện                | Package |  SL | Ghi chú                 |
| --- | ------------------------ | ------- | --: | ----------------------- |
| J1  | Jack DC cái 5,5 × 2,1 mm | THT     |   1 | Nhận nguồn 5 V từ adapter |
| U1  | LDO LD1117S33TR, 3,3 V   | SOT-223 |   1 | Hạ 5 V xuống 3,3 V [1]  |
| C1  | Tụ tantalum 10 µF, 16 V  | 3528    |   1 | Giảm biến động nguồn đầu vào U1; có phân cực |
| C19 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Lọc nhiễu tần số cao tại đầu vào U1 |
| C2  | Tụ tantalum 22 µF, 16 V  | 6032    |   1 | Ổn định đầu ra 3,3 V của U1; có phân cực |

*Bảng 3.3. Linh kiện khối nguồn của Node.*

#### 3.2.1.2. Khối MCU

| Mã      | Linh kiện                          | Package            |  SL | Ghi chú                                                      |
| ------- | ---------------------------------- | ------------------ | --: | ------------------------------------------------------------ |
| U2      | STM32F103C8T6                      | LQFP-48            |   1 | Đọc tín hiệu dòng, quang và trao đổi dữ liệu với gateway [2] |
| C3–C5   | Tụ gốm 100 nF (104), X7R, 50 V     | 0805               |   3 | Lọc từng chân VDD                                            |
| C9      | Tụ gốm 10 µF (106), X7R, 16 V      | 0805               |   1 | Dự trữ điện tích trên nguồn MCU                              |
| C6      | Tụ gốm 100 nF (104), X7R, 50 V     | 0805               |   1 | Giảm nhiễu nguồn analog VDDA                                 |
| C10     | Tụ gốm 1 µF (105), X7R, 50 V       | 0805               |   1 | Lọc nguồn analog VDDA cùng C6                                |
| Y1      | YXC YSX531SL — 8 MHz, 20 pF        | 5,0 × 3,2 mm       |   1 | Tạo xung clock ngoài 8 MHz                                   |
| C8, C11 | Tụ gốm 27 pF (270), ±5%, C0G, 50 V | 0805               |   2 | Tụ tải thạch anh                                             |
| R1      | Điện trở 10 kΩ, 1%, 0,125 W        | 0805               |   1 | Kéo BOOT0 xuống GND                                          |
| C7      | Tụ gốm 100 nF (104), X7R, 50 V     | 0805               |   1 | Giảm nhiễu trên chân reset NRST                              |
| BT1     | Nút RESET 2 chân, 3 × 6 × 2,5 mm   | SMD 3 × 6 × 2,5 mm |   1 | Nút nhấn reset, thường hở                                    |
| H1      | Header SWD 1×5, 2,54 mm            | Header             |   1 | Kết nối ST-Link để nạp và gỡ lỗi chương trình                |

*Bảng 3.4. Linh kiện khối vi điều khiển của Node.*

#### 3.2.1.3. Khối dòng

| Mã | Linh kiện | Package | SL | Ghi chú |
|---|---|---|---:|---|
| P1 | Terminal TE 282837-2, 2 cực, 5,08 mm | THT | 1 | Đầu nối CT |
| U3 | MCP6002-I/SN | SOIC-8 | 1 | Đệm tín hiệu dòng và điện áp nền 1,65 V [3] |
| R2 | Điện trở 150 Ω, 1%, 0,125 W | 0805 | 1 | Chuyển dòng thứ cấp CT thành điện áp |
| R5, R4 | Điện trở 10 kΩ, 1%, 0,125 W | 0805 | 2 | Chia nguồn 3,3 V để tạo điện áp nền 1,65 V |
| C13 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Giảm nhiễu nguồn U3 |
| R3 | Điện trở 1 kΩ, 1%, 0,125 W | 0805 | 1 | Cùng C12 lọc nhiễu trước ADC dòng |
| C12 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Cùng R3 lọc nhiễu trước ADC dòng |

*Bảng 3.5. Linh kiện khối đo dòng của Node.*

#### 3.2.1.4. Khối quang

| Mã | Linh kiện | Package | SL | Ghi chú |
|---|---|---|---:|---|
| D1 | BPW 34 S-Z | SMD gullwing | 1 | Chuyển ánh sáng thành dòng điện |
| U4 | MCP6002-I/SN | SOIC-8 | 1 | Chuyển dòng quang thành điện áp; kênh B không nối tải ngoài [3] |
| R6 | Điện trở 10 kΩ, 1%, 0,125 W | 0805 | 1 | Đặt hệ số chuyển dòng quang thành điện áp |
| C15 | Tụ gốm 100 pF (101), ±5%, C0G, 50 V | 0805 | 1 | Mắc song song R6, hỗ trợ ổn định mạch TIA |
| C14 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Giảm nhiễu nguồn U4 |
| R11, R12 | Điện trở 1 kΩ, 1%, 0,125 W | 0805 | 2 | Cùng C17/C18 tạo hai tầng lọc nhiễu trước ADC quang |
| C17, C18 | Tụ gốm 10 nF (103), ±10%, X7R, 50 V | 0805 | 2 | Cùng R11/R12 tạo hai tầng lọc quang lắp cố định |

*Bảng 3.6. Linh kiện khối đo quang của Node.*

#### 3.2.1.5. Khối truyền thông

| Mã | Linh kiện | Package | SL | Ghi chú |
|---|---|---|---:|---|
| U5 | MAX3485ESA+ | SOIC-8 | 1 | UART–RS485, nguồn 3,3 V [4] |
| C16 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Giảm nhiễu nguồn U5 |
| R7 | Điện trở 10 kΩ, 1%, 0,125 W | 0805 | 1 | Kéo chân điều khiển xuống GND để mặc định nhận |
| J2 | Terminal TE 282836-3, 3 cực, 5 mm | THT | 1 | Đầu nối A/B/GND |
| R9 | Điện trở 120 Ω, 1%, 0,25 W | 1206 | 1 | Điện trở kết thúc đường truyền RS485 |
| R8, R10 | Điện trở 330 Ω, 1%, 0,125 W | 0805 | 2 | Kéo A lên và B xuống để tạo mức chờ cho bus |

*Bảng 3.7. Linh kiện khối truyền thông của Node.*

### 3.2.2. Bo mạch Gateway

- **ESP32 DevKit V1:** giao tiếp với node, nhận nguồn và truyền dữ liệu qua USB laptop. [11]
- **Module MAX3485:** chuyển đổi UART–RS485, nguồn 3,3 V từ bo ESP32 DevKit V1; GPIO21 điều khiển phát/nhận. [4]
- **Cầu đấu TE 282836-3, 3 cực, bước chân 5 mm: 1 cái**, kẹp cáp A/B/GND phía gateway.

### 3.2.3. Thiết bị ngoại vi và dụng cụ kiểm thử

#### 3.2.3.1. Biến dòng CT

| Linh kiện            | Số lượng | Vị trí sử dụng                               | Ghi chú                             |
| -------------------- | -------- | -------------------------------------------- | ----------------------------------- |
| CT DL-CT08CL6-1000/1 | 1        | Dây tải đi qua lỗ CT; hai dây thứ cấp nối P1 | Đo dòng tải, tỷ số biến dòng 1000:1 |

*Bảng 3.8. Biến dòng CT của hệ thống.*

#### 3.2.3.2. Nguồn cấp ngoài, dây và đầu nối

| Linh kiện                                     | Số lượng | Vị trí sử dụng                     | Ghi chú                                                     |
| --------------------------------------------- | -------: | ---------------------------------- | ----------------------------------------------------------- |
| Adapter cách ly 5 VDC–2 A, phích 5,5 × 2,1 mm |        1 | Jack J1 của node                   | Cấp nguồn 5 V riêng cho node                                |
| Cáp USB Micro-B có dữ liệu                    |        1 | Giữa gateway và laptop             | Cấp nguồn gateway và truyền dữ liệu                         |
| Cáp RS485 RBTF 2P22L2, 4 lõi, dài khoảng 1 m  |        1 | Giữa J2 của node và gateway        | Trở kháng đặc trưng 120 Ω; truyền A/B và nối GND tham chiếu |
| Bộ ST-Link V2 và dây SWD                      |        1 | Giữa laptop và đầu H1 của node     | Nạp và gỡ lỗi chương trình; node nhận nguồn từ adapter      |
| USB–RS485 CH340                               |        1 | Giữa laptop và cổng RS485 của node | Gửi, nhận bản tin để kiểm tra giao tiếp RS485               |

*Bảng 3.9. Nguồn cấp ngoài, dây và đầu nối.*

#### 3.2.3.3. Bộ tải thử CT

| Linh kiện                                        | Số lượng | Vị trí sử dụng                          | Ghi chú                                          |
| ------------------------------------------------ | -------- | --------------------------------------- | ------------------------------------------------ |
| Nguồn cách ly 12 VAC–1,5 A                       | 1        | Hai đầu mạch tải điện trở               | Tạo dòng AC để kiểm thử CT                       |
| Điện trở sứ 50 Ω–25 W                            | 3        | Các nhánh song song của mạch tải 12 VAC | Tạo ba mức dòng thử bằng 1, 2 hoặc 3 nhánh       |
| Bộ dây silicone 20 AWG, cọc vít và đế chịu nhiệt | 1        | Mạch tải 12 VAC bên ngoài node          | Nối dây tải, cố định đầu nối và đỡ điện trở nóng |

*Bảng 3.10. Linh kiện của bộ tải thử biến dòng.*

#### 3.2.3.4. Nguồn sáng và dụng cụ đo

| Linh kiện                            | Số lượng | Vị trí sử dụng                                     | Ghi chú                                                 |
| ------------------------------------ | -------: | -------------------------------------------------- | ------------------------------------------------------- |
| Đồng hồ AC/DC                        |        1 | Đường nguồn node và mạch tải 12 VAC                | Đo điện áp nguồn và dòng tải 0,24–0,72 A                |
| Oscilloscope ≥2 kênh, kèm 2 probe    |        1 | Các điểm trước và sau bộ lọc dòng, quang           | So sánh dạng sóng, đo biên độ và thời gian đáp ứng      |
| Bộ đèn pin, tấm che và thước         |        1 | Trước cảm biến BPW 34 S-Z                          | Tạo ánh sáng liên tục, che sáng và đo khoảng cách chiếu |
| LED trắng 5 mm                       |        1 | Trước cảm biến BPW 34 S-Z                          | Tạo chớp sáng ngắn để kiểm thử khối quang               |
| Điện trở 330 Ω, ≥0,125 W             |        1 | Mắc nối tiếp LED thử                               | Hạn dòng qua LED                                        |
| ESP32 DevKit V1 tạo xung LED            |        1 | GPIO nối LED thử qua điện trở 330 Ω                | Điều chỉnh thời gian LED sáng cỡ ms và chu kỳ nháy      |
| Củ sạc USB 5 V dự phòng, kèm cáp USB |        1 | Cổng USB của ESP32 DevKit V1 tạo xung LED                    | Cấp nguồn riêng cho bộ tạo chớp sáng                    |
| Laptop, phần mềm nạp và Excel        |        1 | Kết nối ST-Link khi nạp và gateway khi thu dữ liệu | Nạp chương trình, xem và lưu dữ liệu bằng Excel         |

*Bảng 3.11. Nguồn sáng và dụng cụ kiểm thử.*


## 3.3. Thiết kế sơ đồ nguyên lý

### 3.3.1. Thiết kế sơ đồ nguyên lý Node

#### 3.3.1.1. Bảng nhãn tín hiệu chân vi điều khiển

| Nhãn (chân MCU) | Ý nghĩa | Giải thích tên nhãn bằng tiếng Anh | Chân U5 MAX3485 liên quan |
|---|---|---|---|
| **ADC_CURRENT (PA0)** | ADC đọc điện áp kênh dòng sau lọc. Điện áp dao động quanh 1,65 V theo dòng điện trên dây tải xuyên CT. | **ADC = Analog-to-Digital Converter:** bộ chuyển đổi tương tự sang số; **Current:** dòng điện. | —  [2] |
| **ADC_LIGHT (PA1)** | ADC đọc điện áp kênh quang sau hai tầng lọc. Điện áp tăng khi photodiode nhận xung sáng. | **ADC = Analog-to-Digital Converter:** bộ chuyển đổi tương tự sang số; **Light:** ánh sáng. | —  [2] |
| **UART_TX (PA9)** | Phát dữ liệu tới DI U5 MAX3485. | **UART = Universal Asynchronous Receiver/Transmitter:** bộ thu/phát nối tiếp không đồng bộ; **TX = Transmit:** phát dữ liệu. | **DI (Driver Input):** dữ liệu từ UART TX đưa vào U5.  [2], [7], [4] |
| **UART_RX (PA10)** | Nhận dữ liệu từ RO U5 MAX3485. | **UART = Universal Asynchronous Receiver/Transmitter:** bộ thu/phát nối tiếp không đồng bộ; **RX = Receive:** nhận dữ liệu. | **RO (Receiver Output):** dữ liệu từ U5 đưa về UART RX.  [2], [4] |
| **RS485_DIR (PB0)** | Điều khiển DE và /RE để chọn phát hoặc nhận. | **RS = Recommended Standard:** tên gọi tiêu chuẩn; **485:** số hiệu tiêu chuẩn giao tiếp điện; **DIR = Direction:** chiều truyền dữ liệu. | **DE (Driver Enable):** cho phép truyền dữ liệu khi **chân DE ở mức HIGH (logic 1)**. **/RE (Receiver Enable):** cho phép nhận dữ liệu khi **chân /RE ở mức LOW (logic 0)**.  [4] |
| **SWDIO (PA13), SWCLK (PA14)** | Dữ liệu và xung nhịp để nạp, gỡ lỗi bằng ST-Link. | **SWDIO = Serial Wire Debug Input/Output:** đường dữ liệu vào/ra của giao diện gỡ lỗi SWD; **SWCLK = Serial Wire Clock:** đường xung nhịp của giao diện này. | —  [2] |

*Bảng 3.12. Nhãn tín hiệu và chức năng các chân của STM32F103C8T6.*

#### 3.3.1.2. Thiết kế khối nguồn

![Khối nguồn PCB](hinh_chuong_3/3_02_khoi_nguon.png)

*Hình 3.2. Sơ đồ nguyên lý khối nguồn PCB.*

- **Jack nguồn J1** nhận 5 V từ adapter.

- **Tụ đầu vào C1 và C19:**
  - C1 (10 µF, tantalum) giúp giảm sụt áp khi tải tăng.
  - C19 (100 nF, X7R) lọc nhiễu cao tần.
  - Cả hai giá trị lấy theo mạch nguồn STEVAL-HILE1G4K1 của ST. [21]

- **IC ổn áp U1 (LD1117S33TR):**
  - U1 hạ 5 V xuống 3,3 V để cấp cho Node.
  - Dùng điện áp vào, điện áp ra và dòng tải đo cùng lúc để tính công suất tỏa nhiệt

    $$
    P_{\mathrm{U1}}\approx(V_{\mathrm{in}}-V_{\mathrm{out}})I_{\mathrm{out}}.
    $$

  - Công suất cho phép giảm khi môi trường nóng hơn hoặc PCB tản nhiệt kém hơn. [1, Bảng 1–2]

- **Tụ đầu ra C2 (22 µF, tantalum 6032)** đặt sát OUT để ổn định U1.
  - ST yêu cầu tối thiểu 10 µF.
  - Chọn 22 µF để tụ cấp bù được nhiều điện tích hơn khi tải tăng. [1]

- **Định mức điện áp của C1 và C2:**
  - C1 và C2 được chọn định mức 16 V để có dự phòng khi điện áp nguồn dao động.
  - Theo khuyến nghị giảm tải 50% của KYOCERA AVX, điện áp trên tụ được giữ trong mức

    $$
    0{,}5 \times 16 = 8\text{ V} > 5\text{ V}.
    $$

    [20]

- **Kích thước vỏ tụ:**
  - C19 dùng vỏ 0805 (khoảng 2,0 × 1,25 mm) để dễ đặt sát chân IN của U1, giúp đường lọc nhiễu ngắn.
  - C1 dùng vỏ 3528 (3,5 × 2,8 mm) vì có loại tantalum 10 µF/16 V phù hợp trong kích thước này. Với C2, trong dòng TAJ tham khảo ở cùng mức 22 µF/16 V, vỏ 6032 (6,0 × 3,2 mm) có ESR thấp hơn vỏ 3528, giúp giảm sụt áp tức thời khi tụ cấp bù dòng. [19]

#### 3.3.1.3. Thiết kế khối MCU

![Khối MCU PCB](hinh_chuong_3/3_03_khoi_mcu.png)

*Hình 3.3. Sơ đồ nguyên lý khối MCU PCB.*

- **Vi điều khiển U2 (STM32F103C8T6):**
  - ADC lấy mẫu điện áp kênh dòng tại PA0 và điện áp kênh quang tại PA1.
  - USART gửi dữ liệu sang MAX3485. [2], [4]
  - Mỗi mức ADC 12 bit tương ứng với bước điện áp lý tưởng

    $$
    q=V_{\mathrm{ref}}/2^{12}.
    $$

  - Lấy $V_{\mathrm{ref}}$ bằng cách đo VDDA so với GND analog. [2]

- **Tụ lọc nguồn theo khuyến nghị của ST:** [29]
  - **Nguồn số VDD.** Mỗi chân VDD có một tụ 100 nF đặt sát chân (C3, C4, C5) để cấp dòng tức thời. C9 (10 µF) dự trữ điện tích chung.
  - **Nguồn analog VDDA.** C6 (100 nF) và C10 (1 µF) lọc nhiễu trên nguồn tham chiếu ADC. [2]

- **Thạch anh Y1 và tụ tải C8, C11:**
  - **Xung nhịp:**
    - Thạch anh Y1 (YXC YSX531SL) nối giữa chân 5 (PD0_OSC_IN) và chân 6 (PD1_OSC_OUT) của U2 như trên Hình 3.3. Y1 cùng hai tụ tải và mạch dao động bên trong STM32F103C8T6 tạo nguồn xung HSE 8 MHz. HSE (High-Speed External) là nguồn xung nhịp tốc độ cao dùng linh kiện bên ngoài. [2]
    - PLL (Phase-Locked Loop, vòng khóa pha) là mạch bên trong STM32F103C8T6 dùng để nhân tần số xung đầu vào. Nếu PLL nhận trực tiếp xung HSE và đầu ra PLL được chọn làm xung hệ thống, tần số được tính theo [2], [7]:

      $$
      f_{\mathrm{sys}}=f_{\mathrm{HSE}}M_{\mathrm{PLL}}
      $$

      Trong đó:

      - $f_{\mathrm{sys}}$ là tần số xung hệ thống của STM32F103C8T6 (Hz).
      - $f_{\mathrm{HSE}}$ là tần số xung từ mạch thạch anh Y1 (Hz).
      - $M_{\mathrm{PLL}}$ là hệ số nhân đặt trong firmware.
  - **Điện dung tải:**
    - Y1 được hiệu chỉnh ở tải danh định 20 pF. Đây là điện dung tổng mà thạch anh nhìn thấy giữa hai chân.
    - Tải mà Y1 nhìn thấy là

      $$
      C_{\mathrm{L,eff}}=\dfrac{C_8C_{11}}{C_8+C_{11}}+C_S,
      $$

      với $C_S$ là điện dung ký sinh tương đương của chân STM32F103C8T6 và PCB.

    - Khi hai tụ bằng nhau, giá trị mỗi tụ được tính theo

      $$
      C_8=C_{11}=2(C_L-C_S),
      $$

      với $C_L$ là tải danh định của Y1. [30]
    - C8 và C11 hiện dùng 27 pF mỗi tụ, đóng góp 13,5 pF vào tải. Để đối chiếu tổng tải với mức 20 pF của Y1, phần $C_S$ được xác định riêng từ điện dung chân OSC_IN, OSC_OUT và điện dung ký sinh của đường mạch, pad và vùng đồng quanh Y1. [30]

- **Nút reset BT1 và tụ C7:**
  - NRST là chân reset của STM32F103C8T6, tác động ở mức thấp. Nhấn BT1 kéo NRST xuống GND để giữ U2 ở trạng thái reset.
  - Khi nhả nút, điện trở kéo lên bên trong U2 đưa NRST về mức cao để vi điều khiển khởi động lại. C7 (100 nF) lọc xung nhiễu ngắn trên NRST theo mạch khuyến nghị của ST. [2, Hình 31]

- **Điện trở khởi động R1 (10 kΩ):**
  - BOOT0 là chân chọn chế độ khởi động của STM32F103C8T6. Khi cấp nguồn hoặc reset, STM32F103C8T6 đọc mức logic tại chân này. Nếu BOOT0 ở mức 0, STM32F103C8T6 chạy chương trình trong bộ nhớ Flash.
  - BOOT1 là chức năng khởi động của chân PB2 (chân số 20 trên vỏ LQFP-48). Khi BOOT0 = 1, BOOT1 = 0 thì STM32F103C8T6 vào chế độ nạp chương trình, còn BOOT1 = 1 thì khởi động từ SRAM (bộ nhớ tạm). [2], [29, Bảng 2]
  - R1 kéo BOOT0 xuống GND để chân có mức 0 xác định và tránh chọn nhầm chế độ khởi động khi chân bị thả nổi. Giá trị 10 kΩ lấy theo mạch mẫu của ST. [29, Hình 10 và Bảng 2]

- **Đầu nối SWD H1:** Kết nối ST-Link V2 để nạp và gỡ lỗi. Đầu nối có 5 chân, bước 2,54 mm.

- **Kích thước vỏ tụ và điện trở:** R1 và các tụ C3–C11 dùng vỏ 0805 để bố trí gọn quanh U2, nhất là các tụ phải đặt sát chân nguồn và hai tụ tải gần chân dao động.

#### 3.3.1.4. Thiết kế khối dòng

![Khối dòng và BIAS](hinh_chuong_3/3_04_khoi_dong.png)

*Hình 3.4. Sơ đồ nguyên lý khối dòng và BIAS.*

- **Biến dòng CT và điện trở gánh R2:**
  - Với một lượt dây sơ cấp, CT giảm dòng theo tỷ số 1000:1. R2 (150 Ω, 1%) biến dòng thứ cấp thành điện áp xoay chiều:

    $$
    I_{\mathrm{s,rms}}=\frac{I_{\mathrm{p,rms}}}{1000},\qquad
    V_{\mathrm{R2,rms}}=I_{\mathrm{s,rms}}R_2
    $$

  - Độ nhạy danh định tại R2 tính bằng điện áp trên R2 chia cho dòng sơ cấp:

    $$
    S_V=\frac{V_{\mathrm{R2,rms}}}{I_{\mathrm{p,rms}}}
    =\frac{(I_{\mathrm{p,rms}}/1000)R_2}{I_{\mathrm{p,rms}}}
    =\frac{R_2}{1000}=0{,}15\,\mathrm{V/A}
    $$

- **Cầu chia áp R4, R5 và bộ đệm U3B:**
  - ADC đọc điện áp từ 0 đến 3,3 V so với GND. R4 và R5 (mỗi điện trở 10 kΩ) chia đôi nguồn để tạo mức nền ở giữa dải đo:

    $$
    V_{\mathrm{chia}}=V_{\mathrm{nguồn}}\frac{R_4}{R_5+R_4}
    =3{,}3\,\mathrm{V}\times\frac{10}{10+10}
    =1{,}65\,\mathrm{V}
    $$

  - U3B nhận mức 1,65 V từ cầu chia R4–R5. Đầu vào có trở kháng cao nên lấy rất ít dòng từ cầu chia, còn đầu ra BIAS_1V65 cấp dòng cho tải và giữ mức nền gần 1,65 V.
  - Mức nền này đưa tín hiệu dòng vào giữa dải đo 0–3,3 V, để ADC đọc được cả hai nửa chu kỳ khi tín hiệu nằm trong dải. [3], [13], [14]

- **Dịch mức và đệm tín hiệu bằng U3A:**
  - Đầu dưới R2 nối BIAS_1V65. Vì vậy, điện áp ở đầu trên R2 dao động quanh 1,65 V so với GND:

    $$
    v_{\mathrm{đo}}(t)=V_{\mathrm{BIAS}}+v_{\mathrm{R2}}(t)
    $$

  - Đầu vào U3A có trở kháng cao nên lấy rất ít dòng tại đầu trên R2. Đầu ra U3A bám theo điện áp này và cấp dòng cho bộ lọc trước ADC, giúp điện áp đo trên R2 ít bị ảnh hưởng khi tụ lọc và ADC lấy dòng. [2], [3], [13]
  - ADC đọc được cả hai nửa chu kỳ khi tín hiệu sau khi dịch mức nằm trong dải 0–3,3 V. [2]
  - Mạch cộng điện áp trên R2 với mức nền 1,65 V. Nếu bộ đệm và bộ lọc gần như giữ nguyên biên độ, điện áp từ −1,65 V đến +1,65 V trên R2 trở thành 0–3,3 V tại ADC.
  - Với một lượt dây qua CT, độ nhạy 0,15 V/A cho dải dòng sơ cấp tức thời từ −11 A đến +11 A. Với dòng hình sin, biên độ đỉnh 11 A tương ứng 7,78 A RMS:

    $$
    I_{\mathrm{đỉnh}}=\frac{1{,}65\,\mathrm{V}}{0{,}15\,\mathrm{V/A}}=11\,\mathrm{A},\qquad
    I_{\mathrm{RMS}}=\frac{11\,\mathrm{A}}{\sqrt{2}}\approx7{,}78\,\mathrm{A}
    $$

  - Đây là giới hạn tính theo ADC. Nếu CT bắt đầu sai tỷ số hoặc U3A cắt đỉnh sớm hơn, dải đo thực tế sẽ nhỏ hơn.

- **Bộ lọc thông thấp R3 và C12:**
  - R3 (1 kΩ) và C12 (100 nF) tạo bộ lọc thông thấp trước chân PA0. Tần số cắt được tính theo [16]:

    $$
    f_c=\frac{1}{2\pi R_3C_{12}}\approx1{,}59\,\mathrm{kHz}
    $$

  - Thành phần 50/60 Hz đi qua với mức suy giảm nhỏ, còn nhiễu cao tần bị suy giảm trước khi ADC lấy mẫu.

- **Tụ nguồn C13 (100 nF):** Đặt sát chân nguồn U3 để giảm nhiễu nguồn cục bộ. [3], [16], [18]

- **Kích thước vỏ tụ và điện trở:** R2–R5, C12 và C13 dùng vỏ 0805. Các giá trị đã chọn có trong cỡ vỏ này, giúp bố trí gọn mạch đo và đặt C13 sát chân nguồn U3.

#### 3.3.1.5. Thiết kế khối quang

![Khối quang với hai tầng RC](hinh_chuong_3/3_05_khoi_quang.png)

*Hình 3.5. Sơ đồ nguyên lý khối quang với hai tầng RC.*

- **Photodiode D1 và mạch chuyển dòng–áp U4A:**
  - D1 (BPW 34 S) có anode nối GND, cathode nối chân đảo 2 của U4A. Khi có ánh sáng, dòng quang chạy theo chiều quy ước từ cathode sang anode. Hồi tiếp giữ cathode gần 1,65 V để D1 phân cực ngược, tránh dòng dẫn thuận lấn át dòng quang cần đo. [9], [22]
  - R6 (10 kΩ) và C15 (100 pF) mắc song song từ đầu ra về chân đảo U4A, tạo thành mạng hồi tiếp của TIA. R6 chuyển dòng quang thành điện áp, còn C15 giúp ổn định hồi tiếp. [3], [8], [9]
  - **Ở tần số thấp:** Dung kháng của C15 lớn nên dòng hồi tiếp chủ yếu đi từ đầu ra U4A qua R6 đến chân đảo để bù cho dòng quang qua D1. Điện áp tại chân 1 của U4A tăng theo dòng quang:

    $$
    V_{\mathrm{out}}\approx V_{\mathrm{BIAS}}+I_{\mathrm{ph}}R_6
    $$

    Trong đó:

    - $I_{\mathrm{ph}}$ là dòng quang chạy từ cathode sang anode của D1 theo chiều quy ước (A).
    - $V_{\mathrm{out}}$ là điện áp tại chân 1 của U4A so với GND (V).
    - $V_{\mathrm{BIAS}}$ là điện áp nền tại chân không đảo của U4A (V).
    - $R_6$ là điện trở hồi tiếp (Ω).

  - **Ở tần số cao:** Dung kháng của C15 giảm, nên dòng biến thiên nhanh đi qua tụ nhiều hơn. C15 giúp giảm các thành phần cao tần ngay trong mạch TIA và giúp TIA ít bị rung hoặc tự dao động. Tần số cắt của nhánh hồi tiếp R6–C15 được tính theo [8], [9], [22]:

    $$
    f_{\mathrm{fb}}=\frac{1}{2\pi R_6C_{15}}\approx159\,\mathrm{kHz}
    $$

    Xung ánh sáng có thể rất ngắn và có sườn thay đổi nhanh. Nhánh hồi tiếp R6–C15 có tần số cắt cao để hạn chế làm chậm sườn và giảm biên độ xung ngay tại đầu ra TIA.

- **Bộ lọc hai tầng trước PA1:** Tín hiệu qua R11/C17 và R12/C18 (mỗi tầng 1 kΩ / 10 nF) để giảm nhiễu cao tần trước ADC, cho tần số cắt tổng hợp: [17], [18]

  $$
  f_c = \frac{\sqrt{(\sqrt{53}-7)/2}}{2\pi RC} \approx 5{,}96\,\mathrm{kHz}
  $$

- **Lý do khối quang dùng hai tầng lọc thông thấp, còn khối dòng dùng một tầng:**
  - **Khối quang:** Nhiễu cao tần có thể tạo đỉnh giả giống xung sáng. C17 giảm nhiễu ở nút giữa hai tầng, còn C18 lọc tiếp tại PA1. Hai tầng giúp suy giảm nhiễu cao tần mạnh hơn trước khi ADC lấy mẫu. [17], [18]
  - **Khối dòng:** Tín hiệu cần giữ chủ yếu là thành phần 50/60 Hz và các sóng hài cần quan sát. Một tầng 1 kΩ/100 nF giảm nhiễu cao tần, giữ gần nguyên thành phần 50/60 Hz và hạn chế suy giảm các sóng hài. [16], [18]

  > Xem thêm ở [Phụ lục — Bộ lọc thông thấp](phu_luc.md#phu-luc-2).

- **Kênh U4B và tụ nguồn C14 (100 nF):** U4B mắc đệm tại BIAS_1V65 (không tải) để giữ kênh ổn định; C14 đặt sát chân nguồn U4 lọc nhiễu cục bộ. [3], [13], [14]

- **Kích thước vỏ tụ và điện trở:** R6, R11, R12, C14, C15, C17 và C18 dùng vỏ 0805. Kích thước này giúp đặt R6 và C15 sát U4A để đường hồi tiếp ngắn, đồng thời bố trí gọn hai tầng RC trước PA1.

#### 3.3.1.6. Thiết kế khối truyền thông

![Khối truyền thông PCB](hinh_chuong_3/3_06_khoi_truyen_thong.png)

*Hình 3.6. Sơ đồ nguyên lý khối truyền thông PCB.*

- **Bộ thu phát U5 (MAX3485ESA+):**
  - STM32F103C8T6 giao tiếp với U5 theo giao thức UART qua hai đường TX (phát) và RX (nhận). Trên cáp RS-485 nối đến Gateway, mỗi bit được biểu diễn bằng chênh lệch điện áp giữa dây A và dây B. U5 tạo chênh lệch này khi phát và đọc chênh lệch đó để khôi phục bit khi nhận. [4], [5]
  - Node và Gateway dùng chung cặp dây A/B. Mỗi lần chỉ một bên phát, bên kia nhận. STM32F103C8T6 dùng PB0 để điều khiển hai chân DE và /RE của U5, qua đó chọn lượt phát hoặc nhận. [4], [5]
  - **Khi nhận (PB0 = 0):** U5 đọc dữ liệu trên cặp A/B và đưa qua chân RO đến chân RX của STM32F103C8T6. [4]
  - **Khi phát (PB0 = 1):** STM32F103C8T6 gửi dữ liệu từ TX vào chân DI của U5. U5 đưa dữ liệu lên cặp A/B để Gateway nhận. [4]
  - **Khi phát xong:** Cờ TC (Transmission Complete) báo UART đã gửi hết bit cuối. Lúc đó STM32F103C8T6 mới đưa PB0 về 0 để Node quay lại nhận. [7]

- **Điện trở kéo xuống R7 (10 kΩ):**
  - Lúc STM32F103C8T6 mới khởi động và PB0 chưa được cấu hình, R7 giữ chân này ở mức 0. Nhờ đó, Node chờ nhận và bộ phát của U5 tắt. [4]
  - Khi STM32F103C8T6 đưa PB0 lên mức cao để phát, dòng qua R7 tính theo điện áp đo tại PB0:

    $$
    I_{\mathrm{R7}}=\frac{V_{\mathrm{PB0,H}}}{R_7}
    $$

    Trong đó:

    - $I_{\mathrm{R7}}$ là dòng qua R7 khi Node phát (A).
    - $V_{\mathrm{PB0,H}}$ là điện áp đo tại PB0 so với GND khi PB0 ở mức cao (V).
    - $R_7$ là giá trị điện trở kéo xuống PB0 (Ω).

- **Điện trở kết thúc R9 (120 Ω, vỏ 1206):**
  - R9 mắc ngang hai dây A và B ở đầu cáp phía Node. Khi xung tới cuối cáp, chênh lệch giữa trở kháng tải và trở kháng đặc trưng của cáp làm một phần xung dội ngược. Xung dội có thể chồng lên tín hiệu đang truyền và làm bộ thu đọc sai bit. [5]
  - Trong mô hình đơn giản, nếu coi R9 là tải ở cuối cáp, tỷ lệ điện áp dội so với điện áp tới được tính theo:

    $$
    \Gamma=\frac{R_9-Z_0}{R_9+Z_0}
    $$

    Trong đó:

    - $\Gamma$ là hệ số phản xạ điện áp.
    - $R_9$ là giá trị điện trở kết thúc (Ω).
    - $Z_0$ là trở kháng đặc trưng của cáp RBTF 2P22L2, bằng 120 Ω.

    Với R9 = 120 Ω, hệ số phản xạ bằng 0 trong mô hình này. Với giá trị khác, điện áp dội đảo dấu so với điện áp tới nếu R9 nhỏ hơn 120 Ω, và cùng dấu nếu R9 lớn hơn 120 Ω. Vì vậy, chọn R9 = 120 Ω để giảm xung dội ở đầu cáp phía Node. [5]
  - Chênh áp giữa A và B tạo dòng chạy qua R9 và làm điện trở nóng lên. Từ chênh áp hiệu dụng đo ngay trên hai đầu R9, tính công suất tỏa nhiệt trung bình:

    $$
    P_{\mathrm{R9}}=\frac{V_{\mathrm{AB,rms}}^2}{R_9}
    $$

    Trong đó:

    - $P_{\mathrm{R9}}$ là công suất tỏa nhiệt trung bình của R9 (W).
    - $V_{\mathrm{AB,rms}}$ là chênh áp hiệu dụng giữa A và B tại R9 (V).
    - $R_9$ là giá trị điện trở kết thúc (Ω).

    Kết quả dùng để kiểm tra R9 có làm việc trong giới hạn công suất của linh kiện định mức 0,25 W ở nhiệt độ thực tế hay không.

- **Điện trở tạo mức chờ R8 và R10 (330 Ω):**
  - Khi cả hai đầu ngừng phát, bộ phát ở hai đầu đều nhả cặp dây A/B. Nếu thiếu mạch tạo mức chờ, chênh áp A–B có thể gần 0 V. Nhiễu lúc đó dễ làm bộ thu đổi mức và UART có thể nhận nhầm bit bắt đầu. [4], [5]
  - R8 kéo điện áp tại A về phía 3,3 V, còn R10 kéo điện áp tại B về phía 0 V. Gọi $V_A$ và $V_B$ lần lượt là điện áp tại A và B so với GND. Khi $V_A-V_B\geq0{,}2\,\mathrm{V}$, MAX3485 giữ chân RO ở mức 1 để UART chờ bản tin. [4]
  - Xét riêng mạng điện trở trên Node, điện trở kết thúc giữa A và B là R9 = 120 Ω. Khi bỏ qua dòng vào bộ thu, dòng đi theo đường 3,3 V → R8 → A → R9 → B → R10 → GND. Với các giá trị danh định, dòng chờ và chênh áp trên R9 là:

    $$
    I_{\mathrm{bias}}=\frac{V_{\mathrm{CC}}}{R_8+R_9+R_{10}}
    =\frac{3{,}3\,\mathrm{V}}{(330+120+330)\,\Omega}
    \approx4{,}23\,\mathrm{mA}
    $$

    $$
    V_{\mathrm{AB,chờ}}=I_{\mathrm{bias}}R_9
    \approx0{,}508\,\mathrm{V}
    $$

    Trong đó:

    - $I_{\mathrm{bias}}$ là dòng tạo mức chờ (A).
    - $V_{\mathrm{CC}}$ là điện áp nguồn (V).
    - $R_8$, $R_{10}$ là điện trở kéo lên và kéo xuống (Ω).
    - $R_9$ là điện trở kết thúc giữa A và B trên Node (Ω).
    - $V_{\mathrm{AB,chờ}}$ là chênh áp $V_A-V_B$ lúc chờ (V).

  - So với GND, $V_A=V_{\mathrm{CC}}-I_{\mathrm{bias}}R_8\approx1{,}904\,\mathrm{V}$ và $V_B=I_{\mathrm{bias}}R_{10}\approx1{,}396\,\mathrm{V}$. Chênh áp tính được lớn hơn ngưỡng +0,2 V. Khi nối Gateway, chênh áp chờ còn phụ thuộc vào tải và mạch phân cực ở đầu bên kia. [4], [5]

- **Tụ nguồn C16 (100 nF):** Đặt sát chân nguồn U5 để cấp bù dòng khi U5 chuyển trạng thái và giảm nhiễu cao tần trên đường 3,3 V.
- **Cầu đấu J2:** Có ba cực, bước 5 mm, dùng để nối A, B và GND của cáp RS-485.

- **Kích thước vỏ tụ và điện trở:** R7, R8, R10 và C16 dùng vỏ 0805 để bố trí gọn quanh U5. Riêng R9 mắc trực tiếp giữa A và B, chọn loại 120 Ω vỏ 1206 (khoảng 3,2 × 1,6 mm) có định mức 0,25 W để có dự phòng công suất cho điện trở kết thúc.

### 3.3.2. Thiết kế sơ đồ nguyên lý Gateway

![Sơ đồ kết nối ESP32 DevKit V1, module MAX3485 và cầu đấu Gateway](hinh_chuong_3/3_07_gateway_max3485_esp32_devkit_v1.png)

*Hình 3.7. Sơ đồ kết nối các linh kiện tại Gateway.*

Theo Hình 3.7, Gateway dùng bo ESP32 DevKit V1 và module MAX3485 để nhận dữ liệu đo qua RS-485 rồi gửi đến laptop qua USB.

- **Nguồn cấp:** Laptop cấp 5 V cho bo ESP32 DevKit V1 qua USB. Chân 3V3 của bo nối với VCC của module MAX3485. [11]
- **Cầu đấu RS-485:** Ba cực A, B và GND nối module với cáp đi đến Node. Cặp A/B mang tín hiệu vi sai, còn GND là mốc điện áp chung của hai đầu. [5]
- **Giao tiếp UART và chọn chiều:**
  - ESP32 DevKit V1 trao đổi dữ liệu với module qua UART2. GPIO21 nối với EN để chọn chiều nhận hoặc phát. [12]
  - **Khi nhận (EN = 0):** Module đọc tín hiệu trên A/B và đưa dữ liệu từ TXD đến RX2 (GPIO16) của ESP32 DevKit V1.
  - **Khi phát (EN = 1):** ESP32 DevKit V1 gửi dữ liệu từ TX2 (GPIO17) vào RXD của module. Module đưa dữ liệu lên A/B để Node nhận.
- **Kết nối laptop:** ESP32 DevKit V1 gửi dữ liệu đo qua cầu USB–UART trên bo. Laptop nhận dữ liệu qua cùng cáp USB dùng để cấp nguồn cho Gateway. [11]

## 3.4. Thiết kế PCB trên Altium Designer

### 3.4.1. Hoàn thiện sơ đồ nguyên lý và chuyển sang PCB

Sau khi hoàn thiện sơ đồ nguyên lý của năm khối Node, chọn **Project → Validate PCB Project** để Altium rà soát các kết nối và phát hiện lỗi trên sơ đồ. [31]

![Tổng quan dự án PCB_DATN và sơ đồ nguyên lý](hinh_chuong_3/3_08_du_an_anh_nguoi_dung.png)

*Hình 3.8. Tổng quan dự án và sơ đồ nguyên lý PCB Node trên Altium Designer.*

Mở bảng **Messages** để xem kết quả kiểm tra sơ đồ. Xử lý các mục **Error** trước khi cập nhật PCB. Các mục **Warning** dùng để nhắc rà soát, chẳng hạn cảnh báo linh kiện lệch lưới. Sau khi hết **Error**, có thể cập nhật PCB nếu đã đối chiếu các cảnh báo còn lại và xác nhận các kết nối vẫn đúng theo thiết kế. [31]

![Bảng Messages sau khi kiểm tra sơ đồ nguyên lý Node](hinh_chuong_3/3_09_messages_kiem_tra_so_do.png)

*Hình 3.9. Bảng Messages sau khi kiểm tra sơ đồ nguyên lý Node.*

Sau khi kiểm tra bảng **Messages**, chọn **Design → Update PCB Document**. Kiểm tra danh sách thay đổi bằng **Validate Changes**, rồi chọn **Execute Changes** để chuyển linh kiện và kết nối sang PCB. Tiếp theo, bố trí linh kiện và đi dây trên bo. [32]


### 3.4.2. Thiết lập luật thiết kế

Sau khi chuyển linh kiện và kết nối sang PCB Node, thiết lập các luật trong bảng **PCB Rules and Constraints Editor** để kiểm soát việc đi dây và kiểm tra các kích thước liên quan đến gia công. Các giá trị được chọn theo khả năng gia công PCB hai lớp, đồng 1 oz của JLCPCB và không gian đi dây thực tế trên bo. [Thông số gia công JLCPCB](https://jlcpcb.com/capabilities/Capabilities).

- **Khoảng cách giữa các đường đồng (Clearance):** Chọn 0,254 mm (10 mil) làm khoảng hở chung giữa các đối tượng đồng khác mạng. Với đường mạch trên PCB hai lớp, đồng 1 oz, JLCPCB công bố khoảng hở tối thiểu 0,10 mm. Chọn 0,254 mm để chừa khoảng dự phòng cho sai lệch khi gia công, giúp giảm nguy cơ hai đường đồng khác mạng bị chạm nhau.

![Luật Clearance](hinh_chuong_3/3_10_rule_clearance.png)

*Hình 3.10. Khoảng cách giữa các đường đồng.*

- **Độ rộng đường mạch chung (Width_1):** Chọn 0,254 mm (10 mil) làm độ rộng đường mạch thông thường trên cả hai lớp. Ở các vùng có đủ chỗ đi dây, mức này giữ đường đồng rộng hơn giới hạn gia công 0,10 mm và dễ áp dụng đồng nhất trên bo.

![Luật Width_1](hinh_chuong_3/3_11_rule_width.png)

*Hình 3.11. Độ rộng đường mạch trên hai lớp đồng.*

- **Độ rộng đường mạch gần U2 (With_U2_ESCAPE):** U2 dùng vỏ LQFP-48 với bước chân 0,50 mm (khoảng cách từ tâm chân này đến tâm chân kế bên). Khi nhiều đường mạch tỏa ra từ các pad sát nhau, thu độ rộng từ 0,254 mm (10 mil) xuống tối thiểu 0,127 mm (5 mil) giúp mỗi đoạn dây chiếm ít hơn 0,127 mm bề ngang, tạo thêm chỗ để giữ khoảng hở với đường đồng bên cạnh. Mức 0,127 mm vẫn cao hơn giới hạn gia công 0,10 mm. Luật này chỉ áp dụng trong vùng U2_ESCAPE trên lớp đồng trên, với độ rộng ưu tiên vẫn là 0,254 mm. [2]

![Luật With_U2_ESCAPE](hinh_chuong_3/3_12_rule_u2_escape.png)

*Hình 3.12. Độ rộng đường mạch trong vùng U2_ESCAPE.*

- **Kích thước via (RoutingVias):** Trên PCB, via có đường kính ngoài 0,60 mm và đường kính lỗ 0,30 mm. Hai đường kính chênh nhau 0,30 mm, lớn hơn mức chênh 0,15 mm mà JLCPCB khuyến nghị. Phần đồng bao quanh lỗ giúp duy trì kết nối giữa hai lớp nếu mũi khoan lệch nhẹ.

![Luật RoutingVias](hinh_chuong_3/3_13_rule_via.png)

*Hình 3.13. Đường kính ngoài và đường kính lỗ via.*

- **Bề rộng dải chống hàn (Minimum Solder Mask Sliver):** Đặt dải chống hàn giữa hai cửa mở tối thiểu 0,10 mm theo mức JLCPCB công bố cho lớp chống hàn trên PCB đồng 1 oz, màu xanh lá. Dải này ngăn cách các pad liền kề và giúp hạn chế cầu thiếc khi hàn.

![Luật Minimum Solder Mask Sliver](hinh_chuong_3/3_14_rule_mask_sliver.png)

*Hình 3.14. Bề rộng dải chống hàn giữa hai cửa mở.*

- **Khoảng cách từ lớp in chữ đến pad (Silk To Solder Mask Clearance):** Chọn 0,254 mm (10 mil) từ lớp in chữ đến phần đồng lộ của pad, cao hơn mức tối thiểu 0,15 mm của JLCPCB. Khoảng hở bổ sung giúp chữ và ký hiệu cách vùng cần hàn.

![Luật Silk To Solder Mask Clearance](hinh_chuong_3/3_15_rule_silkscreen.png)

*Hình 3.15. Khoảng cách từ lớp in chữ đến phần đồng lộ của pad.*

### 3.4.3. Bố trí, đi dây và đổ đồng

Sau khi bố trí linh kiện và đi dây, đổ đồng trên hai lớp của PCB Node. Trong Altium Designer, vùng đổ đồng lớp trên (màu đỏ) nối với nguồn 3V3, còn vùng đổ đồng lớp dưới (màu xanh dương) nối với GND. Hai hình tiếp theo là mô hình 3D nhìn từ mặt trên và mặt dưới của bo.

![Lớp đồng trên PCB Node](hinh_chuong_3/3_16_pcb_node_top_copper.png)

*Hình 3.16. Lớp đồng trên của PCB Node sau khi đổ đồng.*

![Lớp đồng dưới PCB Node](hinh_chuong_3/3_17_pcb_node_bottom_copper.png)

*Hình 3.17. Lớp đồng dưới của PCB Node sau khi đổ đồng.*

![Mặt trên mô hình 3D PCB Node](hinh_chuong_3/3_18_pcb_node_top_3d.png)

*Hình 3.18. Mặt trên mô hình 3D của PCB Node trong Altium Designer.*

![Mặt dưới mô hình 3D PCB Node](hinh_chuong_3/3_19_pcb_node_bottom_3d.png)

*Hình 3.19. Mặt dưới mô hình 3D của PCB Node trong Altium Designer.*

### 3.4.4. Xuất tệp Gerber, NC Drill và đặt gia công PCB tại JLCPCB

Từ PCB hoàn chỉnh, xuất Gerber để mô tả các lớp mạch và đường bao bo. Tiếp theo, xuất NC Drill để cung cấp vị trí và kích thước các lỗ khoan.

![Bộ tệp Gerber và NC Drill của PCB Node](hinh_chuong_3/3_20_pcb_node_gerber_nc_drill.png)

*Hình 3.20. Bộ tệp Gerber và NC Drill của PCB Node.*

- **Gerber:** Top Layer và Bottom Layer mô tả hai lớp đồng. Top Solder Mask và Bottom Solder Mask xác định các vùng chừa đồng để hàn. Top Overlay chứa chữ và ký hiệu mặt trên. Mechanical Layer 2 chứa đường bao dùng để cắt PCB.
- **NC Drill:** RoundHoles-NonPlated chứa lỗ tròn không mạ, chẳng hạn lỗ bắt vít. RoundHoles-Plated chứa lỗ tròn có mạ, gồm các via và lỗ chân linh kiện tương ứng. SlotHoles-Plated chứa lỗ rãnh có mạ, chẳng hạn các lỗ chân giắc nguồn.

Sau khi xuất Gerber và NC Drill, tải bộ tệp lên JLCPCB và chọn thông số gia công. 

![Giao diện chọn thông số gia công PCB trên JLCPCB](hinh_chuong_3/3_21_dat_pcb_node_jlcpcb.png)

*Hình 3.21. Giao diện cấu hình gia công PCB trên JLCPCB.*

- **Vật liệu và kích thước:** Chọn FR-4 TG135, hai lớp, dày 1,6 mm, đồng ngoài 1 oz. Kích thước bo nhận diện từ Gerber là 71,63 × 48,19 mm.
- **Số lượng và cách giao:** Chọn 5 bo cùng một thiết kế, giao từng bo rời (Single PCB). Nhóm sản phẩm là Industrial/Consumer electronics.
- **Hoàn thiện bề mặt:** Lớp chống hàn màu xanh lá, chữ in màu trắng và bề mặt pad phủ OSP để bảo vệ phần đồng lộ trước khi hàn.
- **Via và đường bao:** Chọn phủ chống hàn lên via (Tented) và nhóm lỗ via tối thiểu 0,30 mm, phù hợp với kích thước lỗ via đã thiết kế. Dung sai đường bao chọn mức thường ±0,2 mm.
- **Kiểm tra và lắp ráp:** Chọn Flying Probe Fully Test để kiểm tra hở mạch và chập mạch trên PCB trần. Đơn đặt hàng gồm bo trần, phần hàn linh kiện được thực hiện sau khi nhận bo.

## 3.5. Kết quả gia công và lắp ráp PCB

### 3.5.1. PCB trần nhận từ JLCPCB

Bo nhận từ JLCPCB là PCB trần trước khi gắn linh kiện. Hai ảnh ghi lại mặt trên và mặt dưới của bo sau gia công.

![Mặt trên PCB trần nhận từ JLCPCB](hinh_chuong_3/3_22_pcb_node_bare_top.png)

*Hình 3.22. Mặt trên PCB trần nhận từ JLCPCB.*

![Mặt dưới PCB trần nhận từ JLCPCB](hinh_chuong_3/3_23_pcb_node_bare_bottom.png)

*Hình 3.23. Mặt dưới PCB trần nhận từ JLCPCB.*

### 3.5.2. Bo mạch sau khi hàn lắp

Các ảnh dưới đây ghi lại bo Node và Gateway sau khi hàn lắp linh kiện. Ảnh mặt trên cho thấy vị trí linh kiện và đầu nối, còn ảnh mặt dưới cho thấy các mối hàn xuyên lỗ.

<!-- Chèn ảnh mặt trên bo Node sau khi hàn lắp. -->

<!-- Chèn ảnh mặt dưới bo Node sau khi hàn lắp. -->

Gateway gồm bo ESP32 DevKit V1, module MAX3485 và cầu đấu ba cực, được hàn lên bo mạch đục lỗ. Cách lắp này tận dụng các bo có sẵn, tiết kiệm chi phí gia công một PCB riêng cho Gateway.

<!-- Chèn ảnh mặt trên bo Gateway sau khi hàn lắp. -->

<!-- Chèn ảnh mặt dưới bo Gateway sau khi hàn lắp. -->

### 3.5.3. Kế hoạch kiểm thử phần cứng

Sau khi hoàn thiện hàn lắp bo mạch mẫu, quá trình kiểm thử và xác thực phần cứng được triển khai theo 4 cấp độ từ dưới lên:

1. **Kiểm thử cấp mạch/linh kiện (Unit Testing):** Kiểm tra nguội (đo thông mạch, kiểm tra ngắn mạch giữa +5V, 3V3 và GND) và kiểm tra nóng (*Power-up test* đo điện áp 3,3 V tại U1 trước khi nạp chương trình).
2. **Kiểm thử tích hợp khối (Integration Testing):** Kiểm tra BIAS_1V65 ở mức 1,65 V, tín hiệu dòng tại PA0 nằm trong dải ADC và điện áp quang tại PA1 tăng rồi giảm theo xung sáng. Khi bus RS-485 rảnh, kiểm tra chênh áp A–B đạt ít nhất +0,2 V.
3. **Kiểm thử hệ thống (System Testing):** Nạp firmware cho STM32F103C8T6 và ESP32 DevKit V1, kết nối hoàn chỉnh Node–Gateway–Laptop để kiểm tra khả năng thu thập dữ liệu và truyền nhận liên tục.
4. **Kiểm định và hiệu chuẩn (Acceptance):** Hiệu chuẩn ngưỡng dòng–quang trong điều kiện phòng thí nghiệm. Giai đoạn sau dự kiến đối chiếu bố trí linh kiện, bề rộng và khoảng cách đường đồng với tiêu chuẩn thiết kế mạch in của IPC. Đánh giá tương thích điện từ (EMC) bằng cách đo nhiễu điện từ (EMI) do bo phát ra và kiểm tra bo có hoạt động đúng khi chịu nhiễu từ bên ngoài hay không. Nếu thương mại hóa, xem xét điều kiện gắn dấu CE tại EU và quy định của Ủy ban Truyền thông Liên bang Hoa Kỳ (FCC).

Quy trình đo kiểm, số liệu thực nghiệm và đánh giá kết quả trong điều kiện phòng thí nghiệm được trình bày chi tiết ở **Chương 5**. Các hạng mục kiểm định theo chuẩn IPC, EMI/EMC, CE và FCC được định hướng cho giai đoạn phát triển tiếp theo, chưa triển khai trong phạm vi đồ án.

## 3.6. Kết luận chương 3

Chương 3 đã hoàn thành việc tính toán sơ đồ nguyên lý, thiết kế mạch in hai lớp trên Altium Designer và gia công, hàn lắp hoàn chỉnh hai bo mạch Node và Gateway. Đánh giá mức độ đáp ứng yêu cầu thiết kế:

- **Phần đạt:** Phần cứng đáp ứng đầy đủ các khối chức năng đề ra, gồm khối nguồn hạ áp 5 V xuống 3,3 V ổn định, khối xử lý STM32F103C8T6 thu nhận đồng thời hai kênh dòng–quang và khối truyền thông RS-485 kết nối về Gateway ESP32 DevKit V1. Hai bo mạch đã vượt qua kiểm tra lỗi thiết kế cơ bản (DRC) và được hàn lắp hoàn chỉnh, sẵn sàng cho giai đoạn lập trình và đo kiểm.
- **Phần chưa đạt và hướng khắc phục:**
  - *Nguyên nhân:* Giá trị một số linh kiện thụ động ở khâu đo ($R_2 = 150\,\Omega$, $R_6 = 10\,\mathrm{k\Omega}$, $C_{15} = 100\text{ pF}$, lọc RC $1\,\mathrm{k\Omega}/10\text{ nF}$) hiện mới dựa trên tính toán lý thuyết, chưa có số liệu đối chiếu từ dạng xung chớp hồ quang thực tế. Bên cạnh đó, do hạn chế về điều kiện gia công nhiều phiên bản PCB để thử nghiệm đối chứng và chưa đánh giá chuyên sâu theo tiêu chuẩn IPC cũng như EMI/EMC, nên mức độ tối ưu của việc chọn linh kiện, bố trí và đi dây đối với tín hiệu xung nhanh ở phiên bản đầu tiên vẫn chưa được kiểm chứng đầy đủ.
  - *Hướng khắc phục:* Do không có điều kiện gia công lại mạch in trong phạm vi đồ án, hệ thống khắc phục trên phần cứng hiện tại bằng cách hiệu chỉnh linh hoạt độ nhạy và ngưỡng phát hiện thông qua thuật toán xử lý số ở **Chương 4**, đồng thời kiểm chứng đáp ứng thực tế của mạch ở **Chương 5**. Việc đo dạng sóng xung hồ quang bằng máy hiện sóng để tối ưu lại linh kiện khâu đo và rà soát bố trí, đi dây theo chuẩn IPC, EMI/EMC được ghi nhận làm hướng phát triển mở rộng sau đồ án.

## Tài liệu tham khảo Chương 3

[1] STMicroelectronics, [LD1117](https://www.st.com/resource/en/datasheet/ld1117.pdf): sơ đồ chân SOT-223, tụ đầu ra và điều kiện nguồn.

[2] STMicroelectronics, [STM32F103x8/xB — DS5319](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf): pin LQFP-48, nguồn, ADC, clock, boot và reset.

[3] Microchip, [MCP6001/1R/1U/2/4](https://ww1.microchip.com/downloads/aemDocuments/documents/MSLD/ProductDocuments/DataSheets/MCP6001-1R-1U-2-4-1-MHz-Low-Power-Op-Amp-DS20001733L.pdf): MCP6002 SOIC-8 và nguồn op-amp.

[4] Analog Devices, [MAX3483–MAX3491](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX3483-MAX3491.pdf): MAX3485, chân DI/RO/DE và /RE, nguồn và chế độ bán song công.

[5] Texas Instruments, [The RS-485 Design Guide — SLLA272D](https://www.ti.com/lit/an/slla272d/slla272d.pdf): cáp, termination, bias và GND tham chiếu.

[6] Abracon, [ABM3B](https://abracon.com/Resonators/abm3b.pdf): mã Y1, điện dung tải và package thạch anh.

[7] STMicroelectronics, [RM0008](https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-advanced-arm-based-32-bit-mcus-stmicroelectronics.pdf): USART, cờ TC và cấu hình clock.

[8] Luis Orozco, Analog Devices, [Optimizing Precision Photodiode Sensor Circuit Design](https://www.analog.com/en/resources/technical-articles/optimizing-precision-photodiode-sensor-circuit-design.html), mục “AC Considerations”, 2014.

[9] Hamamatsu Photonics, [Si photodiodes — Technical note](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/si_pd_kspd9001e.pdf), mục 1-1 “Structure”, 2-6 “Response speed” và 3-1 “Connection to an op amp”. Cấu tạo photodiode, điện dung tiếp giáp và ảnh hưởng đến đáp ứng mạch.

[11] ICShop, [ESP32 DevKit V1 — phiên bản USB Type-C](https://www.icshop.com.tw/products/368030501852), ảnh bo và sơ đồ chân tham chiếu.

[12] Espressif Systems, [ESP-IDF v5.5 — Universal Asynchronous Receiver/Transmitter (UART), ESP32](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/uart.html), mục “Introduction”, “Set Communication Parameters” và “Set Communication Pins”. Căn cứ ba bộ UART, cấu hình baud/data/parity/stop và định tuyến chân bằng uart_set_pin(). GPIO17/GPIO16, việc dành UART0 cho đường laptop và lịch hỏi–đáp là cấu hình của dự án.

[13] Analog Devices, [MT-032: Ideal Voltage Feedback (VFB) Op Amp](https://www.analog.com/media/en/training-seminars/tutorials/MT-032.pdf), mục “Ideal Voltage Feedback Model” và “Basic Operation”, trang 1–2. Cơ sở trở kháng đầu vào lý tưởng, khuếch đại chênh lệch và hồi tiếp âm. Công thức bộ đệm A/(1+A) trong phần 2 được suy ra từ mô hình này; giả thiết hai đầu vào gần bằng nhau cần mạch hoạt động tuyến tính và ổn định.

[14] Charles Kitchin, Analog Devices, [AN-581: Biasing and Decoupling Op Amps in Single Supply Applications](https://www.analog.com/en/resources/app-notes/an-581.html), mục “Common Problems with Resistor Biasing” và “Decoupling the Biasing Network from the Supply”. Cơ sở đặt nền giữa nguồn bằng cầu chia áp và ảnh hưởng biến động nguồn. R4/R5 = 10 kΩ, điện áp nền 1,65 V và ví dụ dịch mức trong phần 2 là phép tính theo cấu hình dự án, không phải giá trị bắt buộc do tài liệu hãng quy định.

[15] Fluke, [How to Test Diodes with a Digital Multimeter](https://www.fluke.com/en-au/learn/blog/digital-multimeters/how-to-test-diodes), phần thao tác diode test và “Diode test analysis”. Căn cứ chiều đặt que đo, sụt áp thuận khoảng 0,5–0,8 V đối với diode silicon thông dụng và hiển thị OL khi phân cực ngược. Khoảng này chỉ hỗ trợ nhận diện chiều diode, không phải ngưỡng kiểm định riêng của BPW34; ký hiệu quá thang và tiếng bíp phụ thuộc đồng hồ.

[16] Analog Devices, [A Beginner’s Guide to Filter Topologies](https://www.analog.com/en/resources/technical-articles/a-beginners-guide-to-filter-topologies.html), phần bộ lọc thông thấp RC thụ động một cực. Cơ sở tần số cắt 1/(2πRC), suy giảm cao tần và ảnh hưởng trở kháng tải. Các giá trị 1,59 kHz, 159 kHz và tỷ lệ biên độ ở phần 2 là kết quả tính theo mô hình, không phải thông số đo được của mạch đang lắp.

[17] Analog Devices University Program, [Activity: Cascaded RC Low Pass Filters — ADALM2000](https://wiki.analog.com/university/labs/cascaded_rc_adalm2000), mục “Objective”, “Background” và sơ đồ hai tầng RC. Căn cứ ảnh hưởng tải giữa các tầng RC nối trực tiếp; nguồn này không xác nhận phép nhân hai hàm truyền RC không tải cho cấu hình không có bộ đệm giữa hai tầng.

[18] David M. Alter, Texas Instruments, [Using PWM Output as a Digital-to-Analog Converter on a TMS320F280x Digital Signal Controller](https://www.ti.com/lit/an/spraa88a/spraa88a.pdf), SPRAA88A, tháng 9/2008; mục 4.1–4.2, trang 8–10, công thức (7)–(11), Hình 5–6; mục 5, trang 12, Hình 8–9. Cơ sở chính thức về hàm truyền, băng thông −3 dB, tải giữa các tầng RC và đáp ứng biên độ/pha. Các giá trị 1,59 kHz, 5,96 kHz và tỷ lệ giữ biên độ trong nội dung là kết quả tính khi thay R/C của mạch vào công thức, không phải số đo thực nghiệm do TI công bố.

[19] KYOCERA AVX, [TAJ Series — Standard and Low Profile Tantalum Capacitors](https://datasheets.kyocera-avx.com/TAJ.pdf), bảng “Standard Case Dimensions”, “Standard Tantalums Capacitance and Rated Voltage Range” và “Ratings & Part Number Reference”, nhóm 16 V. Căn cứ kích thước vỏ, tổ hợp điện dung–điện áp và so sánh ESR, dòng gợn của TAJB226…016… với TAJC226…016…; dùng làm căn cứ lựa chọn, không xác nhận mã hãng của tụ thực tế.

[20] KYOCERA AVX, [Voltage Derating Rules for Solid Tantalum and Niobium Capacitors](https://www.kyocera-avx.com/news/voltage-derating-rules-for-solid-tantalum-and-niobium-capacitors/) và [Technical Summary and Application Guidelines](https://www.kyocera-avx.com/docs/techinfo/TechSumAppGuide.pdf), mục 1.2.1 và phần 3 về giảm tải điện áp. Cơ sở hướng dẫn giảm tải 50% cho tụ tantalum rắn thông dụng và tính điện áp làm việc gồm DC cộng đỉnh gợn nguồn.

[21] STMicroelectronics, [STEVAL-HILE1G4K1 — Schematic diagrams](https://www.st.com/resource/en/schematic_pack/steval-hile1g4k1-schematic.pdf), trang 6/8, khối nguồn U13 LD1117S33TR: tụ C137 10 µF trên đầu vào +5V. Mạch tham khảo còn có C138 100 nF song song tại đầu vào; nguồn này làm căn cứ chọn giá trị tụ dự trữ 10 µF, không đồng nghĩa toàn bộ mạch nguồn node giống mạch tham khảo.

[22] Vishay Semiconductors, [BPW34, BPW34S — Silicon PIN Photodiode](https://www.vishay.com/docs/81521/bpw34.pdf). Loại photodiode và thông số điện dung của BPW34.

[23] R. Šponar và cộng sự, KYOCERA AVX, [DC/DC Converter Output Capacitor Benchmark](https://www.kyocera-avx.com/docs/techinfo/Tantalum-NiobiumCapacitors/DC-DCConverterCapBenchmark.pdf), phần “Capacitance stability vs. DC bias voltage and temperature”, Hình 17 và phần kết luận. Cơ sở so sánh độ ổn định điện dung theo điện áp DC giữa các công nghệ tụ và kích thước tụ tantalum SMD với tụ hóa nhôm dạng chân cắm; không phải kết quả đo C1 của node.

[24] Nichicon, [General Descriptions of Aluminum Electrolytic Capacitors — Technical Notes CAT.8101H](https://www.nichicon.co.jp/english/products/pdf/aluminum.pdf), phần cấu tạo, đặc tính nhiệt độ và tuổi thọ; Rubycon, [What are the failure modes of aluminum electrolytic capacitors?](https://www.rubycon.co.jp/en/faq/detail/aluminum-05/). Căn cứ điện phân lỏng, suy giảm điện dung và tăng điện trở khi mất điện phân; kiểu lắp chân cắm/SMD không đồng nghĩa với loại điện phân.

[25] Nippon Chemi-Con, [About voltage degrading](https://www.chemi-con.co.jp/en/faq/detail.php?id=VoltageDerating). Căn cứ tụ hóa nhôm không giảm điện dung theo điện áp DC như MLCC và ảnh hưởng của nhiệt đến hao hụt điện phân.

[26] TDK, [Capacitors Selection Guide](https://product.tdk.com/en/products/selectionguide/capacitor.html), bảng “Comparison of features in main capacitors” và bản PDF kèm theo. Cơ sở so sánh độ ổn định và mức độ nhỏ gọn của các công nghệ tụ.

[27] Toshiba, [Circuit configuration of a series regulator](https://toshiba.semicon-storage.com/eu/semiconductor/knowledge/e-learning/basics-of-low-dropout-ldo-regulators/chap1/chap1-8.html). Cơ sở chức năng nguồn chuẩn, cầu chia hồi tiếp, bộ khuếch đại sai lệch và transistor nối tiếp; loại transistor NPN của LD1117 được xác định riêng từ [1].

[28] Jerome Patoux, Analog Devices, [Ask The Applications Engineer—37: Low-Dropout Regulators](https://www.analog.com/en/resources/analog-dialogue/articles/low-dropout-regulators.html), phần nguyên lý ổn áp nối tiếp, dropout và ổn định động. Cơ sở giải thích hồi tiếp âm, đáp ứng khi tải thay đổi và vai trò tụ đầu ra; không dùng thông số dropout của IC khác thay cho LD1117.

[29] STMicroelectronics, [AN2586 — Getting started with STM32F10xxx hardware development, Rev 8](https://www.st.com/resource/en/application_note/an2586-getting-started-with-stm32f10xxx-hardware-development-stmicroelectronics.pdf), mục 2.2, trang 8 và mục 5.4, trang 21. Căn cứ tụ 100 nF tại mỗi chân VDD, tụ dự trữ nguồn số tối thiểu 4,7 µF/điển hình 10 µF và cặp tụ 100 nF + 1 µF cho VDDA.

[30] STMicroelectronics, [AN2867 — Guidelines for oscillator design on STM8AF/AL/S and STM32 MCUs/MPUs, Rev 25](https://www.st.com/resource/en/application_note/an2867-oscillator-design-guide-for-stm8afals-stm32-mcus-and-mpus-stmicroelectronics.pdf), mục 3.1 và 3.3. Cơ sở mạch dao động Pierce, chức năng tụ tải và ý nghĩa điện dung tải do nhà sản xuất thạch anh quy định.

[31] Altium, [Validating Your Design Project](https://www.altium.com/documentation/altium-designer/schematic/design-validation), lệnh kiểm tra dự án và bảng Messages.

[32] Altium, [Managing Design Changes between the Schematic & PCB](https://www.altium.com/documentation/altium-designer/sch-pcb), chuyển thiết kế từ sơ đồ sang PCB qua Engineering Change Order.
