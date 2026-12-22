# 3.1. Yêu cầu và sơ đồ khối phần cứng

Từ cơ sở lý thuyết và mô hình hệ thống Node–Gateway đã trình bày ở Chương 2, Chương 3 đi vào thiết kế chi tiết phần cứng cho các khối chức năng trên Node và Gateway, đồng thời xác định yêu cầu cùng điểm đo kiểm trên từng khâu tín hiệu.

## 3.1.1. Yêu cầu thiết kế và kế hoạch đánh giá

Bảng 3.1 trình bày yêu cầu thiết kế của từng khối trên Node và phép đo tương ứng để kiểm tra các yêu cầu đó.

*Bảng 3.1. Đầu vào, đầu ra, yêu cầu thiết kế phần cứng và phương thức đo kiểm các khối của Node.*

| Khối chức năng    | Đầu vào                                | Đầu ra                                               | Chức năng và yêu cầu thiết kế                                                                                 | Phương thức đo kiểm                                                                                                                                                                                   | Mục đích                                                                                                        |
| ----------------- | -------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Khối nguồn        | 5 V DC từ adapter                      | 3,3 V DC ±1%                                         | Hạ áp và lọc nguồn cho Node.                                                                                  | Dùng VOM đo điện áp đầu ra khối nguồn khi không tải và có tải; dùng máy hiện sóng đo độ gợn nguồn.                                                                                                    | Xác nhận nguồn 3,3 V ổn định và ít nhiễu để cấp cho vi điều khiển, cảm biến.                                    |
| Khối dòng         | Dòng sơ cấp qua CT                     | Điện áp kênh dòng dao động quanh 1,65 V, đưa vào ADC | CT có tỷ số 1000:1. Điện trở gánh chuyển dòng thứ cấp thành điện áp. Mạch dịch mức và lọc tín hiệu trước ADC. | Cấp dòng tải mẫu qua biến dòng; dùng máy hiện sóng đo điện áp trên điện trở gánh và tại đầu ra khối đo dòng.                                                                                          | Kiểm tra tỷ lệ chuyển dòng–áp, mức nền 1,65 V và dạng sóng không bị cắt đỉnh.                                   |
| Khối quang        | Xung ánh sáng chiếu vào cảm biến quang | Điện áp kênh quang sau lọc (1,65–3,3 V), đưa vào ADC | Chuyển dòng quang thành điện áp và lọc tín hiệu để phát hiện xung sáng hồ quang.                              | Chiếu xung sáng mẫu vào cảm biến quang; dùng máy hiện sóng đo điện áp trước và sau mạch lọc.                                                                                                          | Xác nhận mạch phản ứng nhanh với xung sáng và tự trở về mức nền khi tắt sáng.                                   |
| Khối MCU          | Điện áp kênh dòng và kênh quang        | Dữ liệu số qua USART                                 | Lấy mẫu ADC 12 bit, xử lý và đóng gói dữ liệu.                                                                | Dùng VOM đo điện áp tại hai chân đầu vào ADC rồi so sánh với mã số đọc được qua mạch nạp gỡ lỗi ST-Link (ví dụ 1,65 V tương ứng mã ADC khoảng 2048); kiểm tra giá trị dòng, quang trong bản tin UART. | Kiểm tra độ chính xác số hóa ADC và việc đóng gói đúng giá trị dòng, quang.                                     |
| Khối truyền thông | UART 3,3 V từ STM32F103C8T6            | Tín hiệu vi sai A/B                                  | Truyền nhận bán song công qua RS-485 với Gateway ESP32 DevKit V1.                                             | Đặt cả Node và Gateway ở chế độ nhận (ngừng phát), dùng VOM thang DC đo áp chờ giữa hai dây RS-485 ($\ge +0{,}2\text{ V}$); gửi gói tin mẫu từ Node qua Gateway lên máy tính.                         | Giữ đường truyền ở mức logic 1 ổn định khi rảnh (tránh nhiễu sinh dữ liệu rác) và xác nhận truyền đúng bản tin. |

**Kế hoạch đánh giá theo yêu cầu**

Mẫu thử được đánh giá theo các yêu cầu về nguồn cấp, thu tín hiệu dòng điện và ánh sáng, và truyền dữ liệu trong điều kiện phòng thí nghiệm. Ở giai đoạn phát triển tiếp theo, dự kiến rà soát thiết kế PCB theo IPC, thử phát xạ và khả năng chịu nhiễu điện từ, rồi xác định yêu cầu CE hoặc FCC nếu thương mại hóa. Các hạng mục này chưa được thực hiện trong đồ án.

## 3.1.2. Sơ đồ khối và kịch bản kiểm thử hệ thống

Dựa trên mô hình Node–Gateway đã nêu ở Chương 2, Hình 3.1 thể hiện cụ thể các khối chức năng và đường kết nối phần cứng giữa Node, Gateway và laptop.

![Sơ đồ khối hệ thống Node–Gateway](hinh_chuong_3/3_01_so_do_khoi_node_gateway_devkit_v1.png)

*Hình 3.1. Sơ đồ khối hệ thống Node–Gateway.*

Trong sơ đồ, các đường màu nâu biểu diễn đường cấp nguồn. Các đường màu xanh nét liền biểu diễn đường tín hiệu đo và giao tiếp. Các đường nét đứt biểu diễn kết nối dùng để nạp chương trình và gỡ lỗi.

- **Nguồn cấp:** Adapter cấp 5 V cho Node, bộ ổn áp tạo nguồn 3,3 V. Laptop cấp 5 V qua USB cho ESP32 DevKit V1 và ST-Link V2. ESP32 DevKit V1 cấp 3,3 V cho module RS-485 của Gateway.
- **Đường tín hiệu:** Tín hiệu đo dòng và ánh sáng đi vào hai kênh ADC của STM32F103C8T6. UART nối vi điều khiển với bộ thu phát RS-485, còn cặp dây A/B nối Node với Gateway.
- **Nạp chương trình:** ST-Link V2 kết nối với STM32F103C8T6 qua SWD. SWD (Serial Wire Debug) là giao diện dùng để nạp chương trình và gỡ lỗi. SWDIO truyền dữ liệu hai chiều, SWCLK mang xung nhịp từ ST-Link và GND là mốc điện áp chung. Có thể dùng dây jumper để nối các chân tương ứng giữa ST-Link V2 và đầu nối SWD trên Node.

Khi hệ thống hoạt động, STM32F103C8T6 số hóa tín hiệu từ các khối đo rồi gửi dữ liệu qua Gateway đến máy tính. Bảng 3.2 mô tả cách tín hiệu được truyền trên từng chặng.

*Bảng 3.2. Dạng tín hiệu, chuẩn giao tiếp và chế độ truyền trong hệ thống Node–Gateway.*

| Chặng                               | Tên        | Bản chất và vai trò trong hệ thống                                                                                                                                                                                    | Chế độ truyền                                                                                                                                                                            |
| ----------------------------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Khối đo → STM32F103C8T6                     | **Analog** | **Dạng tín hiệu tương tự.** Hai điện áp từ khối đo dòng và khối đo quang đi vào hai kênh ADC của STM32F103C8T6. ADC lấy mẫu và chuyển mỗi mức điện áp thành giá trị số để STM32F103C8T6 xử lý.                                             | **Đơn công (một chiều).** Tín hiệu đo đi từ các khối đo vào ADC của STM32F103C8T6.                                                                                                                          |
| STM32F103C8T6 ↔ IC MAX3485 trong Node  | **UART**   | **Nối chân TX/RX mức 3,3 V.** Chân TX của STM32F103C8T6 đưa dữ liệu vào bộ phát MAX3485; chân RX nhận dữ liệu từ bộ thu (lý thuyết UART ở mục 2.2.2.6). | **Toàn song công.** TX và RX tách riêng; vi điều khiển điều khiển MAX3485 đổi lượt phát/thu trên bus A/B. |
| Node ↔ Gateway                      | **RS-485** | **Nối cặp dây vi sai A/B và GND.** IC MAX3485 ở Node và module RS-485 ở Gateway truyền nhận bản tin trên đường cáp chung (nguyên lý RS-485 ở mục 2.2.2). | **Bán song công.** Hai đầu dùng chung cặp A/B nên mỗi thời điểm chỉ một đầu phát. |
| Module RS-485 ↔ ESP32 DevKit V1 trong Gateway | **UART**   | **Nối chéo TX/RX mức 3,3 V.** Hai bên dùng cùng tốc độ và định dạng khung để trao đổi byte nối tiếp. | **Toàn song công.** TX và RX tách riêng; ESP32 DevKit V1 điều khiển module đổi lượt phát/thu trên bus RS-485. |
| Gateway → laptop                    | **USB**    | **Chuẩn giao tiếp số quy định cả tín hiệu điện và giao thức truyền dữ liệu.** Cầu USB–UART trên bo chuyển dữ liệu từ UART của ESP32 DevKit V1 sang USB để laptop đọc qua cổng nối tiếp ảo.                                      | **Bán song công trên đường USB 2.0.** Laptop và Gateway luân phiên truyền trên cặp D+/D−. Riêng dữ liệu đo đi một chiều từ Gateway đến laptop.                                    |

**Kịch bản kiểm thử hệ thống**

Cấp dòng tải mẫu qua CT và chiếu xung sáng mẫu vào cảm biến. Cho Node gửi dữ liệu qua RS-485 đến Gateway, sau đó kiểm tra dữ liệu nhận trên máy tính qua USB. Phép thử đạt khi bản tin trên máy tính có đủ trường và nội dung khớp với bản tin Node gửi.

# 3.2. Linh kiện và thiết bị sử dụng

Sơ đồ nguyên lý của Node được chia thành năm khối theo chức năng để dễ theo dõi khi thiết kế và kiểm tra từng phần.

- **Khối nguồn** chuyển 5 V từ adapter thành 3,3 V để cấp cho mạch.
- **Khối MCU** dùng STM32F103C8T6 để lấy mẫu và xử lý dữ liệu đo.
- **Khối đo dòng** chuyển dòng thứ cấp của biến dòng thành điện áp phù hợp với ADC.
- **Khối đo quang** chuyển dòng quang của photodiode thành điện áp và lọc tín hiệu trước khi đưa vào ADC.
- **Khối truyền thông** dùng IC MAX3485 để chuyển đổi giữa UART của STM32F103C8T6 và đường truyền RS-485.

Ở Gateway, bo ESP32 DevKit V1 và module MAX3485 tích hợp sẵn các mạch cần thiết cho giao tiếp USB và RS-485, giúp đơn giản hóa việc lắp ráp. Module đưa dữ liệu từ đường RS-485 vào UART của ESP32 DevKit V1, sau đó ESP32 DevKit V1 chuyển dữ liệu đến laptop qua USB.

## 3.2.1. Bo mạch Node

### 3.2.1.1. Khối nguồn

*Bảng 3.3. Linh kiện khối nguồn của Node.*

| Mã  | Linh kiện                | Package |  SL | Ghi chú                 |
| --- | ------------------------ | ------- | --: | ----------------------- |
| J1  | Jack DC cái 5,5 × 2,1 mm | THT     |   1 | Nhận nguồn 5 V từ adapter |
| U1  | LDO LD1117S33TR, 3,3 V   | SOT-223 |   1 | Hạ 5 V xuống 3,3 V [1]  |
| C1  | Tụ tantalum 10 µF, 16 V  | 3528    |   1 | Giảm biến động nguồn đầu vào U1; có phân cực |
| C19 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Lọc nhiễu tần số cao tại đầu vào U1 |
| C2  | Tụ tantalum 22 µF, 16 V  | 6032    |   1 | Ổn định đầu ra 3,3 V của U1; có phân cực |

### 3.2.1.2. Khối MCU

*Bảng 3.4. Linh kiện khối vi điều khiển của Node.*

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

### 3.2.1.3. Khối dòng

*Bảng 3.5. Linh kiện khối đo dòng của Node.*

| Mã | Linh kiện | Package | SL | Ghi chú |
|---|---|---|---:|---|
| P1 | Terminal TE 282837-2, 2 cực, 5,08 mm | THT | 1 | Đầu nối CT |
| U3 | MCP6002-I/SN | SOIC-8 | 1 | Đệm tín hiệu dòng và điện áp nền 1,65 V [3] |
| R2 | Điện trở 150 Ω, 1%, 0,125 W | 0805 | 1 | Chuyển dòng thứ cấp CT thành điện áp |
| R5, R4 | Điện trở 10 kΩ, 1%, 0,125 W | 0805 | 2 | Chia nguồn 3,3 V để tạo điện áp nền 1,65 V |
| C13 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Giảm nhiễu nguồn U3 |
| R3 | Điện trở 1 kΩ, 1%, 0,125 W | 0805 | 1 | Cùng C12 lọc nhiễu trước ADC dòng |
| C12 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Cùng R3 lọc nhiễu trước ADC dòng |

### 3.2.1.4. Khối quang

*Bảng 3.6. Linh kiện khối đo quang của Node.*

| Mã | Linh kiện | Package | SL | Ghi chú |
|---|---|---|---:|---|
| D1 | BPW 34 S-Z | SMD gullwing | 1 | Chuyển ánh sáng thành dòng điện |
| U4 | MCP6002-I/SN | SOIC-8 | 1 | Chuyển dòng quang thành điện áp; kênh B không nối tải ngoài [3] |
| R6 | Điện trở 10 kΩ, 1%, 0,125 W | 0805 | 1 | Đặt hệ số chuyển dòng quang thành điện áp |
| C15 | Tụ gốm 100 pF (101), ±5%, C0G, 50 V | 0805 | 1 | Mắc song song R6, hỗ trợ ổn định mạch TIA |
| C14 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Giảm nhiễu nguồn U4 |
| R11, R12 | Điện trở 1 kΩ, 1%, 0,125 W | 0805 | 2 | Cùng C17/C18 tạo hai tầng lọc nhiễu trước ADC quang |
| C17, C18 | Tụ gốm 10 nF (103), ±10%, X7R, 50 V | 0805 | 2 | Cùng R11/R12 tạo hai tầng lọc quang lắp cố định |

### 3.2.1.5. Khối truyền thông

*Bảng 3.7. Linh kiện khối truyền thông của Node.*

| Mã | Linh kiện | Package | SL | Ghi chú |
|---|---|---|---:|---|
| U5 | MAX3485ESA+ | SOIC-8 | 1 | UART–RS485, nguồn 3,3 V [4] |
| C16 | Tụ gốm 100 nF (104), X7R, 50 V | 0805 | 1 | Giảm nhiễu nguồn U5 |
| R7 | Điện trở 10 kΩ, 1%, 0,125 W | 0805 | 1 | Kéo chân điều khiển xuống GND để mặc định nhận |
| J2 | Terminal TE 282836-3, 3 cực, 5 mm | THT | 1 | Đầu nối A/B/GND |
| R9 | Điện trở 120 Ω, 1%, 0,25 W | 1206 | 1 | Điện trở kết thúc đường truyền RS485 |
| R8, R10 | Điện trở 330 Ω, 1%, 0,125 W | 0805 | 2 | Kéo A lên và B xuống để tạo mức chờ cho bus |

## 3.2.2. Bo mạch Gateway

- **ESP32 DevKit V1:** giao tiếp với node, nhận nguồn và truyền dữ liệu qua USB laptop. [11]
- **Module MAX3485:** chuyển đổi UART–RS485, nguồn 3,3 V từ bo ESP32 DevKit V1; GPIO21 điều khiển phát/nhận. [4]
- **Cầu đấu TE 282836-3, 3 cực, bước chân 5 mm: 1 cái**, kẹp cáp A/B/GND phía gateway.

## 3.2.3. Thiết bị ngoại vi và dụng cụ kiểm thử

### 3.2.3.1. Biến dòng CT

*Bảng 3.8. Biến dòng CT của hệ thống.*

| Linh kiện            | Số lượng | Vị trí sử dụng                               | Ghi chú                             |
| -------------------- | -------- | -------------------------------------------- | ----------------------------------- |
| CT DL-CT08CL6-1000/1 | 1        | Dây tải đi qua lỗ CT; hai dây thứ cấp nối P1 | Đo dòng tải, tỷ số biến dòng 1000:1 |

### 3.2.3.2. Nguồn cấp ngoài, dây và đầu nối

*Bảng 3.9. Nguồn cấp ngoài, dây và đầu nối.*

| Linh kiện                                     | Số lượng | Vị trí sử dụng                     | Ghi chú                                                     |
| --------------------------------------------- | -------: | ---------------------------------- | ----------------------------------------------------------- |
| Adapter cách ly 5 VDC–2 A, phích 5,5 × 2,1 mm |        1 | Jack J1 của node                   | Cấp nguồn 5 V riêng cho node                                |
| Cáp USB Micro-B có dữ liệu                    |        1 | Giữa gateway và laptop             | Cấp nguồn gateway và truyền dữ liệu                         |
| Cáp RS485 RBTF 2P22L2, 4 lõi, dài khoảng 1 m  |        1 | Giữa J2 của node và gateway        | Trở kháng đặc trưng 120 Ω; truyền A/B và nối GND tham chiếu |
| Bộ ST-Link V2 và dây SWD                      |        1 | Giữa laptop và đầu H1 của node     | Nạp và gỡ lỗi chương trình; node nhận nguồn từ adapter      |
| USB–RS485 CH340                               |        1 | Giữa laptop và cổng RS485 của node | Gửi, nhận bản tin để kiểm tra giao tiếp RS485               |

### 3.2.3.3. Bộ tải thử CT

*Bảng 3.10. Linh kiện của bộ tải thử biến dòng.*

| Linh kiện                                        | Số lượng | Vị trí sử dụng                          | Ghi chú                                          |
| ------------------------------------------------ | -------- | --------------------------------------- | ------------------------------------------------ |
| Nguồn cách ly 12 VAC–1,5 A                       | 1        | Hai đầu mạch tải điện trở               | Tạo dòng AC để kiểm thử CT                       |
| Điện trở sứ 50 Ω–25 W                            | 3        | Các nhánh song song của mạch tải 12 VAC | Tạo ba mức dòng thử bằng 1, 2 hoặc 3 nhánh       |
| Bộ dây silicone 20 AWG, cọc vít và đế chịu nhiệt | 1        | Mạch tải 12 VAC bên ngoài node          | Nối dây tải, cố định đầu nối và đỡ điện trở nóng |

### 3.2.3.4. Nguồn sáng và dụng cụ đo

*Bảng 3.11. Nguồn sáng và dụng cụ kiểm thử.*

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


# 3.3. Thiết kế sơ đồ nguyên lý

## 3.3.1. Thiết kế sơ đồ nguyên lý Node

Sơ đồ nguyên lý của Node được chia thành năm khối chức năng gồm khối nguồn, khối vi điều khiển, khối đo dòng, khối đo quang và khối truyền thông. Bảng 3.12 tổng hợp các nhãn tín hiệu và chức năng tương ứng trên các chân sử dụng của vi điều khiển STM32F103C8T6.

*Bảng 3.12. Nhãn tín hiệu và chức năng các chân của STM32F103C8T6.*

| Nhãn (chân MCU)                | Ý nghĩa                                                                                                | Giải thích tên nhãn bằng tiếng Anh                                                                                                                           | Chân U5 MAX3485 liên quan                                                                                                                                                        |
| ------------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **ADC_CURRENT (PA0)**          | ADC đọc điện áp kênh dòng sau lọc. Điện áp dao động quanh 1,65 V theo dòng điện trên dây tải xuyên CT. | **ADC = Analog-to-Digital Converter:** bộ chuyển đổi tương tự sang số; **Current:** dòng điện.                                                               | — [2]                                                                                                                                                                            |
| **ADC_LIGHT (PA1)**            | ADC đọc điện áp kênh quang sau hai tầng lọc. Điện áp tăng khi photodiode nhận xung sáng.               | **ADC = Analog-to-Digital Converter:** bộ chuyển đổi tương tự sang số; **Light:** ánh sáng.                                                                  | — [2]                                                                                                                                                                            |
| **UART_TX (PA9)**              | Phát dữ liệu tới DI U5 MAX3485.                                                                        | **UART = Universal Asynchronous Receiver/Transmitter:** bộ thu/phát nối tiếp không đồng bộ; **TX = Transmit:** phát dữ liệu.                                 | **DI (Driver Input):** dữ liệu từ UART TX đưa vào U5. [2], [7], [4]                                                                                                              |
| **UART_RX (PA10)**             | Nhận dữ liệu từ RO U5 MAX3485.                                                                         | **UART = Universal Asynchronous Receiver/Transmitter:** bộ thu/phát nối tiếp không đồng bộ; **RX = Receive:** nhận dữ liệu.                                  | **RO (Receiver Output):** dữ liệu từ U5 đưa về UART RX. [2], [4]                                                                                                                 |
| **RS485_DIR (PB0)**            | Điều khiển DE và /RE để chọn phát hoặc nhận.                                                           | **RS = Recommended Standard:** tên gọi tiêu chuẩn; **485:** số hiệu tiêu chuẩn giao tiếp điện; **DIR = Direction:** chiều truyền dữ liệu.                    | **DE (Driver Enable):** cho phép truyền dữ liệu khi **chân DE ở mức HIGH (logic 1)**. **/RE (Receiver Enable):** cho phép nhận dữ liệu khi **chân /RE ở mức LOW (logic 0)**. [4] |
| **SWDIO (PA13), SWCLK (PA14)** | Dữ liệu và xung nhịp để nạp, gỡ lỗi bằng ST-Link.                                                      | **SWDIO = Serial Wire Debug Input/Output:** đường dữ liệu vào/ra của giao diện gỡ lỗi SWD; **SWCLK = Serial Wire Clock:** đường xung nhịp của giao diện này. | — [2]                                                                                                                                                                            |

### 3.3.1.1. Thiết kế khối nguồn

Khối nguồn có nhiệm vụ nhận điện áp 5 V DC từ adapter ngoài và hạ áp xuống 3,3 V DC ổn định để cấp cho vi điều khiển, các mạch đo tương tự và khối truyền thông trên Node. Mạch được thiết kế dựa trên sơ đồ khối nguồn LD1117S33TR tham khảo từ *STEVAL-HILE1G4K1 — Schematic diagrams* của STMicroelectronics [21] (Hình 3.2). Sơ đồ nguyên lý khối nguồn của đồ án được trình bày trên Hình 3.3.

![Sơ đồ khối nguồn tham khảo LD1117S33TR từ STEVAL-HILE1G4K1](hinh_chuong_3/3_02_mau_nguon_ld1117_steval.png)

*Hình 3.2. Sơ đồ khối nguồn LD1117S33TR tham khảo từ mạch STEVAL-HILE1G4K1.*

![Khối nguồn PCB](hinh_chuong_3/3_03_khoi_nguon.png)

*Hình 3.3. Sơ đồ nguyên lý khối nguồn PCB.*

**IC ổn áp tuyến tính LD1117S33TR (U1)**

Nguồn 5 V từ jack DC J1 được đưa vào chân IN của IC ổn áp tuyến tính LD1117S33TR để tạo ra mức điện áp 3,3 V cấp cho toàn bộ mạch Node. Tổng dòng điện tiêu thụ trên đường nguồn 3,3 V được ước tính theo thông số cực đại trong datasheet của từng linh kiện (trạng thái các khối cùng hoạt động), trình bày trong bảng dưới đây.

*Bảng 3.13. Ước tính dòng tiêu thụ và công suất cực đại trên đường nguồn 3,3 V của Node.*

| STT      | Linh kiện / Nhánh tải               | Điện áp (V) | Dòng tiêu thụ ước tính (mA) | Công suất trên nhánh (W) | Căn cứ                                                                                                                                                                                         |
| -------- | ----------------------------------- | :---------: | :-------------------------: | :----------------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1        | STM32F103C8T6 (U2)                  |     3,3     |            50,0             |          0,165           | Dòng chế độ hoạt động 72 MHz theo ST DS5319 [2], mục Electrical characteristics (Typical and maximum current consumption); $P = V \times I$                                                    |
| 2        | MCP6002-I/SN (U3, U4 — 2 IC)        |     3,3     |             1,0             |          0,003           | Dòng tĩnh (quiescent current) theo Microchip DS20001733L [3], mục Electrical Characteristics (4 kênh × tối đa ~170 µA/kênh ≈ 0,68 mA, làm tròn dự phòng 1,0 mA); $P = V \times I$              |
| 3        | Cầu chia mức nền BIAS (R4, R5)      |     3,3     |            0,17             |          0,001           | Tính theo định luật Ohm: $I = 3{,}3 / (10 + 10)\,\mathrm{k\Omega} = 0{,}165\,\mathrm{mA}$ (làm tròn 0,17 mA); $P = V \times I$                                                                 |
| 4        | MAX3485ESA+ (U5, khi phát)          |     3,3     |            60,0             |          0,198           | Dự phòng dòng phát đỉnh / ngắn mạch theo Analog Devices MAX3483–MAX3491 [4], mục Electrical Characteristics (Driver output short-circuit current / supply current with load); $P = V \times I$ |
| 5        | Mạng phân cực mức chờ (R8, R9, R10) |     3,3     |            4,23             |          0,014           | Tính theo định luật Ohm: $I_{\mathrm{bias}} = 3{,}3 / (330 + 120 + 330)\,\Omega \approx 4{,}23\,\mathrm{mA}$; $P = V \times I$                                                                 |
| **Tổng** | **Nhánh 3,3 V của Node**            |   **3,3**   |          **115,4**          |        **0,381**         | **Tổng hợp trường hợp xấu nhất (max)**                                                                                                                                                         |

Từ tổng dòng cực đại $I_{\mathrm{out}} \approx 115{,}4\,\mathrm{mA} = 0{,}1154\,\mathrm{A}$, công suất tỏa nhiệt lớn nhất trên U1 khi hạ áp từ 5 V xuống 3,3 V là:

$$
P_{\mathrm{U1}} = (V_{\mathrm{in}} - V_{\mathrm{out}}) \times I_{\mathrm{out}} = (5{,}0 - 3{,}3) \times 0{,}1154 \approx 0{,}196\,\mathrm{W}\tag{3-1}
$$

Xét trường hợp bất lợi nhất (vỏ SOT-223 có diện tích đồng tản nhiệt tối thiểu), nhiệt trở từ mối nối ra môi trường của LD1117S33TR khoảng $R_{\theta\mathrm{JA}} \approx 110\,^\circ\mathrm{C/W}$ [1]. Độ tăng nhiệt ước tính là:

$$
\Delta T = P_{\mathrm{U1}} \times R_{\theta\mathrm{JA}} = 0{,}196 \times 110 \approx 21{,}6\,^\circ\mathrm{C}\tag{3-2}
$$

Với nhiệt độ phòng thí nghiệm $T_A = 30\,^\circ\mathrm{C}$, nhiệt độ mối nối ước tính của U1 là:

$$
T_J = T_A + \Delta T = 30 + 21{,}6 = 51{,}6\,^\circ\mathrm{C}\tag{3-3}
$$

*Nhận xét:* Mức nhiệt độ $T_J \approx 51{,}6\,^\circ\mathrm{C}$ thấp hơn nhiều so với giới hạn làm việc tối đa $125\,^\circ\mathrm{C}$ của LD1117S33TR [1]. Vì vậy, trong cấu hình Node hiện tại, U1 hoạt động an toàn với cơ chế tản nhiệt tự nhiên qua lớp đồng PCB mà không cần lắp thêm cánh tản nhiệt ngoài. Trên thực tế, nhiệt độ làm việc còn phụ thuộc vào nhiệt độ môi trường, độ thông thoáng và diện tích đồng tản nhiệt quanh IC.

**Tụ lọc đầu vào và đầu ra (C1, C19, C2)**

Tại đầu vào của U1 bố trí song song tụ tantalum C1 (10 µF) giúp giảm sụt áp khi tải tăng và tụ gốm C19 (100 nF, X7R) để lọc nhiễu cao tần. Cặp giá trị này được lựa chọn theo mạch nguồn mẫu STEVAL-HILE1G4K1 của ST [21]. Ở đầu ra, tụ tantalum C2 (22 µF) được đặt sát chân OUT nhằm giữ ổn định cho bộ ổn áp. Mặc dù nhà sản xuất chỉ yêu cầu giá trị tối thiểu 10 µF, việc chọn 22 µF giúp tụ cấp bù điện tích tốt hơn khi dòng tải thay đổi đột ngột [1].

Cả hai tụ phân cực C1 và C2 đều chọn định mức điện áp 16 V để đảm bảo độ dự phòng an toàn khi nguồn đầu vào dao động. Theo khuyến nghị giảm tải 50% của KYOCERA AVX [20], điện áp làm việc cho phép trên tụ được tính:

$$
0{,}5 \times 16 = 8\text{ V} > 5\text{ V}\tag{3-4}
$$

Về kích thước vỏ, C19 dùng vỏ 0805 (khoảng 2,0 × 1,25 mm) để đặt sát chân IN với đường mạch ngắn. C1 dùng vỏ 3528 (3,5 × 2,8 mm), còn C2 dùng vỏ 6032 (6,0 × 3,2 mm) vì ở cùng mức 22 µF/16 V trong dòng TAJ tham khảo, vỏ 6032 có điện trở nối tiếp tương đương (ESR) thấp hơn, giúp giảm sụt áp tức thời khi tụ cấp bù dòng [19].

### 3.3.1.2. Thiết kế khối MCU

Khối vi điều khiển sử dụng STM32F103C8T6 làm bộ xử lý trung tâm, đảm nhiệm việc lấy mẫu ADC từ hai kênh đo dòng và quang, đóng gói dữ liệu và gửi sang bộ thu phát RS-485. Sơ đồ cấp nguồn và sơ đồ tham khảo từ *AN2586 — Getting started with STM32F10xxx hardware development* của STMicroelectronics [29] được thể hiện trên Hình 3.4 và Hình 3.5, còn sơ đồ nguyên lý khối MCU của đồ án được thể hiện trên Hình 3.6.

![Sơ đồ cấp nguồn tham khảo cho STM32F10xxx từ ST AN2586](hinh_chuong_3/3_04_mau_nguon_stm32_an2586.png)

*Hình 3.4. Sơ đồ cấp nguồn tham khảo cho STM32F10xxx từ ST AN2586.*

![Sơ đồ kết nối tham khảo cho STM32F10xxx từ ST AN2586](hinh_chuong_3/3_05_mau_tham_khao_stm32_an2586.png)

*Hình 3.5. Sơ đồ kết nối tham khảo (thạch anh, reset, BOOT0) từ ST AN2586.*

![Khối MCU PCB](hinh_chuong_3/3_06_khoi_mcu.png)

*Hình 3.6. Sơ đồ nguyên lý khối MCU PCB.*

**Nguồn cấp và tụ lọc cho vi điều khiển (U2, C3–C6, C9, C10)**

Bộ chuyển đổi ADC 12 bit của STM32F103C8T6 đọc điện áp kênh dòng tại PA0 và kênh quang tại PA1 [2]. Trên vi điều khiển này, hai đường nguồn đều lấy từ 3,3 V nhưng được tách riêng để giảm nhiễu chéo: **nguồn số VDD** cấp cho lõi CPU và các ngoại vi số (hoạt động đóng ngắt tạo xung nhiễu dòng), còn **nguồn analog VDDA** cấp cho bộ chuyển đổi ADC và cần điện áp ổn định để đảm bảo độ chính xác phép đo [2]. Các tụ lọc nguồn được bố trí theo khuyến nghị của ST [29]: trên VDD, mỗi chân đi kèm một tụ gốm 100 nF (C3, C4, C5) đặt sát chân kết hợp tụ C9 (10 µF) dự trữ điện tích chung; trên VDDA, hai tụ C6 (100 nF) và C10 (1 µF) mắc song song để lọc nhiễu cho điện áp tham chiếu ADC [2]. Khi layout PCB, từng tụ 100 nF được đặt sát ngay cạnh chân nguồn tương ứng để đường đồng ngắn nhất, giúp giảm điện cảm ký sinh và lọc xung nhiễu tức thời hiệu quả.

**Mạch tạo xung nhịp HSE (Y1, C8, C11)**

Thạch anh Y1 (YXC YSX531SL, 8 MHz) nối giữa chân 5 (PD0_OSC_IN) và chân 6 (PD1_OSC_OUT) của U2, kết hợp với hai tụ tải C8, C11 và mạch dao động nội để tạo nguồn xung HSE 8 MHz [2]. Giá trị **8 MHz** được chọn vì trùng với mạch tham khảo AN2586 của ST (Hình 3.5), phổ biến trên các bo STM32F103 và dễ dàng nhân tần qua bộ PLL nội (hệ số ×9) để đạt xung hệ thống tối đa 72 MHz.

Thạch anh Y1 được hiệu chỉnh ở điện dung tải danh định $C_L = 20\,\mathrm{pF}$. Điện dung tải hiệu dụng mà thạch anh nhìn thấy giữa hai chân là:

$$
C_{\mathrm{L,eff}} = \frac{C_8 C_{11}}{C_8 + C_{11}} + C_S\tag{3-5}
$$

Với $C_S$ là điện dung ký sinh tương đương của chân vi điều khiển và đường mạch PCB. Khi hai tụ tải bằng nhau, giá trị mỗi tụ được chọn theo [30]:

$$
C_8 = C_{11} = 2(C_L - C_S)\tag{3-6}
$$

Trong thiết kế hiện tại, khi chưa đo trực tiếp $C_S$ trên PCB, theo ước lượng sơ bộ $C_S \approx 5\,\mathrm{pF}$ trong tài liệu AN2867 của ST [30] (tài liệu hướng dẫn thiết kế mạch dao động thạch anh cho STM32), công thức cho

$$
C_8 = C_{11} = 2(20 - 5) = 30\,\mathrm{pF}.\tag{3-7}
$$

Thiết kế chọn giá trị tụ chuẩn gần nhất là 27 pF (đóng góp 13,5 pF vào tải hiệu dụng) để bố trí cùng thạch anh Y1.

**Mạch reset, chọn chế độ khởi động và nạp chương trình (BT1, C7, R1, H1)**

Chân NRST tác động mức thấp được nối với nút nhấn BT1 xuống GND để cho phép khởi động lại vi điều khiển bằng tay; khi nhả nút, điện trở kéo lên nội đưa NRST về mức cao. Tụ C7 (100 nF) được mắc song song nhằm lọc các xung nhiễu ngắn trên đường reset theo mạch khuyến nghị của ST [2, Hình 31].

Chân BOOT0 dùng để xác định chế độ khởi động khi cấp nguồn hoặc reset. Điện trở R1 (10 kΩ) được chọn theo mạch tham khảo AN2586 của ST (Hình 3.5) để kéo BOOT0 xuống GND, giữ mức logic 0 ổn định trước nhiễu để vi điều khiển khởi động từ bộ nhớ Flash nội, đồng thời đủ lớn để hạn chế dòng nếu cần kéo BOOT0 lên mức cao khi nạp chương trình [2], [29, Hình 10 và Bảng 2]. Khi cần vào chế độ nạp chương trình hoặc khởi động từ SRAM, trạng thái được xác định kết hợp với chân BOOT1 (PB2, chân số 20 trên vỏ LQFP-48).

Việc nạp và gỡ lỗi được thực hiện qua đầu nối SWD H1 loại 5 chân, bước 2,54 mm, tương thích với mạch ST-Link V2. Toàn bộ điện trở R1 và các tụ C3–C11 đều dùng vỏ 0805 để bố trí gọn quanh vi điều khiển.

### 3.3.1.3. Thiết kế khối dòng

Khối đo dòng có nhiệm vụ chuyển đổi dòng điện xoay chiều trên dây tải xuyên qua biến dòng CT thành điện áp xoay chiều dao động quanh mức nền 1,65 V, sau đó lọc nhiễu trước khi đưa vào chân PA0 của ADC. Sơ đồ nguyên lý khối dòng và mạch tạo điện áp nền BIAS được trình bày trên Hình 3.7.

![Khối dòng và BIAS](hinh_chuong_3/3_07_khoi_dong.png)

*Hình 3.7. Sơ đồ nguyên lý khối dòng và BIAS.*

**Biến dòng CT và điện trở gánh (R2)**

Biến dòng CT có tỷ số 1000:1 với một lượt dây sơ cấp. Điện trở gánh R2 (150 Ω, 1%) được mắc ở hai đầu thứ cấp để chuyển đổi dòng điện thứ cấp thành điện áp xoay chiều:

$$
I_{\mathrm{s,rms}} = \frac{I_{\mathrm{p,rms}}}{1000}\tag{3-8}
$$

$$
V_{\mathrm{R2,rms}} = I_{\mathrm{s,rms}} R_2\tag{3-9}
$$

Từ đó, độ nhạy danh định tại hai đầu R2 tính theo dòng sơ cấp là:

$$
S_V = \frac{V_{\mathrm{R2,rms}}}{I_{\mathrm{p,rms}}} = \frac{R_2}{1000} = \frac{150}{1000} = 0{,}15\,\mathrm{V/A}\tag{3-10}
$$

**Mạch tạo mức nền 1,65 V và đệm tín hiệu (R4, R5, U3A, U3B)**

Vì ADC của STM32F103C8T6 chỉ đo điện áp trong khoảng 0–3,3 V so với GND, mạch sử dụng cầu chia áp gồm R4 và R5 (cùng bằng 10 kΩ) để tạo mức điện áp nền ở giữa dải đo:

$$
V_{\mathrm{chia}} = V_{\mathrm{nguồn}} \frac{R_4}{R_5 + R_4} = 3{,}3 \times \frac{10}{10 + 10} = 1{,}65\,\mathrm{V}\tag{3-11}
$$

Mức 1,65 V này được đưa qua bộ đệm U3B (MCP6002-I/SN). Do ngõ vào op-amp có trở kháng rất cao nên hầu như không làm sụt áp cầu chia, trong khi ngõ ra BIAS_1V65 cung cấp dòng ổn định cho các tầng phía sau [3], [13], [14].

Đầu dưới của điện trở gánh R2 được nối vào đường BIAS_1V65 nên điện áp tại đầu trên của R2 dao động quanh mức 1,65 V so với GND:

$$
v_{\mathrm{đo}}(t) = V_{\mathrm{BIAS}} + v_{\mathrm{R2}}(t)\tag{3-12}
$$

Tín hiệu này được đưa qua bộ đệm U3A để cách ly trở kháng với mạch lọc và tụ lấy mẫu của ADC, giúp biên độ điện áp trên R2 ít bị ảnh hưởng bởi dòng nạp tụ [2], [3], [13]. Với độ nhạy 0,15 V/A và biên độ dao động tối đa ±1,65 V quanh mức nền trong dải 0–3,3 V, giới hạn dòng sơ cấp lý thuyết tính theo ADC là:

$$
I_{\mathrm{đỉnh}} = \frac{1{,}65}{0{,}15} = 11\,\mathrm{A}\tag{3-13}
$$

$$
I_{\mathrm{RMS}} = \frac{11}{\sqrt{2}} \approx 7{,}78\,\mathrm{A}\tag{3-14}
$$

*Nhận xét:* Giá trị 7,78 A RMS là giới hạn trên tính theo dải điện áp của ADC. Tại mức dòng này (dòng thứ cấp $I_{\mathrm{s,rms}} \approx 7{,}78\,\mathrm{mA}$), công suất tỏa nhiệt cực đại trên điện trở gánh R2 là:

$$
P_{\mathrm{R2,max}} = I_{\mathrm{s,rms}}^2 R_2 = (7{,}78 \times 10^{-3})^2 \times 150 \approx 9{,}08\,\mathrm{mW}\tag{3-15}
$$

Điện trở R2 dùng vỏ 0805 có công suất định mức 0,125 W (125 mW). Giá trị 9,08 mW nhỏ hơn rất nhiều so với mức 125 mW nên R2 hạn chế được hiện tượng tự đốt nóng làm trôi giá trị đo. Trên thực tế, dải đo tuyến tính còn phụ thuộc vào điểm bão hòa của biến dòng CT và giới hạn điện áp ra của op-amp U3A.

**Mạch lọc thông thấp một tầng RC (R3, C12)**

Trước khi đưa vào chân PA0, tín hiệu sau bộ đệm U3A đi qua bộ lọc thông thấp RC một tầng gồm R3 (1 kΩ) và C12 (100 nF) có tần số cắt [16]:

$$
f_c = \frac{1}{2\pi R_3 C_{12}} = \frac{1}{2\pi \times 10^3 \times 100 \times 10^{-9}} \approx 1{,}59\,\mathrm{kHz}\tag{3-16}
$$

Tần số cắt này giữ lại thành phần cơ bản 50/60 Hz cùng các sóng hài bậc thấp khi dạng sóng bị méo, đồng thời giảm nhiễu cao tần trước ADC.

> Xem thêm ở [Phụ lục — Bộ lọc thông thấp](Phụ%20lục.md#phu-luc-2).

Tụ gốm C13 (100 nF) được đặt sát chân nguồn của U3 để lọc nhiễu cục bộ [3], [16], [18]. Các linh kiện R2–R5, C12 và C13 đều dùng vỏ 0805 để bố trí gọn mạch đo.

### 3.3.1.4. Thiết kế khối quang

Khối đo quang có nhiệm vụ chuyển đổi tín hiệu xung ánh sáng thu được từ photodiode thành điện áp phù hợp với dải đo của ADC (0–3,3 V), đồng thời hạn chế nhiễu cao tần trước khi đưa về chân PA1 của vi điều khiển STM32F103C8T6. Sơ đồ mạch chuyển dòng–áp (TIA) tham khảo từ *Si photodiodes — Technical note* của Hamamatsu Photonics [9] được thể hiện trên Hình 3.8, và sơ đồ nguyên lý khối đo quang của đồ án được thể hiện trên Hình 3.9.

![Sơ đồ mạch chuyển dòng–áp TIA tham khảo từ Hamamatsu](hinh_chuong_3/3_08_mau_tia_hamamatsu.png)

*Hình 3.8. Sơ đồ mạch chuyển dòng–áp (TIA) tham khảo từ Hamamatsu.*

![Khối quang với hai tầng RC](hinh_chuong_3/3_09_khoi_quang.png)

*Hình 3.9. Sơ đồ nguyên lý khối quang với hai tầng RC.*

**Mạch chuyển dòng–áp TIA (D1, U4A, R6, C15)**

Trong sơ đồ, photodiode D1 (BPW 34 S) được mắc theo chế độ **phân cực ngược** với anode nối GND (0 V) và cathode nối vào chân đảo (chân 2) của op-amp U4A (MCP6002-I/SN). Điện áp nền 1,65 V đưa vào chân không đảo giữ điện áp tại cathode gần 1,65 V ($V_K > V_A$). Photodiode được mắc ngược thay vì mắc thuận vì nếu phân cực thuận sẽ xuất hiện dòng dẫn thuận lớn, lấn át dòng quang vốn rất nhỏ (cỡ µA); phân cực ngược vừa giữ cho dòng qua D1 phản ánh đúng ánh sáng chiếu vào, vừa giảm điện dung tiếp giáp để cảm biến đáp ứng nhanh hơn [9], [22].

Bản chất của mạch chuyển dòng–áp (TIA) là dùng hồi tiếp âm để biến dòng quang $I_{\mathrm{ph}}$ thành điện áp đo được. Vì ngõ vào chân đảo của op-amp có trở kháng rất lớn nên hầu như không hút dòng; khi có ánh sáng, dòng quang chạy từ cathode xuống GND sẽ kéo toàn bộ dòng bù từ ngõ ra U4A đi qua mạng hồi tiếp gồm điện trở R6 (10 kΩ) mắc song song với tụ C15 (100 pF) [3], [8], [9]. Ở tần số thấp, dung kháng C15 lớn nên dòng bù chủ yếu đi qua R6, buộc điện áp đầu ra tại chân 1 của U4A phải tăng thêm đúng một lượng $I_{\mathrm{ph}} R_6$ so với mức nền 1,65 V:

$$
V_{\mathrm{out}} \approx V_{\mathrm{BIAS}} + I_{\mathrm{ph}} R_6\tag{3-17}
$$

Trong đó:

- $I_{\mathrm{ph}}$ là dòng quang qua D1 (A).
- $V_{\mathrm{out}}$ là điện áp tại đầu ra U4A so với GND (V).
- $V_{\mathrm{BIAS}}$ là điện áp nền 1,65 V tại chân không đảo của U4A (V).
- $R_6$ là điện trở hồi tiếp, bằng 10 kΩ (Ω).

Ở tần số cao, dung kháng của C15 giảm giúp dẫn thành phần biến thiên nhanh qua nhánh tụ, từ đó ổn định mạch TIA và hạn chế hiện tượng rung hoặc tự dao động. Tần số cắt của nhánh hồi tiếp R6–C15 được xác định [8], [9], [22]:

$$
f_{\mathrm{fb}} = \frac{1}{2\pi R_6 C_{15}} = \frac{1}{2\pi \times 10 \times 10^3 \times 100 \times 10^{-12}} \approx 159\,\mathrm{kHz}\tag{3-18}
$$

Nhờ tần số cắt cao, mạch TIA vẫn đáp ứng tốt với các xung sáng có sườn thay đổi nhanh mà không làm suy giảm đáng kể biên độ tại đầu ra. Nói ngắn gọn, nhánh R6–C15 vừa thực hiện chức năng chuyển dòng–áp (giữ hệ số 10 kΩ ở tần số thấp), vừa đóng vai trò như một khâu lọc thông thấp/bù pha bậc 1 ở 159 kHz để ổn định op-amp.

**Mạch lọc thông thấp hai tầng RC trước ADC (R11, R12, C17, C18)**

Tín hiệu sau mạch TIA tiếp tục đi qua hai tầng lọc thông thấp RC mắc nối tiếp gồm R11/C17 và R12/C18, với giá trị mỗi tầng là 1 kΩ và 10 nF, trước khi đưa vào chân PA1 [17], [18]. Tần số cắt tổng hợp của bộ lọc hai tầng được tính theo công thức:

$$
f_c = \frac{\sqrt{(\sqrt{53}-7)/2}}{2\pi RC} \approx 5{,}96\,\mathrm{kHz}\tag{3-19}
$$

*Nhận xét:* Khối đo quang sử dụng hai tầng lọc thay vì một tầng như khối đo dòng do đặc điểm tín hiệu cần thu nhận khác nhau. Ở khối dòng, tín hiệu chủ yếu nằm ở tần số 50/60 Hz và các sóng hài thấp nên chỉ cần một tầng lọc 1 kΩ/100 nF là đủ giảm nhiễu cao tần mà vẫn giữ dạng sóng [16], [18]. Ngược lại, ở khối quang, nhiễu cao tần rất dễ tạo ra các đỉnh nhọn giả giống với xung sáng hồ quang. Việc mắc nối tiếp hai tầng lọc giúp suy giảm nhiễu cao tần mạnh hơn ở cả nút trung gian (C17) và ngay trước ngõ vào ADC (C18) [17], [18].

> Xem thêm ở [Phụ lục — Bộ lọc thông thấp](Phụ%20lục.md#phu-luc-2).

**Bố trí kênh không dùng và tụ lọc nguồn (U4B, C14)**

Kênh op-amp không dùng (U4B) được mắc theo cấu hình đệm điện áp tại mức BIAS_1V65 (chân ra nối trực tiếp về chân đảo, không nối tải ngoài). Cách đấu này giữ ngõ vào ở điện áp xác định, tránh hiện tượng thả nổi (floating) có thể gây tự dao động, tăng dòng tiêu thụ hoặc nhiễu chéo sang kênh U4A đang đo [3], [13], [14].

Tụ gốm C14 (100 nF) được đặt sát chân nguồn của U4 để lọc nhiễu cục bộ. Các điện trở R6, R11, R12 và tụ C14, C15, C17, C18 đều dùng vỏ 0805 để bố trí gọn trên PCB, rút ngắn đường hồi tiếp của U4A và đường dẫn tín hiệu tới PA1.

### 3.3.1.5. Thiết kế khối truyền thông

Khối truyền thông dùng IC MAX3485ESA+ (U5) để chuyển đổi tín hiệu UART mức 3,3 V từ STM32F103C8T6 sang tín hiệu vi sai RS-485 trên cặp dây A/B nối tới Gateway. Sơ đồ nguyên tắc kết thúc đường truyền và tạo mức chờ (fail-safe biasing) theo *The RS-485 Design Guide (SLLA272D)* của Texas Instruments [5] được thể hiện trên Hình 3.10 (trong hình minh họa nguồn bus 5 V dùng $R_B = 523\,\Omega$; với nguồn 3,3 V của Node, đồ án tính chọn $R_8 = R_{10} = 330\,\Omega$). Sơ đồ nguyên lý khối truyền thông của đồ án được thể hiện trên Hình 3.11.

![Sơ đồ kết thúc đường truyền và phân cực chờ RS-485 tham khảo từ TI SLLA272D](hinh_chuong_3/3_10_mau_rs485_ti_slla272d.png)

*Hình 3.10. Sơ đồ kết thúc đường truyền và tạo mức chờ RS-485 tham khảo từ TI SLLA272D.*

Trong Hình 3.10, mỗi ô vuông chứa hai hình tam giác biểu diễn một **IC thu phát RS-485** (một tam giác là bộ phát, một tam giác là bộ thu) nối vào cặp dây vi sai A/B — trong đồ án tương ứng với U5 MAX3485 trên Node và module MAX3485 trên Gateway. Vì đường truyền hoạt động hai chiều, **điện trở kết thúc $R_T = 120\,\Omega$** được đặt ở cả hai đầu xa nhất của cáp để hấp thụ sóng và chống phản xạ khi truyền theo cả hai hướng; trên mạch Node, điện trở này là **R9** (Hình 3.11). Riêng hai **điện trở phân cực $R_B$** chỉ cần đặt tại một vị trí trên mạng để nối A lên nguồn dương ($V_{\mathrm{Bus}}$) và kéo B xuống GND, giữ $V_A > V_B$ khi cả hai đầu ngừng phát (không đặt thêm cặp $R_B$ ở đầu còn lại để tránh tăng dòng tiêu thụ DC và làm nặng tải bộ phát); trên Node chúng tương ứng với cặp **R8 và R10** (vì nguồn Node là 3,3 V thấp hơn 5 V nên đồ án dùng 330 Ω thay cho 523 Ω trong hình mẫu) [5].

![Khối truyền thông PCB](hinh_chuong_3/3_11_khoi_truyen_thong.png)

*Hình 3.11. Sơ đồ nguyên lý khối truyền thông PCB.*

**Hoạt động thu phát và điều khiển chiều truyền (U5, R7)**

Vì Node và Gateway dùng chung cặp dây vi sai A/B ở chế độ bán song công, mỗi thời điểm chỉ có một bên phát dữ liệu. Chân PB0 của vi điều khiển được nối với hai chân DE và /RE của U5 để chọn chế độ làm việc [4], [5]:

- Khi PB0 = 0 (chế độ nhận), U5 đọc chênh lệch điện áp trên cặp A/B và xuất dữ liệu qua chân RO về chân RX của STM32F103C8T6 [4].
- Khi PB0 = 1 (chế độ phát), dữ liệu từ chân TX đi vào chân DI của U5 và được đưa lên cặp dây A/B. Vi điều khiển chỉ kéo PB0 về 0 sau khi cờ TC (Transmission Complete) báo đã truyền xong bit cuối cùng [7].

Trong giai đoạn mới cấp nguồn khi PB0 chưa được cấu hình, điện trở kéo xuống R7 (10 kΩ) giữ chân này ở mức 0 để mạch mặc định ở trạng thái nhận, tránh chiếm dụng đường truyền [4]. Khi Node phát ở mức cao (3,3 V), dòng và công suất tiêu thụ qua R7 là:

$$
I_{\mathrm{R7}} = \frac{V_{\mathrm{PB0,H}}}{R_7} = \frac{3{,}3}{10\,000} = 0{,}33\,\mathrm{mA}\tag{3-20}
$$

$$
P_{\mathrm{R7}} = 3{,}3 \times 0{,}33 \times 10^{-3} \approx 1{,}09\,\mathrm{mW}\tag{3-21}
$$

Điện trở R7 dùng vỏ 0805 có công suất định mức 0,125 W (125 mW). Mức dòng 0,33 mA và công suất 1,09 mW nhỏ hơn rất nhiều so với định mức trên, đảm bảo an toàn cho cả chân GPIO của vi điều khiển lẫn điện trở R7.

**Điện trở kết thúc đường truyền (R9)**

Điện trở kết thúc R9 (120 Ω, định mức 0,25 W, vỏ 1206) được mắc song song giữa hai dây A và B tại đầu cáp phía Node để hạn chế sóng phản xạ. Trong mô hình đường truyền đơn giản, hệ số phản xạ điện áp được xác định theo *The RS-485 Design Guide — SLLA272D* của Texas Instruments [5, mục 6]:

$$
\Gamma = \frac{R_9 - Z_0}{R_9 + Z_0}\tag{3-22}
$$

Với $Z_0 = 120\,\Omega$ là trở kháng đặc trưng của cáp RBTF 2P22L2, lựa chọn R9 = 120 Ω cho hệ số phản xạ $\Gamma = 0$, giúp giảm xung dội ngược trên đường truyền [5]. Công suất tỏa nhiệt trung bình trên R9 được xác định theo

$$
P_{\mathrm{R9}} = V_{\mathrm{AB,rms}}^2 / R_9.\tag{3-23}
$$

Thay số cho hai trạng thái làm việc:

$$
P_{\mathrm{R9,chờ}} = \frac{0{,}508^2}{120} \approx 2{,}15\,\mathrm{mW}\tag{3-24}
$$

$$
P_{\mathrm{R9,max}} = \frac{3{,}3^2}{120} \approx 90{,}8\,\mathrm{mW}\tag{3-25}
$$

Trong đó, $P_{\mathrm{R9,max}}$ là trường hợp xấu nhất khi phát liên tục (giả định chênh áp đạt toàn nguồn 3,3 V). So với điện trở vỏ 0805 (0,125 W = 125 mW), việc chọn riêng R9 vỏ 1206 có công suất định mức 0,25 W (250 mW) giúp mạch có biên độ dự phòng công suất rộng hơn nhiều.

**Mạch phân cực tạo mức chờ (R8, R10)**

Khi cả Node và Gateway đều ngừng phát, cặp dây A/B rơi vào trạng thái thả nổi. Để giữ chênh áp ổn định ở mức logic 1 (yêu cầu $V_A - V_B \ge 0{,}2\,\mathrm{V}$ đối với MAX3485) và tránh nhiễu sinh dữ liệu rác, R8 (330 Ω) kéo dây A lên nguồn 3,3 V và R10 (330 Ω) kéo dây B xuống GND [4], [5].

Xét riêng mạng điện trở trên Node khi bỏ qua dòng vào của bộ thu, dòng chạy theo vòng 3,3 V → R8 → A → R9 → B → R10 → GND được tính:

$$
I_{\mathrm{bias}} = \frac{V_{\mathrm{CC}}}{R_8 + R_9 + R_{10}} = \frac{3{,}3}{330 + 120 + 330} \approx 4{,}23\,\mathrm{mA}\tag{3-26}
$$

Chênh lệch điện áp chờ giữa hai dây A và B trên điện trở kết thúc R9 là:

$$
V_{\mathrm{AB,chờ}} = I_{\mathrm{bias}} R_9 = 4{,}23 \times 10^{-3} \times 120 \approx 0{,}508\,\mathrm{V}\tag{3-27}
$$

Khi nối hoàn chỉnh với module MAX3485CSA+ ở phía Gateway (có sẵn điện trở kết thúc 120 Ω ký hiệu `121` và cặp trở phân cực 4,7 kΩ ký hiệu `472`), các điện trở mắc song song trên bus cho giá trị tương đương $R_{\mathrm{up,eq}} = R_{\mathrm{down,eq}} = 330\,\Omega \parallel 4700\,\Omega \approx 308{,}4\,\Omega$ và $R_{\mathrm{T,eq}} = 120\,\Omega \parallel 120\,\Omega = 60\,\Omega$. Dòng chờ và chênh áp chờ toàn bus khi đó là:

$$
I_{\mathrm{bias,bus}} = \frac{3{,}3}{308{,}4 + 60 + 308{,}4} \approx 4{,}88\,\mathrm{mA}, \qquad V_{\mathrm{AB,chờ,bus}} = I_{\mathrm{bias,bus}} R_{\mathrm{T,eq}} \approx 0{,}293\,\mathrm{V}
$$

*Nhận xét:* Cả khi xét riêng Node (~0,508 V) lẫn khi nối hoàn chỉnh với Gateway (~0,293 V), chênh áp chờ đều lớn hơn ngưỡng tối thiểu +0,2 V của MAX3485, giúp giữ đường truyền ổn định ở mức logic 1 khi rảnh [4], [5].

Bên cạnh đó, tụ gốm C16 (100 nF) được đặt sát chân nguồn U5 để lọc nhiễu cao tần, còn cầu đấu J2 loại 3 cực bước 5 mm dùng để kết nối cáp A, B và GND. Các linh kiện R7, R8, R10 và C16 dùng vỏ 0805 để bố trí gọn quanh U5.

## 3.3.2. Thiết kế sơ đồ nguyên lý Gateway

Tại phía Gateway, hệ thống sử dụng bo ESP32 DevKit V1 kết hợp với module thu phát RS-485 MAX3485 để tiếp nhận dữ liệu đo từ Node rồi chuyển tiếp lên máy tính qua cổng USB. Sơ đồ kết nối giữa các thiết bị được thể hiện trên Hình 3.12.

![Sơ đồ kết nối ESP32 DevKit V1, module MAX3485 và cầu đấu Gateway](hinh_chuong_3/3_12_gateway_max3485_esp32_devkit_v1.png)

*Hình 3.12. Sơ đồ kết nối các linh kiện tại Gateway.*

Bo ESP32 DevKit V1 nhận nguồn 5 V từ laptop qua cáp USB Micro-B, đồng thời truyền dữ liệu lên máy tính qua cầu USB–UART tích hợp trên bo [11]. Module MAX3485CSA+ lấy nguồn 3,3 V từ bo ESP32 DevKit V1 và giao tiếp qua kênh UART2, với chân GPIO21 điều khiển chiều truyền nhận [12]. Sơ đồ nối chân được tổng hợp trong Bảng 3.14.

*Bảng 3.14. Kết nối chân giữa ESP32 DevKit V1 và module MAX3485CSA+ tại Gateway.*

| Chân ESP32 DevKit V1 | Chân module MAX3485CSA+ | Chức năng |
| --- | --- | --- |
| 3V3 | VCC | Cấp nguồn 3,3 V |
| GND | GND | Nối mass chung |
| GPIO16 (RX2) | TXD | Nhận dữ liệu từ bus RS-485 |
| GPIO17 (TX2) | RXD | Phát dữ liệu lên bus RS-485 |
| GPIO21 | EN | Chọn chiều nhận (EN = 0) / phát (EN = 1) |

Phía bus RS-485, module MAX3485CSA+ đã hàn sẵn điện trở kết thúc 120 Ω (ký hiệu 121) và cặp trở phân cực chờ 4,7 kΩ (ký hiệu 472), kết hợp cùng mạng điện trở trên Node tạo chênh áp chờ toàn bus khoảng 0,293 V như đã tính ở mục 3.3.1.5. Cầu đấu 3 cực bước 5 mm dùng để cố định các dây A, B và GND của cáp RBTF-2P22L2 nối giữa Gateway và Node [5].

# 3.4. Thiết kế PCB trên Altium Designer

## 3.4.1. Hoàn thiện sơ đồ nguyên lý và chuyển sang PCB

Sau khi hoàn thiện sơ đồ nguyên lý của năm khối Node, chọn **Project → Validate PCB Project** để Altium rà soát các kết nối và phát hiện lỗi trên sơ đồ. [31]

![Tổng quan dự án PCB_DATN và sơ đồ nguyên lý](hinh_chuong_3/3_13_du_an_anh_nguoi_dung.png)

*Hình 3.13. Tổng quan dự án và sơ đồ nguyên lý PCB Node trên Altium Designer.*

Mở bảng **Messages** để xem kết quả kiểm tra sơ đồ. Xử lý các mục **Error** trước khi cập nhật PCB. Các mục **Warning** dùng để nhắc rà soát, chẳng hạn cảnh báo linh kiện lệch lưới. Sau khi hết **Error**, có thể cập nhật PCB nếu đã đối chiếu các cảnh báo còn lại và xác nhận các kết nối vẫn đúng theo thiết kế. [31]

![Bảng Messages sau khi kiểm tra sơ đồ nguyên lý Node](hinh_chuong_3/3_14_messages_kiem_tra_so_do.png)

*Hình 3.14. Bảng Messages sau khi kiểm tra sơ đồ nguyên lý Node.*

Sau khi kiểm tra bảng **Messages**, chọn **Design → Update PCB Document**. Kiểm tra danh sách thay đổi bằng **Validate Changes**, rồi chọn **Execute Changes** để chuyển linh kiện và kết nối sang PCB. Tiếp theo, bố trí linh kiện và đi dây trên bo. [32]


## 3.4.2. Thiết lập luật thiết kế

Sau khi chuyển linh kiện và kết nối sang PCB Node, thiết lập các luật trong bảng **PCB Rules and Constraints Editor** để kiểm soát việc đi dây và kiểm tra các kích thước liên quan đến gia công. Các giá trị được chọn theo khả năng gia công PCB hai lớp, đồng 1 oz của JLCPCB và không gian đi dây thực tế trên bo. [Thông số gia công JLCPCB](https://jlcpcb.com/capabilities/Capabilities).

- **Khoảng cách giữa các đường đồng (Clearance):** Chọn 0,254 mm (10 mil) làm khoảng hở chung giữa các đối tượng đồng khác mạng. Với đường mạch trên PCB hai lớp, đồng 1 oz, JLCPCB công bố khoảng hở tối thiểu 0,10 mm. Chọn 0,254 mm để chừa khoảng dự phòng cho sai lệch khi gia công, giúp giảm nguy cơ hai đường đồng khác mạng bị chạm nhau.

![Luật Clearance](hinh_chuong_3/3_15_rule_clearance.png)

*Hình 3.15. Khoảng cách giữa các đường đồng.*

- **Độ rộng đường mạch chung (Width_1):** Chọn 0,254 mm (10 mil) làm độ rộng đường mạch thông thường trên cả hai lớp. Ở các vùng có đủ chỗ đi dây, mức này giữ đường đồng rộng hơn giới hạn gia công 0,10 mm và dễ áp dụng đồng nhất trên bo.

![Luật Width_1](hinh_chuong_3/3_16_rule_width.png)

*Hình 3.16. Độ rộng đường mạch trên hai lớp đồng.*

- **Độ rộng đường mạch gần U2 (With_U2_ESCAPE):** U2 dùng vỏ LQFP-48 với bước chân 0,50 mm (khoảng cách từ tâm chân này đến tâm chân kế bên). Khi nhiều đường mạch tỏa ra từ các pad sát nhau, thu độ rộng từ 0,254 mm (10 mil) xuống tối thiểu 0,127 mm (5 mil) giúp mỗi đoạn dây chiếm ít hơn 0,127 mm bề ngang, tạo thêm chỗ để giữ khoảng hở với đường đồng bên cạnh. Mức 0,127 mm vẫn cao hơn giới hạn gia công 0,10 mm. Luật này chỉ áp dụng trong vùng U2_ESCAPE trên lớp đồng trên, với độ rộng ưu tiên vẫn là 0,254 mm. [2]

![Luật With_U2_ESCAPE](hinh_chuong_3/3_17_rule_u2_escape.png)

*Hình 3.17. Độ rộng đường mạch trong vùng U2_ESCAPE.*

- **Kích thước via (RoutingVias):** Trên PCB, via có đường kính ngoài 0,60 mm và đường kính lỗ 0,30 mm. Hai đường kính chênh nhau 0,30 mm, lớn hơn mức chênh 0,15 mm mà JLCPCB khuyến nghị. Phần đồng bao quanh lỗ giúp duy trì kết nối giữa hai lớp nếu mũi khoan lệch nhẹ.

![Luật RoutingVias](hinh_chuong_3/3_18_rule_via.png)

*Hình 3.18. Đường kính ngoài và đường kính lỗ via.*

- **Bề rộng dải chống hàn (Minimum Solder Mask Sliver):** Đặt dải chống hàn giữa hai cửa mở tối thiểu 0,10 mm theo mức JLCPCB công bố cho lớp chống hàn trên PCB đồng 1 oz, màu xanh lá. Dải này ngăn cách các pad liền kề và giúp hạn chế cầu thiếc khi hàn.

![Luật Minimum Solder Mask Sliver](hinh_chuong_3/3_19_rule_mask_sliver.png)

*Hình 3.19. Bề rộng dải chống hàn giữa hai cửa mở.*

- **Khoảng cách từ lớp in chữ đến pad (Silk To Solder Mask Clearance):** Chọn 0,254 mm (10 mil) từ lớp in chữ đến phần đồng lộ của pad, cao hơn mức tối thiểu 0,15 mm của JLCPCB. Khoảng hở bổ sung giúp chữ và ký hiệu cách vùng cần hàn.

![Luật Silk To Solder Mask Clearance](hinh_chuong_3/3_20_rule_silkscreen.png)

*Hình 3.20. Khoảng cách từ lớp in chữ đến phần đồng lộ của pad.*

## 3.4.3. Bố trí, đi dây và đổ đồng

Sau khi bố trí linh kiện và đi dây, đổ đồng trên hai lớp của PCB Node. Trong Altium Designer, vùng đổ đồng lớp trên (màu đỏ) nối với nguồn 3V3, còn vùng đổ đồng lớp dưới (màu xanh dương) nối với GND. Hai hình tiếp theo là mô hình 3D nhìn từ mặt trên và mặt dưới của bo.

![Lớp đồng trên PCB Node](hinh_chuong_3/3_21_pcb_node_top_copper.png)

*Hình 3.21. Lớp đồng trên của PCB Node sau khi đổ đồng.*

![Lớp đồng dưới PCB Node](hinh_chuong_3/3_22_pcb_node_bottom_copper.png)

*Hình 3.22. Lớp đồng dưới của PCB Node sau khi đổ đồng.*

![Mặt trên mô hình 3D PCB Node](hinh_chuong_3/3_23_pcb_node_top_3d.png)

*Hình 3.23. Mặt trên mô hình 3D của PCB Node trong Altium Designer.*

![Mặt dưới mô hình 3D PCB Node](hinh_chuong_3/3_24_pcb_node_bottom_3d.png)

*Hình 3.24. Mặt dưới mô hình 3D của PCB Node trong Altium Designer.*

## 3.4.4. Xuất tệp Gerber, NC Drill và đặt gia công PCB tại JLCPCB

Từ PCB hoàn chỉnh, xuất Gerber để mô tả các lớp mạch và đường bao bo. Tiếp theo, xuất NC Drill để cung cấp vị trí và kích thước các lỗ khoan.

![Bộ tệp Gerber và NC Drill của PCB Node](hinh_chuong_3/3_25_pcb_node_gerber_nc_drill.png)

*Hình 3.25. Bộ tệp Gerber và NC Drill của PCB Node.*

- **Gerber:** Top Layer và Bottom Layer mô tả hai lớp đồng. Top Solder Mask và Bottom Solder Mask xác định các vùng chừa đồng để hàn. Top Overlay chứa chữ và ký hiệu mặt trên. Mechanical Layer 2 chứa đường bao dùng để cắt PCB.
- **NC Drill:** RoundHoles-NonPlated chứa lỗ tròn không mạ, chẳng hạn lỗ bắt vít. RoundHoles-Plated chứa lỗ tròn có mạ, gồm các via và lỗ chân linh kiện tương ứng. SlotHoles-Plated chứa lỗ rãnh có mạ, chẳng hạn các lỗ chân giắc nguồn.

Sau khi xuất Gerber và NC Drill, tải bộ tệp lên JLCPCB và chọn thông số gia công. 

![Giao diện chọn thông số gia công PCB trên JLCPCB](hinh_chuong_3/3_26_dat_pcb_node_jlcpcb.png)

*Hình 3.26. Giao diện cấu hình gia công PCB trên JLCPCB.*

- **Vật liệu và kích thước:** Chọn FR-4 TG135, hai lớp, dày 1,6 mm, đồng ngoài 1 oz. Kích thước bo nhận diện từ Gerber là 71,63 × 48,19 mm.
- **Số lượng và cách giao:** Chọn 5 bo cùng một thiết kế, giao từng bo rời (Single PCB). Nhóm sản phẩm là Industrial/Consumer electronics.
- **Hoàn thiện bề mặt:** Lớp chống hàn màu xanh lá, chữ in màu trắng và bề mặt pad phủ OSP để bảo vệ phần đồng lộ trước khi hàn.
- **Via và đường bao:** Chọn phủ chống hàn lên via (Tented) và nhóm lỗ via tối thiểu 0,30 mm, phù hợp với kích thước lỗ via đã thiết kế. Dung sai đường bao chọn mức thường ±0,2 mm.
- **Kiểm tra và lắp ráp:** Chọn Flying Probe Fully Test để kiểm tra hở mạch và chập mạch trên PCB trần. Đơn đặt hàng gồm bo trần, phần hàn linh kiện được thực hiện sau khi nhận bo.

# 3.5. Kết quả gia công và lắp ráp PCB

## 3.5.1. PCB trần nhận từ JLCPCB

Bo nhận từ JLCPCB là PCB trần trước khi gắn linh kiện. Hai ảnh ghi lại mặt trên và mặt dưới của bo sau gia công.

![Mặt trên PCB trần nhận từ JLCPCB](hinh_chuong_3/3_27_pcb_node_bare_top.png)

*Hình 3.27. Mặt trên PCB trần nhận từ JLCPCB.*

![Mặt dưới PCB trần nhận từ JLCPCB](hinh_chuong_3/3_28_pcb_node_bare_bottom.png)

*Hình 3.28. Mặt dưới PCB trần nhận từ JLCPCB.*

## 3.5.2. Bo mạch sau khi hàn lắp

Các ảnh dưới đây ghi lại bo Node và Gateway sau khi hàn lắp linh kiện. Ảnh mặt trên cho thấy vị trí linh kiện và đầu nối, còn ảnh mặt dưới cho thấy các mối hàn xuyên lỗ.

![Mặt trên bo Node sau khi hàn lắp](hinh_chuong_3/3_29_bo_node_mat_tren.png)

*Hình 3.29. Mặt trên bo Node sau khi hàn lắp.*

![Mặt dưới bo Node sau khi hàn lắp](hinh_chuong_3/3_30_bo_node_mat_duoi.png)

*Hình 3.30. Mặt dưới bo Node sau khi hàn lắp.*

Gateway gồm bo ESP32 DevKit V1, module MAX3485 và cầu đấu ba cực, được hàn lên bo mạch đục lỗ. Cách lắp này tận dụng các bo có sẵn, tiết kiệm chi phí gia công một PCB riêng cho Gateway.

![Mặt trên bo Gateway sau khi hàn lắp](hinh_chuong_3/3_31_bo_gateway_mat_tren.png)

*Hình 3.31. Mặt trên bo Gateway sau khi hàn lắp.*

![Mặt dưới bo Gateway sau khi hàn lắp](hinh_chuong_3/3_32_bo_gateway_mat_duoi.png)

*Hình 3.32. Mặt dưới bo Gateway sau khi hàn lắp.*

## 3.5.3. Kế hoạch kiểm thử phần cứng

Sau khi hoàn thiện hàn lắp bo mạch mẫu, quá trình kiểm thử và xác thực phần cứng được triển khai theo 4 cấp độ từ dưới lên:

1. **Kiểm thử cấp mạch/linh kiện (Unit Testing):** Kiểm tra nguội (đo thông mạch, kiểm tra ngắn mạch giữa +5V, 3V3 và GND) và kiểm tra nóng (*Power-up test* đo điện áp 3,3 V tại U1 trước khi nạp chương trình).
2. **Kiểm thử tích hợp khối (Integration Testing):** Kiểm tra BIAS_1V65 ở mức 1,65 V, tín hiệu dòng tại PA0 nằm trong dải ADC và điện áp quang tại PA1 tăng rồi giảm theo xung sáng. Khi bus RS-485 rảnh, kiểm tra chênh áp A–B đạt ít nhất +0,2 V.
3. **Kiểm thử hệ thống (System Testing):** Nạp firmware cho STM32F103C8T6 và ESP32 DevKit V1, kết nối hoàn chỉnh Node–Gateway–Laptop để kiểm tra khả năng thu thập dữ liệu và truyền nhận liên tục.
4. **Kiểm định và hiệu chuẩn (Acceptance):** Hiệu chuẩn ngưỡng dòng–quang trong điều kiện phòng thí nghiệm. Giai đoạn sau dự kiến đối chiếu bố trí linh kiện, bề rộng và khoảng cách đường đồng với tiêu chuẩn thiết kế mạch in của IPC. Đánh giá tương thích điện từ (EMC) bằng cách đo nhiễu điện từ (EMI) do bo phát ra và kiểm tra bo có hoạt động đúng khi chịu nhiễu từ bên ngoài hay không. Nếu thương mại hóa, xem xét điều kiện gắn dấu CE tại EU và quy định của Ủy ban Truyền thông Liên bang Hoa Kỳ (FCC).

Quy trình đo kiểm, số liệu thực nghiệm và đánh giá kết quả trong điều kiện phòng thí nghiệm được trình bày chi tiết ở **Chương 5**. Các hạng mục kiểm định theo chuẩn IPC, EMI/EMC, CE và FCC được định hướng cho giai đoạn phát triển tiếp theo, chưa triển khai trong phạm vi đồ án.

# 3.6. Kết luận chương 3

Chương 3 đã hoàn thành việc tính toán sơ đồ nguyên lý, thiết kế mạch in hai lớp trên Altium Designer và gia công, hàn lắp hoàn chỉnh hai bo mạch Node và Gateway. Đánh giá mức độ đáp ứng yêu cầu thiết kế:

- **Phần đạt:** Phần cứng đáp ứng đầy đủ các khối chức năng đề ra, gồm khối nguồn hạ áp 5 V xuống 3,3 V ổn định (dòng cực đại ước tính khoảng 115,4 mA, nhiệt độ mối nối U1 khoảng 51,6 °C), khối xử lý STM32F103C8T6 thu nhận đồng thời hai kênh dòng–quang và khối truyền thông RS-485 (chênh áp chờ toàn bus khoảng 0,293 V > +0,2 V) kết nối về Gateway ESP32 DevKit V1. Hai bo mạch đã vượt qua kiểm tra lỗi thiết kế cơ bản (DRC) và được hàn lắp hoàn chỉnh, sẵn sàng cho giai đoạn lập trình và đo kiểm.
- **Phần chưa đạt và hướng khắc phục:**
  - *Nguyên nhân:* Giá trị một số linh kiện thụ động ở khâu đo ($R_2 = 150\,\Omega$, $R_6 = 10\,\mathrm{k\Omega}$, $C_{15} = 100\text{ pF}$, lọc RC $1\,\mathrm{k\Omega}/10\text{ nF}$) hiện mới dựa trên tính toán lý thuyết, chưa có số liệu đối chiếu từ dạng xung chớp hồ quang thực tế. Bên cạnh đó, do hạn chế về điều kiện gia công nhiều phiên bản PCB để thử nghiệm đối chứng và chưa đánh giá chuyên sâu theo tiêu chuẩn IPC cũng như EMI/EMC, nên mức độ tối ưu của việc chọn linh kiện, bố trí và đi dây đối với tín hiệu xung nhanh ở phiên bản đầu tiên vẫn chưa được kiểm chứng đầy đủ.
  - *Hướng khắc phục:* Do không có điều kiện gia công lại mạch in trong phạm vi đồ án, hệ thống khắc phục trên phần cứng hiện tại bằng cách hiệu chỉnh linh hoạt độ nhạy và ngưỡng phát hiện thông qua thuật toán xử lý số ở **Chương 4**, đồng thời kiểm chứng đáp ứng thực tế của mạch ở **Chương 5**. Việc đo dạng són xung hồ qguang bằng máy hiện sóng để tối ưu lại linh kiện khâu đo và rà soát bố trí, đi dây theo chuẩn IPC, EMI/EMC được ghi nhận làm hướng phát triển mở rộng sau đồ án.

# Tài liệu tham khảo Chương 3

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
