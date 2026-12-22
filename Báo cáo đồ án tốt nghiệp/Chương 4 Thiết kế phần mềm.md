Node lấy mẫu tín hiệu dòng điện và ánh sáng từ hai mạch đo ở Chương 3, sau đó xét điều kiện cảnh báo dựa trên cả hai tín hiệu. Qua RS-485, Node gửi bản tin đo và bản tin cảnh báo đến Gateway để chuyển lên máy tính theo dõi và lưu lại.

# 4.1. Yêu cầu thiết kế phần mềm

Bảng 4.1 tổng hợp các yêu cầu đối với phần mềm, từ thu tín hiệu đo đến hiển thị và lưu kết quả. Mỗi yêu cầu đi kèm phương thức xác nhận khi kiểm thử [37].

*Bảng 4.1. Yêu cầu thiết kế, phương thức xác nhận và kết quả cần đạt.*

| Tính năng             | Yêu cầu thiết kế                                         | Phương thức xác nhận                                                                           | Kết quả cần đạt                                              |
| --------------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Lấy mẫu               | Node thu một mẫu dòng và một mẫu quang trong mỗi lượt.   | Dùng máy hiện sóng kiểm tra tần số lấy mẫu. Kiểm số mẫu từng kênh trong bản ghi trên máy tính. | Hai kênh được lấy mẫu đúng tần số, đủ mẫu và đúng thứ tự.    |
| Đo dòng điện          | Tính giá trị hiệu dụng (RMS) của dòng qua tải.           | So kết quả Node báo với số chỉ của đồng hồ VOM ở thang đo dòng điện xoay chiều.                | Sai số nằm trong giới hạn thử nghiệm.                        |
| Nhận xung sáng        | Ghi thời điểm và độ rộng của xung sáng hợp lệ.           | Chiếu xung LED và đối chiếu kết quả với dạng sóng trên máy hiện sóng.                          | Mỗi xung hợp lệ được ghi một lần, đúng thời điểm và độ rộng. |
| Cảnh báo              | Phát cảnh báo khi đủ điều kiện dòng và quang.            | Dùng tải thử và LED để tạo từng điều kiện riêng rồi thử kết hợp. Xem cảnh báo trên máy tính.   | Cảnh báo xuất hiện đúng ở các ca đủ điều kiện.               |
| Truyền và lưu dữ liệu | Gateway chuyển bản tin đo và bản tin sự kiện từ Node đến máy tính để lưu. | Dùng phần mềm trên máy tính thu dữ liệu qua USB và so với bản tin Node gửi. | Máy tính lưu đủ và đúng các bản tin hợp lệ. |
| Giám sát IoT          | Hiển thị số liệu và cảnh báo qua mạng.                   | Ngắt rồi khôi phục Wi-Fi hoặc máy chủ MQTT. So dashboard và số thứ tự bản tin ghi qua USB.   | USB tiếp tục ghi. Dashboard báo mất cập nhật rồi hiển thị đúng dữ liệu mới. |

Các yêu cầu về thu nhận tín hiệu, cảnh báo và giám sát ở Bảng 4.1 được cụ thể hóa trong kiến trúc Node–Gateway ở mục 4.2. Kiến trúc này xác định nhiệm vụ của từng thiết bị và đường đi của dữ liệu, làm cơ sở cho thiết kế chi tiết, lập trình và kiểm thử ở các mục sau.

# 4.2. Kiến trúc phần mềm Node–Gateway

Phần mềm trên Node và Gateway được tổ chức theo mẫu kiến trúc phân lớp (*Layers*) do Buschmann và cộng sự trình bày trong sách *Pattern-Oriented Software Architecture, Volume 1*, xuất bản năm 1996 [49]. Phần mềm của mỗi thiết bị gồm ba lớp: giao tiếp phần cứng, xử lý và truyền dữ liệu, và ứng dụng. Cách phân chia này tách logic ứng dụng khỏi thao tác với ngoại vi và xử lý bản tin. Có thể dùng mẫu dòng điện và tín hiệu quang để kiểm thử thuật toán cảnh báo trên Node, hoặc dùng khung dữ liệu thử để kiểm tra khâu tiếp nhận bản tin trên Gateway.

Ở Node, lớp giao tiếp phần cứng lấy mẫu tín hiệu từ mạch đo dòng và mạch đo quang. Lớp xử lý và truyền dữ liệu ghép hai mẫu theo từng lượt đo rồi đưa lên lớp ứng dụng. Tại đây, Node tính dòng hiệu dụng và phối hợp tín hiệu dòng với xung sáng để quyết định cảnh báo.

Kết quả đo và sự kiện từ lớp ứng dụng đi xuống lớp xử lý và truyền dữ liệu để đóng thành bản tin. Lớp giao tiếp phần cứng của Node gửi bản tin qua RS-485 sang lớp tương ứng ở Gateway.

Ở Gateway, bản tin đi từ lớp giao tiếp phần cứng lên lớp xử lý để kiểm tra. Lớp ứng dụng nhận bản tin hợp lệ rồi giao lại cho các lớp bên dưới để chuyển tiếp đến máy tính qua USB và đến giao diện IoT khi kết nối mạng sẵn sàng.

Cách phân công này cho phép Node phát hiện và quyết định cảnh báo ngay tại nơi đo, kể cả khi đường giám sát qua mạng bị gián đoạn. Trong thời gian đó, Gateway vẫn chuyển bản tin qua USB để máy tính lưu số liệu và sự kiện.

```mermaid
block-beta
    columns 4
    space N["Node STM32F103C8T6"] space G["Gateway ESP32 DevKit V1"]
    LA["Lớp ứng dụng"] NA["Đánh giá tín hiệu đo<br/>và quyết định cảnh báo"] space GA["Chuyển bản tin để<br/>lưu số liệu và giám sát"]
    space:4
    LP["Lớp xử lý và<br/>truyền dữ liệu"] NP["Chuẩn bị dữ liệu đo<br/>và tạo bản tin"] space GP["Kiểm tra bản tin nhận được"]
    space:4
    LH["Lớp giao tiếp<br/>phần cứng"] NH["Thu tín hiệu dòng và quang<br/>Gửi bản tin đo và bản tin sự kiện<br/>đến Gateway"] R<["RS-485"]>(right) GH["Nhận bản tin từ Node<br/>Chuyển tiếp qua USB và Wi-Fi"]
    space:4
    space IN["Đầu vào<br/>Tín hiệu dòng và quang"] space OUT["Đầu ra<br/>USB → Máy tính ghi số liệu<br/>Wi-Fi → Giao diện IoT"]

    IN --> NH
    NH <--> NP
    NP <--> NA
    GH <--> GP
    GP <--> GA
    GH --> OUT

    classDef heading fill:#334155,color:#fff,stroke:#334155
    classDef app fill:#eff6ff,color:#0f172a,stroke:#60a5fa
    classDef data fill:#ecfdf5,color:#0f172a,stroke:#6ee7b7
    classDef hardware fill:#fff7ed,color:#0f172a,stroke:#fdba74
    classDef external fill:#f1f5f9,color:#0f172a,stroke:#94a3b8
    class N,G heading
    class LA,NA,GA app
    class LP,NP,GP data
    class LH,NH,GH hardware
    class IN,OUT external
```

*Hình 4.1. Kiến trúc Node–Gateway theo mẫu Layers.*

Mũi tên hai chiều giữa các lớp trong Hình 4.1 biểu diễn hướng truyền dữ liệu trong từng thiết bị.

Hệ thống Node–Gateway sử dụng kiến trúc Super Loop thay vì FreeRTOS do luồng xử lý tuần tự, ít tác vụ và không tranh chấp tài nguyên. FreeRTOS là hệ điều hành thời gian thực phổ biến trên vi điều khiển, phù hợp khi hệ thống có nhiều tác vụ chạy đồng thời cần lập lịch và đồng bộ [50]. Ngược lại, Super Loop chạy các bước lần lượt trong một vòng lặp mà không cần bộ lập lịch, nên đáp ứng đủ yêu cầu của hệ thống mà gọn hơn, không tốn thêm bộ nhớ và độ phức tạp cho lập lịch.

*Bảng 4.2. Lựa chọn cách tổ chức chương trình cho Node và Gateway.*

| Thiết bị | Phương án | Lý do lựa chọn |
|---|---|---|
| Node | Super Loop kết hợp ngắt | Việc lấy mẫu do phần cứng ngoại vi đảm nhiệm và báo ngắt khi có dữ liệu mới. Vòng lặp chính chỉ xử lý tín hiệu và xét điều kiện cảnh báo lần lượt trên dữ liệu đó. Các bước nối tiếp nhau trên cùng một luồng dữ liệu, không tranh chấp tài nguyên nên phù hợp với Super Loop. |
| Gateway | Super Loop | Hai tác vụ đưa dữ liệu ra là lưu về máy tính và giám sát qua mạng đều ngắn. Phần truyền qua mạng do thư viện đảm nhiệm, vòng lặp chỉ bàn giao bản tin rồi quay lại nhận dữ liệu từ Node. Hai tác vụ không tranh chấp tài nguyên nên không cần cơ chế đồng bộ của RTOS; khi mạng gián đoạn, Gateway vẫn nhận bản tin và lưu về máy tính. |

# 4.3. Tổ chức phần mềm

## 4.3.1. Môi trường phát triển

Phần mềm cho cả Node và Gateway được phát triển trên Visual Studio Code (VS Code) kết hợp tiện ích PlatformIO IDE để cấu hình bo mạch, quản lý thư viện, biên dịch, nạp firmware và theo dõi cổng nối tiếp [52], [53].

![Logo Visual Studio Code và PlatformIO](hinh_chuong_4/4_02_vs_code_platformio.png)

*Hình 4.2. Biểu trưng Visual Studio Code và PlatformIO.* [51], [52]

## 4.3.2. Cấu hình PlatformIO

Tệp `platformio.ini` dùng để khai báo cách biên dịch và nạp chương trình cho Node và Gateway, gồm các thông số trong Bảng 4.3.

*Bảng 4.3. Cấu hình biên dịch và nạp firmware của Node và Gateway.*

| Thuộc tính | `[env:node]` | `[env:gateway]` | Ý nghĩa |
|---|---|---|---|
| `platform` | `ststm32` | `espressif32` | Nền tảng vi điều khiển |
| `board` | `bluepill_f103c8` | `esp32dev` (ESP32 DevKit V1) | Mã bo mạch đích |
| `framework` | `arduino` | `arduino` | Bộ thư viện lập trình |
| Cách nạp | `upload_protocol = stlink` | Nạp qua cổng USB của bo | Giao thức nạp firmware |
| `monitor_speed` | 115200 baud | 115200 baud | Tốc độ cổng nối tiếp trong Serial Monitor |
| `build_src_filter` | `-<*> +<node/> +<common/>` | `-<*> +<gateway/> +<common/>` | Thư mục mã được biên dịch |

Gateway mở cổng UART0 nối với bộ chuyển USB–UART ở 115200 baud, nên `monitor_speed` phải đặt cùng tốc độ để máy tính đọc đúng dữ liệu. Đường RS-485 được cấu hình riêng trong `config.h` ở cả hai đầu và cũng dùng 115200 baud, 8N1. Theo (4-14), một khung dài tối đa 128 byte truyền hết khoảng 11,1 ms, chiếm khoảng 11% chu kỳ gửi bản tin đo 100 ms. Nếu dùng 9600 baud, khung cùng kích thước mất khoảng 133 ms, dài hơn một chu kỳ báo cáo. Mức 115200 baud chừa thời gian trên đường truyền để gửi thêm bản tin cảnh báo.

## 4.3.3. Các tệp mã nguồn

Toàn bộ mã nguồn được tổ chức trong thư mục `src/` theo ba phần riêng biệt gồm `node/`, `gateway/` và `common/`, như sơ đồ cây dưới đây (Hình 4.3).

```text
platformio.ini
src/
├── node/
│   ├── main.cpp
│   ├── config.h
│   ├── sampling.h / sampling.cpp
│   ├── current.h / current.cpp
│   ├── optical.h / optical.cpp
│   ├── arc_detection.h / arc_detection.cpp
│   └── rs485_tx.h / rs485_tx.cpp
├── common/
│   └── protocol.h / protocol.cpp
└── gateway/
    ├── main.cpp
    ├── config.h
    ├── rs485_rx.h / rs485_rx.cpp
    ├── usb_output.h / usb_output.cpp
    └── mqtt_link.h / mqtt_link.cpp
```

*Hình 4.3. Cây thư mục mã nguồn của Node và Gateway.*

*Bảng 4.4. Vai trò của các tệp mã nguồn.*

| Thư mục | Tệp | Vai trò |
|---|---|---|
| `src/node/` | `main.cpp` | Điều phối vòng lặp chính của Node |
| `src/node/` | `config.h` | Khai báo chân và tham số Node |
| `src/node/` | `sampling.h` / `sampling.cpp` | Lấy mẫu dòng–quang qua ADC1, DMA và TIM3 |
| `src/node/` | `current.h` / `current.cpp` | Tính dòng tức thời và RMS |
| `src/node/` | `optical.h` / `optical.cpp` | Thu nền và nhận xung quang |
| `src/node/` | `arc_detection.h` / `arc_detection.cpp` | Phối hợp dòng–quang để xét cảnh báo |
| `src/node/` | `rs485_tx.h` / `rs485_tx.cpp` | Xếp hàng và phát bản tin RS-485 |
| `src/common/` | `protocol.h` / `protocol.cpp` | Đóng gói bản tin tại Node và kiểm tra bản tin bằng mã kiểm lỗi CRC tại Gateway |
| `src/gateway/` | `main.cpp` | Điều phối vòng lặp chính của Gateway |
| `src/gateway/` | `config.h` | Khai báo chân và tham số Gateway |
| `src/gateway/` | `rs485_rx.h` / `rs485_rx.cpp` | Nhận và kiểm tra khung RS-485 |
| `src/gateway/` | `usb_output.h` / `usb_output.cpp` | Chuyển bản tin hợp lệ qua USB |
| `src/gateway/` | `mqtt_link.h` / `mqtt_link.cpp` | Duy trì Wi-Fi và gửi bản tin qua MQTT |

Trong mỗi khối, tệp `.h` khai báo kiểu dữ liệu và tên hàm để các tệp khác gọi, còn tệp `.cpp` chứa phần cài đặt thuật toán.

## 4.3.4. Định dạng bản tin

Node gửi hai loại bản tin qua RS-485. Bản tin `M` chứa số liệu đo định kỳ, còn bản tin `E` ghi một sự kiện cảnh báo. Node và Gateway dùng chung `protocol.h` và `protocol.cpp` để thống nhất thứ tự các trường.

Mỗi bản tin là một dòng ASCII, các trường cách nhau bằng dấu phẩy. Sau dữ liệu là dấu `*`, mã kiểm lỗi CRC và ký tự xuống dòng (LF). Một khung dài tối đa 128 byte, tính cả LF.

```text
M,node,seq,t_mau_us,rms_mA,dinh_quang_mV,co*CRC
E,node,seq,t_qd_us,t_I_us,t_Q_us,do_rong_us,dinh_quang_mV,co*CRC
```

*Bảng 4.5. Các trường của bản tin đo và bản tin sự kiện.*

| Trường | Có trong | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| `M`, `E` | Cả hai | `Loai` (`char`) | Ký tự đầu dòng cho biết loại bản tin. |
| `node` | Cả hai | `uint16_t` | Mã của Node gửi bản tin. |
| `seq` | Cả hai | `uint32_t` | Số thứ tự khung đã phát, dùng để đối chiếu khi thiếu bản tin. |
| `t_mau_us` | `M` | `uint64_t` | Thời điểm của mẫu cuối dùng để tính dòng RMS (µs). |
| `rms_mA` | `M` | `uint32_t` | Dòng RMS (mA). |
| `t_qd_us` | `E` | `uint64_t` | Thời điểm Node quyết định cảnh báo (µs). |
| `t_I_us` | `E` | `uint64_t` | Mốc mẫu dòng đạt ngưỡng được ghép với xung quang (µs). |
| `t_Q_us` | `E` | `uint64_t` | Mốc cạnh lên của xung quang (µs). |
| `do_rong_us` | `E` | `uint32_t` | Độ rộng xung quang (µs). |
| `dinh_quang_mV` | Cả hai | `uint32_t` | Đỉnh điện áp quang so với nền (mV). Bản tin `M` lấy đỉnh trong kỳ báo cáo, còn `E` lấy đỉnh của xung đã xác nhận. |
| `co` | Cả hai | `uint8_t` | Cờ chất lượng. Bit 0 báo kênh dòng chạm biên ADC, bit 1 báo kênh quang chạm biên ADC. |
| `CRC` | Cả hai | `uint16_t` | Mã kiểm lỗi để Gateway phát hiện dữ liệu bị thay đổi khi truyền. |

Các mốc thời gian trong bản tin tính từ lúc Node bắt đầu lấy mẫu. Nhờ dùng chung mốc này, có thể đối chiếu thời điểm dòng đạt ngưỡng, cạnh lên của xung quang và thời điểm Node quyết định cảnh báo.

# 4.4. Thuật toán Node

## 4.4.1. Khởi động Node

Chương trình khởi động Node được viết trong file `src/node/main.cpp` và dùng các khai báo trong `src/node/config.h`. Trong đó, `main.cpp` cấu hình ngoại vi và bật lấy mẫu, còn `config.h` khai báo chân và tham số của Node.

```mermaid
flowchart TD
    START(["Bật nguồn và chạy khởi tạo<br/>setup()"]) --> IO[["Cấu hình chân đo và USART1, đặt RS-485 ở chiều nhận<br/>khoiTaoNode()"]]
    IO --> SAMPLE[["Bật lấy mẫu và lưu cờ cho vòng lặp<br/>batLayMau() → layMauDaBat"]]
    SAMPLE --> LOOP["Bắt đầu lượt xử lý<br/>loop()"]
    LOOP --> OK{"Đã bật lấy mẫu thành công?"}
    OK -->|Không| SKIP["Thoát lượt hiện tại, chờ lượt gọi tiếp theo"]
    SKIP --> LOOP
    OK -->|Có| READ[["Đọc khối mẫu và trả trạng thái<br/>layNuaBoDem() → KhoiMau, TrangThaiKhoi"]]
    READ --> VALID{"Có nhận được khối mẫu liên tục?"}
    VALID -->|Có| BASE[["Thu nền và báo khi hai kênh sẵn sàng<br/>thuNenBanDau() → thuNenXong"]]
    VALID -->|Không| LOST{"Có báo mất mẫu?"}
    LOST -->|Có| RESET[["Xóa trạng thái khối dòng, quang và cảnh báo<br/>xoaTrangThaiSauMatMau()"]]
    LOST -->|Không| READ
    RESET -->|Bắt đầu lượt đọc mới| LOOP
    BASE --> READY{"Đã có nền của cả hai kênh?"}
    READY -->|Không| READ
    READY -->|Có| RUN(["Chuyển sang vòng lặp Node"])
```

*Hình 4.4. Lưu đồ khởi động và thu nền của Node.*

1. **Khởi tạo chân đo và RS-485**

   - **Chân đo.** PA0 và PA1 đặt ở chế độ đầu vào analog để ADC1 đọc tín hiệu dòng và quang.
   - **Chân truyền thông.** PA9 phát từ USART1 đến chân DI của MAX3485. PA10 nhận dữ liệu từ chân RO. USART1 chạy ở 115200 baud, 8 bit dữ liệu, không parity, 1 bit dừng [38], [42].
   - **Chiều truyền.** Node dùng `GPIOB->BSRR` để đưa PB0 xuống mức thấp trước khi đặt chân này làm đầu ra. Khi đó, DE = 0 tắt bộ phát và /RE = 0 bật bộ thu MAX3485 [42].

2. **Bật lấy mẫu**

   - **TIM3.** `PSC` chia xung đếm xuống 1 MHz. `ARR = 99` tạo một nhịp kích ADC1 sau mỗi 100 lần đếm, tức 100 µs.
   - **ADC1.** `SQR1` và `SQR3` đặt thứ tự quét PA0 rồi PA1. `SMPR2` đặt thời gian lấy mẫu. ADC1 tự hiệu chuẩn trước khi nhận tín hiệu kích từ TIM3.
   - **DMA1.** `CPAR` lấy dữ liệu từ `ADC1->DR`. `CMAR` trỏ tới bộ đệm RAM. `CNDTR = 64` tương ứng 32 cặp mẫu, chia đều cho hai nửa đệm. DMA ghi vòng và báo ngắt khi đầy nửa đệm, đầy cả đệm hoặc có lỗi.
   - **Bắt đầu quét.** Khi ADC1 và DMA đã sẵn sàng, Node bật TIM3. Nếu xung timer không chia được xuống 1 MHz hoặc một bước hiệu chuẩn ADC1 quá 10 ms, Node báo lỗi và bỏ qua xử lý mẫu ở mỗi lượt cho tới khi khởi động lại [38].

3. **Đọc khối và thu nền**

   - **Chưa có khối mới.** Node chờ lượt đọc kế tiếp.
   - **Có báo mất mẫu.** Node hủy cửa sổ dòng đang tính, đặt lại trạng thái nhận xung và xóa các mốc cảnh báo đang chờ.
   - **Có khối liên tục.** Node thu nền dòng từ 200 mẫu (20 ms) và nền quang từ 10 000 mẫu (1 s). Các mẫu dùng để tính nền phải nằm trong biên ADC. Nền quang được thu khi ánh sáng ổn định.

4. **Chuyển sang đo và cảnh báo.** Khi đủ nền hai kênh, Node đặt mốc báo cáo đầu tiên sau 100 ms. Từ cặp mẫu kế tiếp, Node tính dòng tức thời và RMS, nhận xung quang rồi xét cảnh báo.

## 4.4.2. Lấy mẫu dòng và quang

Khối lấy mẫu dòng và quang được thực hiện trong hai file `src/node/sampling.cpp` và `src/node/sampling.h`. Trong đó, `sampling.cpp` cấu hình TIM3, ADC1 và DMA để thu mẫu, còn `sampling.h` khai báo cấu trúc cặp mẫu, khối mẫu và trạng thái trả về.

```mermaid
flowchart TD
    ENTRY(["Bắt đầu một lượt lấy mẫu<br/>Giao diện sampling.h"]) --> MODE{"Đang khởi động bộ lấy mẫu?"}
    MODE -->|Có| START[["Cấu hình ADC1, DMA, TIM3 và bật lấy mẫu<br/>batLayMau()"]]
    START --> FLAG["Trả kết quả bật lấy mẫu cho bước khởi động Node"]
    FLAG --> RET
    MODE -->|Không| SOURCE{"Có phải lượt quét ADC do TIM3 kích?"}
    SOURCE -->|Có| TRIG["TIM3 kích ADC1 đọc PA0 rồi PA1"]
    TRIG --> DMA["Ghi cặp ADC vào bộ đệm vòng<br/>boDemDma"]
    DMA --> FULL{"Đã đầy một nửa bộ đệm?"}
    FULL -->|Không| RET
    FULL -->|Có| IRQ[["Báo nửa đệm sẵn sàng cho bước đọc khối<br/>baoNuaBoDem() → nuaDemSanSang, soThuTuKhoi"]]
    IRQ --> RET
    SOURCE -->|Không| CALL[["Đọc khối mẫu khi vòng lặp yêu cầu<br/>layNuaBoDem()"]]
    CALL --> CHECK[["Đọc trạng thái DMA để kiểm tra số thứ tự khối<br/>docTrangThai() → đối chiếu soThuTuKhoiTiepTheo"]]
    CHECK --> DMAERR{"Có lỗi DMA?"}
    DMAERR -->|Có| LOST["Trả trạng thái mất mẫu"]
    DMAERR -->|Không| NEW{"Có khối mẫu mới?"}
    NEW -->|Không| EMPTY["Trả trạng thái chưa có khối"]
    NEW -->|Có| KIND{"Khối đúng thứ tự và DMA đã chuyển sang nửa đệm khác?"}
    KIND -->|Không| LOST
    KIND -->|Có| COPY["Sao chép hai kênh và gắn cờ chạm biên<br/>layNuaBoDem() → capMau, coChamBien"]
    COPY --> SAFE{"Khối vẫn nguyên sau khi sao chép?"}
    SAFE -->|Không| LOST
    SAFE -->|Có| OK["Trả khối mẫu liên tục cho xử lý dòng và quang<br/>KhoiMau → chiSoMauDau, capMau"]
    LOST --> RET
    EMPTY --> RET
    OK --> RET(["Kết thúc lượt của khối lấy mẫu"])
```

*Hình 4.5. Lưu đồ lấy mẫu dòng và quang qua sampling.h và sampling.cpp.*

1. **Bật bộ lấy mẫu.** Khi Node khởi động, chương trình cấu hình ADC1, DMA và TIM3 rồi trả kết quả khởi tạo. Với $f_s=10\,\mathrm{kHz}$, khoảng thời gian giữa hai lượt quét là [38]

   $$
   T_s=\frac{1}{f_s}=100\,\mu\mathrm{s}\tag{4-1}
   $$

   Mỗi chu kỳ dòng 50 Hz dài 20 ms và có 200 mẫu. Xung quang dài 1 ms có khoảng 10 mẫu để xác định hai cạnh.

2. **Quét và ghi mẫu.** Mỗi nhịp TIM3 kích ADC1 đọc dòng ở PA0 rồi đọc quang ở PA1. Hai lần chuyển đổi phải hoàn tất trong cùng một nhịp 100 µs. DMA lưu kết quả thành một cặp mẫu. Khi đầy một nửa bộ đệm, ngắt ghi vị trí và số thứ tự khối. Với $B=16$ cặp trong mỗi nửa, thời gian trước khi DMA quay lại vùng đệm đó là

   $$
   T_{\mathrm{đệm}}=BT_s=16\cdot100\,\mu\mathrm{s}=1{,}6\,\mathrm{ms}\tag{4-2}
   $$

3. **Kiểm tra trước khi sao chép.** Khi chương trình chính yêu cầu đọc, Node kiểm tra lỗi DMA trước rồi kiểm tra có khối mới hay chưa. Khối mới được sao chép khi đúng thứ tự và DMA đã chuyển sang nửa đệm còn lại. Mẫu có mã ADC bằng 0 hoặc 4095 được gắn cờ chạm biên.
4. **Kiểm tra lại và trả kết quả.** Node xác nhận vùng đệm còn nguyên sau khi sao chép. Với khối thứ $j$ hợp lệ, chỉ số mẫu đầu là $n_0=(j-1)B+1$. Nếu phát hiện lỗi DMA, gián đoạn số khối hoặc ghi đè trong lúc sao chép, Node báo mất mẫu để chương trình chính hủy cửa sổ RMS và xóa trạng thái nhận xung cùng các mốc phối hợp đang chờ.

Ca thử số 1 trong Bảng 4.6 kiểm tra chu kỳ quét và tính liên tục của chuỗi mẫu khi Node đang truyền bản tin. Kết quả được ghi ở mục 5.3.1.

## 4.4.3. Tính dòng tức thời và RMS

Khối tính dòng tức thời và RMS được thực hiện trong hai file `src/node/current.cpp` và `src/node/current.h`. Trong đó, `current.cpp` tích lũy mẫu và tính dòng, còn `current.h` khai báo hàm cập nhật và kiểu kết quả đo.

```mermaid
flowchart TD
    START(["Nhận mẫu dòng từ Node theo giao diện current.h<br/>capNhatDong()"]) --> BASE{"Đã có mức nền?"}
    BASE -->|Có| INST["Tính dòng tức thời cho khối cảnh báo<br/>capNhatDong() → dongTucThoiA"]
    BASE -->|Không| ADD
    INST --> ADD["Tích lũy mã ADC, bình phương và cờ chất lượng<br/>tongMa, tongBinhPhuong, coCuaSo"]
    ADD --> FULL{"Đã đủ một cửa sổ?"}
    FULL -->|Không| RET(["Trả kết quả đo về vòng lặp Node<br/>KetQuaDong"])
    FULL -->|Có| RMS[["Tính RMS cho bản tin đo và ghi mốc mẫu cuối<br/>tinhDongRms() → dongRmsA"]]
    RMS --> CLIP{"Có mẫu chạm biên?"}
    CLIP -->|Không| SAVE["Lưu nền để tính dòng tức thời ở lượt sau<br/>nenDongAdc"]
    CLIP -->|Có| RESET
    SAVE --> RESET[["Xóa phần tích lũy của cửa sổ<br/>xoaCuaSo()"]]
    RESET --> RET
```

*Hình 4.6. Lưu đồ đo dòng điện RMS.*

1. **Nhận mẫu và xác định cửa sổ đo.** Node xử lý từng mẫu dòng liên tục. Cửa sổ RMS dài $T_{cs}=20\,\mathrm{ms}$, tương ứng một chu kỳ dòng 50 Hz. Với tần số lấy mẫu $f_s=10\,\mathrm{kHz}$, số mẫu trong cửa sổ là

   $$
   N=f_sT_{cs}=10\,000\cdot0{,}020=200\ \text{mẫu}\tag{4-3}
   $$

2. **Tính dòng tức thời khi đã có nền.** Với $a_k$ là mã ADC 12 bit của mẫu thứ $k$, điện áp tại đầu vào ADC tính bằng V là

   $$
   v_k=\frac{a_k}{4095}\cdot3{,}3\tag{4-4}
   $$

   Mức nền của một cửa sổ được tính bằng trung bình các điện áp trong cửa sổ đó

   $$
   V_{\mathrm{nền}}=\frac{1}{N}\sum_{k=1}^{N}v_k\tag{4-5}
   $$

   Dòng tức thời được tính từ nền của cửa sổ hoàn chỉnh gần nhất có tất cả mẫu nằm trong biên ADC. Gọi $k_{hc}$ là hệ số hiệu chỉnh ở mục 5.2. Với CT 1000:1 cho một lượt dây sơ cấp và điện trở gánh 150 Ω, dòng sơ cấp tính bằng A là

   $$
   i_k=\frac{v_k-V_{\mathrm{nền}}}{150}\cdot1000\cdot k_{hc}\tag{4-6}
   $$

   Với $k_{hc}=1$, điện áp lệch nền 150 mV tương ứng dòng sơ cấp có độ lớn 1 A. Sau khi khởi động hoặc mất mẫu, nhánh tính dòng tức thời chờ cửa sổ đủ điều kiện để có nền.

3. **Tích lũy mẫu và tính RMS khi đủ cửa sổ.** Node cộng mã ADC, bình phương mã và cờ chất lượng của từng mẫu. Khi đủ $N$ mẫu, dòng RMS được tính theo (4-7) với $i_k$ xác định từ nền của chính cửa sổ đang xét.

   $$
   I_{\mathrm{RMS}}=\sqrt{\frac{1}{N}\sum_{k=1}^{N}i_k^2}\tag{4-7}
   $$

   Trong chương trình, với $S_1=\sum_{k=1}^{N}a_k$ và $S_2=\sum_{k=1}^{N}a_k^2$, độ lệch RMS tính theo mã ADC là $\sqrt{NS_2-S_1^2}/N$. Nhân kết quả với hệ số đổi mã ADC sang dòng sơ cấp cho cùng kết quả với (4-7).[Phụ lục 1](Phụ%20lục.md#phu-luc-1)) trình bày phép tính RMS từ mẫu rời rạc.

4. **Cập nhật nền và trả kết quả.** Node trả RMS cùng mốc mẫu cuối và cờ chất lượng. Mẫu chạm biên được phản ánh trong cờ RMS. Node chỉ cập nhật nền khi cả cửa sổ nằm trong biên ADC, sau đó xóa phần tích lũy để bắt đầu cửa sổ mới. Cửa sổ bị gián đoạn được hủy theo mục 4.4.2.

Để hiệu chỉnh biên độ, đặt $k_{hc}=1$ và ghi đồng thời giá trị RMS thô $x_j$ từ Node cùng giá trị RMS tham chiếu $y_j$ từ đồng hồ đo chuẩn ở từng mức tải ổn định. Sử dụng các cặp số đo nằm trong vùng tuyến tính (không có cờ chạm biên ADC), hệ số nhân qua gốc tọa độ được xác định theo công thức $k_{hc}=\sum_j x_jy_j/\sum_j x_j^2$. Sau khi chốt hệ số từ lượt hiệu chỉnh, một lượt đo độc lập khác được thực hiện để đánh giá sai số thực tế ở mục 5.2.

## 4.4.4. Nhận xung quang

Khối nhận xung quang được thực hiện trong hai file `src/node/optical.cpp` và `src/node/optical.h`. Trong đó, `optical.cpp` thu nền, xác định các cạnh và tính thông số xung, còn `optical.h` khai báo các hàm xử lý và cấu trúc dữ liệu xung.

```mermaid
flowchart TD
    ENTRY(["Nhận mẫu quang từ Node<br/>Giao diện optical.h"]) --> MODE{"Node đang gọi thu nền quang?"}
    MODE -->|Có| BOOT[["Thu nền quang ban đầu<br/>thuNenQuang()"]]
    BOOT --> BASEDONE{"Đã thu đủ nền quang?<br/>daCoNenQuang()"}
    BASEDONE -->|Có| RET
    BASEDONE -->|Không| CLIP{"Mẫu nền chạm biên?"}
    CLIP -->|Có| RESETBASE["Xóa phần nền đang tích lũy"]
    RESETBASE --> RET
    CLIP -->|Không| ACC["Cộng mẫu PA1 để tính nền<br/>thuNenQuang() → tongMauNenQuang"]
    ACC --> ENOUGH{"Đủ mẫu nền?"}
    ENOUGH -->|Có| AVG["Lưu nền để so với các mẫu về sau<br/>nenQuangAdc"]
    ENOUGH -->|Không| RET(["Trả về chương trình chính"])
    AVG --> RET
    MODE -->|Không| START[["Nhận xung quang từ mẫu PA1<br/>nhanXungQuang()"]]
    START --> HASBASE{"Đã có nền quang?"}
    HASBASE -->|Không| RET
    HASBASE -->|Có| BASE["Tính mức tăng so với nền"]
    BASE --> STATE{"Đang chờ cạnh lên?"}
    STATE -->|Có| HIGH{"Đạt ngưỡng trên?"}
    STATE -->|Không| FALL{"Đang chờ cạnh xuống?"}
    HIGH -->|Có| RISE["Lưu cạnh lên để đo độ rộng và phối hợp dòng<br/>chiSoCanhLen, trangThaiQuang"]
    HIGH -->|Không| RET
    RISE --> RET
    FALL -->|Có| PEAK["Cập nhật đỉnh và cờ chất lượng xung<br/>dinhXungAdc, coXung"]
    PEAK --> LOW{"Đã tới ngưỡng dưới?"}
    LOW -->|Có| WIDTH[["Tính độ rộng xung<br/>tinhDoRongXungUs()"]]
    WIDTH --> NEXT["Chuyển sang chờ cạnh lên"]
    NEXT --> VALID{"Độ rộng trong dải cho phép?"}
    VALID -->|Có| OUT[/"Trả xung hợp lệ cho khối phối hợp dòng–quang<br/>XungQuang"/]
    OUT --> RET
    VALID -->|Không| RET
    LOW -->|Không| LIMIT{"Vượt độ rộng tối đa?"}
    LIMIT -->|Có| WAIT["Chuyển sang chờ tín hiệu giảm"]
    LIMIT -->|Không| RET
    WAIT --> RET
    FALL -->|Không| RESET{"Đã tới ngưỡng dưới?"}
    RESET -->|Có| UP["Chuyển sang chờ cạnh lên"]
    RESET -->|Không| RET
    UP --> RET
```

*Hình 4.7. Lưu đồ nhận xung quang.*

1. **Thu nền.** Node thu $N_{\mathrm{nền}}=10\,000$ mẫu quang liên tục trong 1 s khi ánh sáng ổn định. Với $q_k$ là mã ADC quang ở mẫu thứ $k$, mã nền là giá trị làm tròn của $\frac{1}{N_{\mathrm{nền}}}\sum_{k=1}^{N_{\mathrm{nền}}}q_k$. Mẫu chạm biên làm khởi động lại lượt thu nền.

2. **Tìm cạnh lên.** Khi có nền, Node tính mức tăng của từng mẫu PA1. Nếu mức tăng đạt ngưỡng trên, Node lưu chỉ số cạnh lên và chuyển sang chờ cạnh xuống.

   $$
   \Delta_k=q_k-q_{\mathrm{nền}}\tag{4-8}
   $$

3. **Theo dõi đỉnh và tìm cạnh xuống.** Node cập nhật giá trị đỉnh trong lúc chờ. Khi tín hiệu giảm tới ngưỡng dưới, Node lấy chỉ số cạnh xuống $n_{\mathrm{xuống}}$ và tính độ rộng từ chỉ số cạnh lên $n_{\mathrm{lên}}$.

   $$
   T_{\mathrm{xung}}=(n_{\mathrm{xuống}}-n_{\mathrm{lên}})T_s\tag{4-9}
   $$

   Với $T_s=100\,\mu\mathrm{s}$, cạnh lên ở mẫu 1000 và cạnh xuống ở mẫu 1030 cho độ rộng 3,0 ms.

4. **Trả xung hoặc chờ tín hiệu giảm.** Nếu độ rộng nằm trong dải cho phép, Node trả mốc cạnh lên, độ rộng và điện áp đỉnh so với nền. Với $\Delta_{\mathrm{đỉnh}}$ là mã ADC tăng lớn nhất trong xung, điện áp đỉnh tính bằng mV là

   $$
   \Delta V_{\mathrm{đỉnh}}=1000\cdot\frac{3{,}3}{4095}\,\Delta_{\mathrm{đỉnh}}\tag{4-10}
   $$

   Nếu tín hiệu còn cao khi đã quá độ rộng tối đa, Node chờ tín hiệu giảm về ngưỡng dưới rồi mới xét xung tiếp theo. Hai ngưỡng giúp tránh đếm lặp khi tín hiệu dao động gần ngưỡng.

Kênh quang sử dụng độ tăng điện áp tại PA1 (sau hai tầng lọc RC) để nhận diện xung và xác định mốc thời gian phối hợp với kênh dòng. Hai đại lượng đầu ra là biên độ đỉnh (mV so với nền) và độ rộng xung (µs) đều có thể kiểm chứng trực tiếp trên máy hiện sóng. Do độ rọi (lux) được định nghĩa theo đường cong nhạy phổ của mắt người trong khi photodiode BPW 34 S-Z đáp ứng cả vùng khả kiến lẫn cận hồng ngoại, dòng quang sinh ra phụ thuộc vào phổ nguồn sáng; vì vậy, mối quan hệ giữa điện áp tại PA1 và độ rọi xác lập bằng LED thử chỉ có giá trị trong điều kiện chiếu sáng đã hiệu chuẩn [57], [58].

Để xác lập hai ngưỡng, cần ghi lại tín hiệu tại PA1 trong hai trường hợp: nền ổn định khi tắt LED và các xung LED có biên độ nhỏ nhất cần phát hiện. Ngưỡng trên được chọn nằm giữa mức dao động lớn nhất của nền và đỉnh nhỏ nhất của xung cần nhận; ngưỡng dưới nằm cao hơn mức dao động nền nhưng thấp hơn ngưỡng trên. Nếu hai dải biên độ này chồng lấn, cần ghi nhận điều kiện gây chồng lấn và hiệu chỉnh lại dải thử trước khi chốt ngưỡng. Độ rộng xung tại PA1 được đo theo đúng hai mức ngưỡng của thuật toán, thử nghiệm sát hai giới hạn độ rộng và ghi lại cấu hình chốt ở mục 5.2.

## 4.4.5. Phối hợp dòng–quang để cảnh báo

Khối phối hợp dòng và quang để quyết định cảnh báo được thực hiện trong hai file `src/node/arc_detection.cpp` và `src/node/arc_detection.h`. Trong đó, `arc_detection.cpp` lưu mốc dòng và ghép với xung quang, còn `arc_detection.h` khai báo các hàm cập nhật và xét cảnh báo.

```mermaid
flowchart TD
    START(["Tiếp nhận kết quả dòng tức thời<br/>Giao diện arc_detection.h"]) --> GET[["Ghi lịch sử dòng để tìm mốc ghép xung<br/>capNhatMocDong() → lichSuDongDatNguong"]]
    GET --> OPT{"Có xung quang hợp lệ mới?"}
    OPT -->|Có| ADD[["Xếp xung chờ phối hợp với dòng<br/>themXungChoXet() → xungChoXet"]]
    OPT -->|Không| DECIDE
    ADD --> DECIDE[["Tìm cặp mốc dòng–quang<br/>duDieuKienCanhBao()"]]
    DECIDE --> PENDING{"Có xung chờ xét?"}
    PENDING -->|Không| RET(["Trả về chương trình chính"])
    PENDING -->|Có| MATCH{"Có mẫu dòng đạt ngưỡng trong cửa sổ?<br/>timMocDong()"}
    MATCH -->|Có| EVENT[["Tạo bản tin sự kiện và ghi mốc quyết định<br/>taoSuKienCanhBao() → suKienCanhBao"]]
    EVENT --> USED["Lấy xung đã ghép khỏi hàng chờ<br/>boXungDau()"]
    USED --> OUT[/"Bàn giao sự kiện cho khối phát bản tin RS-485"/]
    OUT --> RET
    MATCH -->|Không| EXP{"Đã xử lý hết mẫu đến cuối cửa sổ?"}
    EXP -->|Có| CLEAR["Loại xung hết hạn để xét xung kế tiếp<br/>boXungDau()"]
    EXP -->|Không| RET
    CLEAR --> PENDING
```

*Hình 4.8. Lưu đồ quyết định cảnh báo theo điều kiện dòng–quang.*

1. **Cập nhật mốc dòng đạt ngưỡng.** Node so độ lớn dòng tức thời với ngưỡng $I_{\mathrm{ng}}$ ở từng mẫu. Mẫu thỏa $|i_k|\ge I_{\mathrm{ng}}$ được đánh dấu và có thể cung cấp mốc $t_I$ khi ghép với một xung quang. Cách xét này bao gồm trường hợp dòng đã cao từ trước và còn đạt ngưỡng trong cửa sổ. Nguyên tắc phối hợp ánh sáng và quá dòng dựa trên [39]–[41]. Thời điểm ứng với chỉ số mẫu $n$ được tính bằng

   $$
   t=nT_s\tag{4-11}
   $$

2. **Tiếp nhận xung và tìm mốc ghép.** Khi có xung hợp lệ, Node đưa xung vào hàng chờ với mốc cạnh lên $t_Q$. Nếu có xung chờ, Node tìm mẫu dòng đạt ngưỡng có mốc gần $t_Q$ nhất trong các mẫu đã xử lý. Điều kiện ghép dùng nửa độ rộng cửa sổ $T_c$ và xét được cả hai thứ tự xuất hiện của dòng và quang.

   $$
   \left|t_I-t_Q\right|\leq T_c\tag{4-12}
   $$

3. **Tạo sự kiện khi đủ điều kiện.** Node ghi thời điểm quyết định $t_{qd}$, lấy xung đã xét ra khỏi hàng chờ và bàn giao sự kiện để phát bản tin.

   $$
   \Delta t_{\mathrm{Node}}=t_{qd}-t_Q\tag{4-13}
   $$

4. **Chờ thêm mẫu hoặc bỏ xung hết hạn.** Nếu chưa có mốc dòng phù hợp, Node giữ xung đến khi xử lý hết mẫu tại $t_Q+T_c$. Xung hết hạn được loại khỏi hàng chờ để xét xung tiếp theo.

Công thức (4-13) tính độ trễ tại Node. Chương 5 đánh giá riêng độ trễ truyền bản tin và cập nhật giao diện.

Node xử lý tuần tự từng cặp mẫu trong khối DMA. Bộ đệm lịch sử dòng lưu giữ ít nhất các mẫu từ thời điểm $t_Q-T_c$ đến lúc xác nhận xong cạnh xuống của xung quang (tương ứng khoảng thời gian tối đa bằng tổng độ rộng xung quang lớn nhất cộng $T_c$), bao gồm cả mẫu tại biên cửa sổ. Với mỗi xung, thuật toán tìm mẫu dòng đạt ngưỡng có mốc gần $t_Q$ nhất trong tập mẫu đã xử lý; nếu chưa có mẫu phù hợp, xung được giữ lại chờ cho đến khi xử lý hết mẫu tại $t_Q+T_c$. Ví dụ, nếu quang lên ở 100 ms, xuống ở 103 ms và có mẫu dòng đạt ngưỡng ở 101 ms, độ lệch đưa vào (4-12) là 1 ms. Do mốc $t_{qd}$ được lấy tại thời điểm tạo sự kiện trên cùng cơ sở thời gian với $t_Q$, giá trị (4-13) phản ánh tổng thời gian chờ cạnh xuống, chờ nhận khối DMA và xử lý.

Để chọn ngưỡng dòng $I_{\mathrm{ng}}$, cần đối chiếu đỉnh $|i_k|$ của các ca tải bình thường với đỉnh thấp nhất của các ca dòng sự cố cần nhận sau hiệu chỉnh, từ đó chọn ngưỡng nằm trong khoảng tách biệt hai nhóm và chừa biên dự phòng theo dao động đo. Tương tự, để chọn $T_c$, cần thay đổi độ lệch giữa kích dòng và kích quang ở cả hai thứ tự, chốt $T_c$ theo độ lệch đo được rồi kiểm tra lại bằng các ca sát biên và ngoài biên trên lượt thử riêng. Các tham số chốt được ghi tại mục 5.2.

## 4.4.6. Phát bản tin RS-485

Khối phát bản tin RS-485 được thực hiện trong hai file `src/node/rs485_tx.cpp` và `src/node/rs485_tx.h`. Trong đó, `rs485_tx.cpp` xếp hàng và phát qua USART1, còn `rs485_tx.h` khai báo các hàm để chương trình chính gọi. Phần đóng khung dùng chung nằm trong `src/common/protocol.cpp` và `src/common/protocol.h`.

```mermaid
flowchart TD
    ENTRY(["Tiếp nhận yêu cầu phát RS-485 từ Node<br/>Giao diện rs485_tx.h"]) --> NEW{"Node đang yêu cầu xếp bản tin?"}
    NEW -->|Có| QUEUE[["Xếp bản tin chờ bộ phát chọn khung<br/>xepBanTin() → hangDoiDo, hangDoiSuKien"]]
    QUEUE --> RET(["Trả về vòng lặp Node"])
    NEW -->|Không| UPDATE[["Cập nhật quá trình phát<br/>capNhatPhatRs485()"]]
    UPDATE --> BUSY{"Đang phát khung?"}
    BUSY -->|Không| PICK[["Chọn bản tin ưu tiên và gán số thứ tự<br/>chonKhung()"]]
    PICK --> PEND{"Có bản tin chờ?"}
    PEND -->|Không| RET
    PEND -->|Có| BUILD[["Ghi khung và CRC để bộ phát đọc từng byte<br/>dongKhung() → khungDangPhat"]]
    BUILD --> OK{"Có khung sẵn sàng phát?"}
    OK -->|Không| RET
    OK -->|Có| SEND[["Đổi chiều MAX3485 và bắt đầu lượt phát<br/>batDauPhat() → dangPhat, viTriBytePhat"]]
    SEND --> WAIT
    BUSY -->|Có| WAIT{"Còn trong thời gian chờ đổi chiều?"}
    WAIT -->|Có| RET
    WAIT -->|Không| BYTES{"Còn byte cần gửi?"}
    BYTES -->|Có| TXE{"Thanh ghi phát đã trống?"}
    TXE -->|Có| WRITE["Ghi byte vào USART1 và cập nhật tiến độ<br/>capNhatPhatRs485() → viTriBytePhat"]
    TXE -->|Không| RET
    WRITE --> RET
    BYTES -->|Không| DONE{"Đã truyền hết bit dừng cuối?"}
    DONE -->|Không| RET
    DONE -->|Có| RX["Đưa MAX3485 về chiều nhận, giải phóng bộ phát<br/>capNhatPhatRs485() → dangPhat"]
    RX --> RET
```

*Hình 4.9. Lưu đồ tạo và phát bản tin qua RS-485.*

1. **Xếp bản tin.** Node đưa bản tin đo định kỳ và bản tin sự kiện vào hàng đợi. Bản tin đo mang dòng RMS và điện áp quang đỉnh, còn bản tin sự kiện mang mốc quyết định, mốc dòng và thông tin xung quang.
2. **Xử lý hàng đợi đầy.** Khi hàng đợi đầy, Node ưu tiên sự kiện bằng cách bỏ bản tin đo đang chờ nếu có. Khi hàng đợi chỉ còn sự kiện, Node ghi lỗi nếu sự kiện mới bị bỏ. Khung đang phát được gửi hết trước khi chọn bản tin tiếp theo.
3. **Chọn và đóng khung.** Khi bộ phát rảnh và có bản tin chờ, Node chọn bản tin sự kiện trước, gán số thứ tự rồi đóng khung. Bước đóng khung tính mã kiểm lỗi CRC-16/X-25 trên phần dữ liệu trước dấu `*`, ghi kết quả sau dấu `*` bằng bốn ký tự hệ 16 rồi thêm LF [44]. Ví dụ, `M,1,42,120000,1500,820,0*D579` là khung đo số 42 của Node 1 với CRC `D579`. Chuỗi kiểm chuẩn `123456789` cho mã `906E`.
4. **Đổi chiều và gửi từng byte.** Node đặt PB0 sang chiều phát và chờ 10 µs trước byte đầu. Mỗi lượt cập nhật ghi một byte nếu thanh ghi phát trống, sau đó trả quyền xử lý cho vòng lặp. Khi USART1 báo truyền xong cả bit dừng cuối, Node đưa PB0 về chiều nhận [38], [42].

   Với khung dài $L$ byte và mỗi byte truyền bằng 10 bit, thời gian phát ở tốc độ $R_b$ là

   $$
   T_{\mathrm{khung}}=\frac{10L}{R_b}\tag{4-14}
   $$

   Ở tốc độ 115200 baud, một khung dài 40 byte mất khoảng 3,47 ms để truyền (tính cả bit bắt đầu và bit dừng của từng byte). Chu kỳ gửi bản tin đo đề xuất ban đầu là 100 ms nhằm chừa đủ băng thông cho việc phát bản tin cảnh báo khi có sự cố; khoảng thời gian này sẽ được kiểm chứng lại với kích thước khung thực tế và trường hợp phát sinh nhiều sự kiện liên tiếp.

## 4.4.7. Vòng lặp Node

Chương trình chính của Node được viết trong file `src/node/main.cpp`. Vòng lặp trong file này điều phối các khối lấy mẫu, tính dòng, nhận xung quang, xét cảnh báo và phát bản tin.

```mermaid
flowchart TD
    START(["Tiếp tục sau khi khởi động Node<br/>loop()"]) --> READ[["Đọc khối mẫu để xử lý từng cặp dòng và quang<br/>layNuaBoDem() → khoiMau"]]
    READ --> VALID{"Có nhận được khối mẫu liên tục?"}
    VALID -->|Có| PROCESS[["Xử lý từng cặp trong khối<br/>xuLyKhoiMau()"]]
    PROCESS --> CURRENT[["Tính dòng tức thời cho cảnh báo, lưu RMS cho bản tin đo<br/>capNhatDong() → dong, rms"]]
    CURRENT --> OPTICAL[["Nhận xung quang để phối hợp với dòng<br/>nhanXungQuang() → xungHopLe, xung"]]
    OPTICAL --> ENABLE{"Đã cho phép cảnh báo và có dòng tức thời?"}
    ENABLE -->|Không| REPORT
    ENABLE -->|Có| INPUT[["Ghi mốc dòng và đưa xung hợp lệ vào hàng chờ<br/>capNhatMocDong() · themXungChoXet()"]]
    INPUT --> ARC[["Phối hợp dòng–quang để tạo sự kiện<br/>duDieuKienCanhBao() → suKien"]]
    ARC --> EVENT{"Có sự kiện mới?"}
    EVENT -->|Có| ENQUEUE[["Xếp sự kiện để phát qua RS-485<br/>xepBanTin()"]]
    ENQUEUE --> ARC
    EVENT -->|Không| REPORT[["Đến kỳ, dùng RMS và đỉnh quang để lập bản tin đo<br/>denKyBaoCao() gọi taoBanTinDo()"]]
    REPORT --> SEND[["Cập nhật phát bản tin RS-485<br/>capNhatPhatRs485()"]]
    SEND --> MORE{"Còn cặp mẫu trong khối?"}
    MORE -->|Có| CURRENT
    MORE -->|Không| ENDROUND
    VALID -->|Không| LOST{"Có báo mất mẫu?"}
    LOST -->|Có| RESET[["Hủy cửa sổ RMS, trạng thái xung và mốc cảnh báo<br/>xoaTrangThaiSauMatMau()"]]
    LOST -->|Không| ENDROUND
    RESET --> ENDROUND[["Tiếp tục phát khung đang chờ<br/>capNhatPhatRs485()"]]
    ENDROUND --> RET(["Trở về đầu vòng lặp chính ở lượt kế tiếp<br/>loop()"])
```

*Hình 4.10. Lưu đồ chương trình tổng của Node.*

1. **Đọc khối mẫu.** Node đọc trạng thái khối ở đầu lượt. Nếu có báo mất mẫu, Node xóa trạng thái đang xử lý. Khi chưa có khối hoặc vừa mất mẫu, vòng lặp chuyển đến bước cập nhật RS-485.
2. **Xử lý từng cặp mẫu.** Với khối liên tục, Node lần lượt tính dòng tức thời và RMS, nhận xung quang rồi xét phối hợp dòng–quang khi có dòng tức thời hợp lệ. Mỗi sự kiện đủ điều kiện được xếp hàng trước khi xét tiếp ở cùng lượt.
3. **Kiểm tra kỳ báo cáo.** Đến kỳ báo cáo, Node lập bản tin đo khi có RMS mới. Bản tin mang RMS và đỉnh quang của kỳ.
4. **Cập nhật RS-485.** Node cập nhật bộ phát sau khi xử lý từng cặp mẫu. Khi hết khối, Node cập nhật bộ phát một lần nữa rồi trở về đầu vòng lặp ở lượt kế tiếp.

## 4.4.8. Kiểm thử Node

Các ca kiểm thử 1–5 trong Bảng 4.6 lần lượt đánh giá các mô-đun `src/node/sampling.cpp`, `current.cpp`, `optical.cpp`, `arc_detection.cpp` và `rs485_tx.cpp`; riêng ca 5 kiểm tra thêm `src/common/protocol.cpp` thông qua khung mẫu và chuỗi kiểm CRC ở mục 4.4.6.

Các phép tính và nhánh quyết định được kiểm chứng trước trên máy tính với dữ liệu biết trước. Khi thử nghiệm trên bo mạch thực tế, tín hiệu từ bộ tạo mẫu được đưa vào Node để đối chiếu dấu thời gian, cờ trạng thái hoặc bản tin đầu ra; quá trình này có thể thực hiện độc lập với thiết bị thu hoặc bộ cấp dữ liệu giả lập thay cho Gateway.

*Bảng 4.6. Ca kiểm thử riêng Node.*

| STT | Nội dung kiểm | Dữ liệu thử và kết quả cần xác nhận | Tệp, hàm và biến đối chiếu |
|---|---|---|---|
| 1 | Lấy mẫu và chất lượng dữ liệu | Cấp hai tín hiệu dễ phân biệt để kiểm thứ tự PA0 và PA1. Đo chu kỳ kích 100 µs khi UART đang phát. Làm chậm vòng lặp để kiểm phát hiện mất khối và việc xóa trạng thái. Cấp mẫu chạm biên để kiểm cờ của từng kênh. | `sampling.cpp` → `layNuaBoDem()`, `soThuTuKhoi` và `coChamBien`. |
| 2 | Tính RMS | Cấp cửa sổ có mã ADC cố định và dãy dòng sau khi trừ nền luân phiên +0,5 A, −0,5 A. Kết quả tương ứng là 0 A và 0,5 A. Trên bo, dùng lượt đo độc lập để kiểm sai số so với đồng hồ tham chiếu. | `current.cpp` → `tinhDongRms()`, `soMauHienCo` và `heSoHieuChinhDong`. |
| 3 | Nhận xung quang | Thử nền khi LED tắt, xung dưới ngưỡng, xung đúng dải và xung sát hai giới hạn độ rộng. Đổi pha kích LED so với nhịp lấy mẫu để đối chiếu biên độ, độ rộng và số xung với dạng sóng PA1. Thử chiếu sáng kéo dài rồi giảm về nền để kiểm khả năng nhận lại. | `optical.cpp` → `thuNenQuang()`, `nhanXungQuang()` và chỉ số hai cạnh. |
| 4 | Quyết định cảnh báo | Thử chỉ dòng, chỉ quang và hai tín hiệu ở cả hai thứ tự. Cặp ở đúng biên được nhận, cặp ngoài biên bị loại. Thử dòng đã cao trước cửa sổ và còn đạt ngưỡng trong cửa sổ, cùng ca mất mẫu giữa hai mốc. Mỗi xung đủ điều kiện tạo một sự kiện. | `arc_detection.cpp` → `duDieuKienCanhBao()`, `mocDongUs`, `mocQuangUs` và `nuaCuaSoPhoiHopUs`. |
| 5 | Tạo và phát bản tin | Kiểm CRC bằng chuỗi chuẩn và khung mẫu ở mục 4.4.6. Tạo sự kiện khi đang gửi bản tin đo và khi hàng đợi đầy để kiểm thứ tự và bộ đếm bỏ bản tin. Đo PB0 và TX để kiểm thời điểm đổi chiều sau bit dừng cuối. | `rs485_tx.cpp` → `chonKhung()`, `dangPhat` và `soBanTinBiBo`. `protocol.cpp` → `tinhCrc16()`. |

# 4.5. Thuật toán Gateway

## 4.5.1. Khởi động Gateway

Chương trình khởi động Gateway được viết trong file `src/gateway/main.cpp` và dùng các tham số trong `src/gateway/config.h`. Trong đó, `main.cpp` gọi lần lượt các hàm khởi tạo RS-485, USB và MQTT.

```mermaid
flowchart TD
    START(["Bật nguồn và chạy khởi tạo<br/>setup()"]) --> INIT[["Điều phối khởi tạo Gateway<br/>khoiTaoGateway()"]]
    INIT --> RS[["Đặt MAX3485 ở chiều nhận và bật UART2<br/>khoiTaoNhanRs485()"]]
    RS --> USB[["Mở cổng nối tiếp cho khối gửi USB<br/>khoiTaoUsb()"]]
    USB --> NET[["Đọc cấu hình để chuẩn bị khối MQTT<br/>khoiTaoMang() dùng wifiSsid, mqttUri"]]
    NET --> CFG{"Có đủ cấu hình mạng?"}
    CFG -->|Có| WIFI["Tạo tác vụ gửi MQTT và bắt đầu kết nối Wi-Fi<br/>khoiTaoMang()"]
    WIFI --> RUN
    CFG -->|Không| RUN(["Chuyển sang vòng lặp Gateway"])
```

*Hình 4.11. Lưu đồ khởi động Gateway.*

1. **Bật cổng nhận RS-485.** Gateway đưa GPIO21 xuống mức thấp để đặt module MAX3485 ở chiều nhận rồi mở UART2. Hình 3.12 trình bày kết nối chân.
2. **Mở cổng USB.** Gateway khởi tạo cổng nối tiếp để chuyển bản tin sang máy tính.
3. **Kiểm tra cấu hình mạng.** Nếu có cấu hình đầy đủ, Gateway chuẩn bị bộ giao tiếp MQTT và bắt đầu kết nối Wi-Fi.
4. **Vào vòng lặp Gateway.** Sau khi khởi tạo, Gateway nhận RS-485 và cập nhật USB. Với cấu hình mạng hợp lệ, vòng lặp cũng theo dõi kết nối để gửi bản tin qua MQTT.

## 4.5.2. Nhận bản tin RS-485

Khối nhận bản tin RS-485 được thực hiện trong hai file `src/gateway/rs485_rx.cpp` và `src/gateway/rs485_rx.h`. Trong đó, `rs485_rx.cpp` ghép dữ liệu từ UART2, còn `rs485_rx.h` khai báo hàm nhận và bộ đếm lỗi. Phần kiểm tra khung dùng chung nằm trong `src/common/protocol.cpp` và `src/common/protocol.h`.

```mermaid
flowchart TD
    START(["Nhận bản tin RS-485 theo giao diện rs485_rx.h<br/>nhanKhung()"]) --> READ[/"Đọc các byte đang có trên UART2"/]
    READ --> BUFFER["Ghi byte vào bộ đệm để ghép khung<br/>nhanKhung() → boDemNhan"]
    BUFFER --> LONG{"Khung có vượt giới hạn độ dài?"}
    LONG -->|Có| DISCARD["Bỏ dòng quá dài đến ký tự xuống dòng<br/>dangBoDong, soKhungQuaDai"]
    LONG -->|Không| STATE{"Đã nhận ký tự kết thúc khung?"}
    STATE -->|Không| KEEP["Giữ phần đã nhận cho lượt sau"]
    STATE -->|Có| VERIFY[["Kiểm tra định dạng và CRC, giải mã các trường<br/>kiemTraKhung() → banTinDaDoc"]]
    VERIFY --> CHECK{"Khung hợp lệ?"}
    CHECK -->|Có| OUT[/"Bàn giao khung hợp lệ cho USB và MQTT<br/>nhanKhung() → khungHopLe"/]
    CHECK -->|Không| ERR["Bỏ khung và tăng bộ đếm lỗi tương ứng<br/>soLoiDinhDang hoặc soLoiCrc"]
    KEEP --> RET(["Trả về chương trình chính"])
    DISCARD --> RET
    ERR --> RET
    OUT --> RET
```

*Hình 4.12. Lưu đồ nhận và kiểm tra bản tin RS-485 trong rs485_rx.cpp.*

1. **Đọc và ghép dữ liệu.** Gateway đọc các byte đang có trên UART2 rồi ghép vào bộ đệm [43].
2. **Xác định ranh giới khung.** Với dòng quá dài, Gateway bỏ dữ liệu đến ký tự xuống dòng kế tiếp. Với dòng còn trong giới hạn nhưng chưa có ký tự kết thúc, Gateway giữ phần đã nhận cho lượt sau.
3. **Kiểm tra khung đầy đủ.** Gateway tách mã CRC sau dấu `*` và tính lại CRC trên phần dữ liệu đứng trước dấu đó. Bộ kiểm tra cũng đối chiếu loại bản tin, số trường và miền giá trị [44].
4. **Trả kết quả.** Gateway bàn giao khung hợp lệ cho vòng lặp để chuyển qua USB và MQTT. Với khung lỗi, Gateway tăng bộ đếm tương ứng và bỏ khung.

## 4.5.3. Gửi dữ liệu qua USB

Khối gửi dữ liệu qua USB được thực hiện trong hai file `src/gateway/usb_output.cpp` và `src/gateway/usb_output.h`. Trong đó, `usb_output.cpp` quản lý hàng đợi và vị trí gửi, còn `usb_output.h` khai báo các hàm xếp khung và cập nhật bộ gửi.

```mermaid
flowchart TD
    ENTRY(["Tiếp nhận yêu cầu USB từ Gateway<br/>Giao diện usb_output.h"]) --> MODE{"Gateway đang yêu cầu xếp khung USB?"}
    MODE -->|Có| QUEUE[["Xếp khung để cổng USB gửi ở lượt cập nhật<br/>usbGhiKhung() → hangDoiUsb"]]
    QUEUE --> BACK(["Trả về vòng lặp Gateway"])
    MODE -->|Không| START[["Cập nhật gửi dữ liệu qua USB<br/>capNhatUsb()"]]
    START --> PENDING{"Có khung chờ và cổng còn chỗ ghi?"}
    PENDING -->|Không| BACK
    PENDING -->|Có| WRITE["Gửi phần khung vừa với chỗ trống và ghi tiến độ<br/>Serial.write() → daGui"]
    WRITE --> DONE{"Đã gửi hết khung?"}
    DONE -->|Có| POP["Lấy khung đã gửi khỏi hàng đợi USB<br/>capNhatUsb() → soKhung"]
    DONE -->|Không| SAVE["Giữ số byte đã gửi để tiếp tục ở lượt sau<br/>daGui"]
    POP --> BACK
    SAVE --> BACK
```

*Hình 4.13. Lưu đồ chuyển bản tin qua USB trong usb_output.cpp.*

1. **Xếp khung.** Gateway đưa nguyên khung hợp lệ vào hàng đợi USB rồi tiếp tục vòng lặp.
2. **Kiểm tra khả năng gửi.** Khi có khung chờ và cổng còn chỗ ghi, Gateway gửi phần dữ liệu tiếp theo. Với $L$ là độ dài khung, $S$ là số byte đã gửi và $C$ là số byte cổng còn nhận được, số byte tối đa gửi trong lượt là

   $$
   N_{\mathrm{gửi}}=\min(L-S,C)\tag{4-15}
   $$

3. **Cập nhật vị trí gửi.** Gateway giữ vị trí cho lượt sau nếu còn dữ liệu hoặc lấy khung ra khỏi hàng đợi khi đã gửi hết. Máy tính có thể dùng trường `seq` để đối chiếu bản tin. Khi đo độ trễ từ Node đến máy tính, hai mốc phải có chung cơ sở thời gian.

## 4.5.4. Gửi bản tin MQTT

Khối gửi bản tin MQTT được thực hiện trong hai file `src/gateway/mqtt_link.cpp` và `src/gateway/mqtt_link.h`. Trong đó, `mqtt_link.cpp` theo dõi kết nối và gửi dữ liệu, còn `mqtt_link.h` khai báo các hàm khởi tạo và cập nhật mạng.

```mermaid
flowchart TD
    ENTRY(["Bắt đầu lượt xử lý mạng MQTT<br/>Giao diện mqtt_link.h"]) --> MODE{"Đang ở vòng lặp chính của Gateway?"}
    MODE -->|Có| START[["Cập nhật kết nối và nhận khung từ vòng lặp Gateway<br/>capNhatMang() → wifiCoIp"]]
    START --> CFG{"Bộ giao tiếp MQTT đã được chuẩn bị?"}
    CFG -->|Không| RET
    CFG -->|Có| WIFI{"Wi-Fi đã có địa chỉ IP?"}
    WIFI -->|Không| DUE{"Đến hạn thử lại Wi-Fi?"}
    DUE -->|Có| RETRY[["Yêu cầu nối lại Wi-Fi và đặt hạn thử lại<br/>yeuCauKetNoiLai() → mocThuLaiMs"]]
    DUE -->|Không| RET
    RETRY --> RET
    WIFI -->|Có| MQTT["Khởi động bộ giao tiếp MQTT để mở phiên gửi<br/>esp_mqtt_client_start() → mqttDaKhoiDong"]
    MQTT --> READY{"Phiên MQTT đã kết nối và có bản tin mới?"}
    READY -->|Có| SEND[["Xếp khung cho tác vụ gửi MQTT<br/>guiBanTinMqtt() → hangDoiMqtt"]]
    READY -->|Không| RET
    SEND --> RET
    MODE -->|Không| WORK[["Lấy khung đang chờ trong tác vụ gửi riêng<br/>tacVuGuiMqtt()"]]
    WORK --> SESSION{"Kết nối còn hiệu lực và khung đúng phiên?<br/>wifiCoIp, mqttDaKetNoi, phienMqtt"}
    SESSION -->|Có| PUSH["Phát bản tin lên chủ đề MQTT<br/>esp_mqtt_client_publish()"]
    SESSION -->|Không| RET
    PUSH --> RET(["Kết thúc lượt xử lý MQTT<br/>Vòng lặp Gateway chạy tiếp hoặc tác vụ chờ khung mới"])
```

*Hình 4.14. Lưu đồ gửi MQTT và cập nhật kết nối.*

1. **Kiểm tra bộ giao tiếp MQTT.** Vòng lặp kiểm tra bộ giao tiếp đã được khởi tạo hay chưa. Nếu chưa, lượt cập nhật mạng kết thúc.
2. **Kiểm tra Wi-Fi.** Khi chưa có địa chỉ IP, Gateway yêu cầu kết nối lại theo khoảng 5 giây. Sau khi có IP, Gateway khởi động ESP-MQTT khi đủ điều kiện. ESP-MQTT quản lý việc kết nối lại với máy chủ [45]–[47].
3. **Xếp bản tin chờ gửi.** Nếu phiên MQTT đang kết nối và có bản tin mới, Gateway đưa bản tin vào hàng đợi rồi trả quyền xử lý cho vòng lặp.
4. **Gửi từ tác vụ riêng.** Tác vụ lấy bản tin đang chờ, kiểm tra kết nối và phiên. Bản tin còn thuộc phiên hiện tại được phát lên chủ đề MQTT. Tác vụ quay về chờ bản tin tiếp theo. Vòng lặp Gateway vẫn cập nhật USB khi mất mạng.

## 4.5.5. Vòng lặp Gateway

Chương trình chính của Gateway được viết trong file `src/gateway/main.cpp`. Vòng lặp trong file này nhận bản tin RS-485 và chuyển khung hợp lệ cho các khối USB và MQTT.

```mermaid
flowchart TD
    START(["Tiếp tục sau khi khởi động Gateway<br/>loop()"]) --> FIRST[["Gửi tiếp dữ liệu USB đang chờ<br/>capNhatUsb()"]]
    FIRST --> SPACE{"Hàng đợi USB còn chỗ?<br/>usbConChoTrong()"}
    SPACE -->|Có| RX[["Nhận khung để chuyển qua USB và MQTT<br/>nhanKhung() → khungHopLe"]]
    RX --> OK{"Có khung hợp lệ?<br/>coBanTinHopLe"}
    OK -->|Có| USB[["Xếp khung hợp lệ vào hàng đợi USB<br/>usbGhiKhung(khungHopLe)"]]
    USB --> MQTT[["Bàn giao cùng khung hợp lệ cho khối MQTT<br/>capNhatMang() dùng khungHopLe"]]
    SPACE -->|Không| IDLE[["Cập nhật kết nối MQTT khi chưa có khung mới<br/>capNhatMang(nullptr)"]]
    OK -->|Không| IDLE
    MQTT --> LAST[["Gửi tiếp dữ liệu USB<br/>capNhatUsb()"]]
    IDLE --> LAST
    LAST --> RET(["Trở về đầu vòng lặp chính ở lượt kế tiếp<br/>loop()"])
```

*Hình 4.15. Lưu đồ chương trình tổng của Gateway.*

1. **Gửi tiếp dữ liệu USB.** Gateway cập nhật cổng USB ở đầu lượt để giải phóng chỗ trong hàng đợi.
2. **Nhận khung RS-485.** Nếu hàng đợi USB còn chỗ, Gateway đọc và kiểm tra khung. Khung hợp lệ được xếp chờ gửi USB.
3. **Cập nhật MQTT.** Gateway bàn giao khung mới nếu có. Khi lượt đó chưa có khung hợp lệ hoặc hàng đợi USB đã đầy, Gateway vẫn cập nhật kết nối mạng.
4. **Hoàn tất lượt.** Gateway cập nhật USB thêm một lần rồi trở về đầu vòng lặp chính ở lượt kế tiếp.

*Bảng 4.7. Các bước trong chương trình tổng của Gateway.*

| Khối trên lưu đồ | Hàm phụ trách | Dữ liệu và điều kiện chuyển bước |
|---|---|---|
| Gửi tiếp dữ liệu USB | `capNhatUsb()` | Gửi phần còn lại của khung ở đầu hàng đợi khi cổng còn chỗ ghi. |
| Nhận và kiểm tra RS-485 | `nhanKhung()` | Chỉ đọc tiếp khi hàng đợi USB còn chỗ. Khung hợp lệ được giữ nguyên trong `khungHopLe`. |
| Chuyển bản tin qua USB | `usbGhiKhung()` | Đưa khung hợp lệ vào hàng đợi sau khi kiểm định dạng và CRC. |
| Cập nhật MQTT | `capNhatMang()` | Nhận khung ASCII của lượt hiện tại nếu có. Khi chưa có khung, hàm vẫn cập nhật trạng thái kết nối. |

## 4.5.6. Kiểm thử Gateway

Các ca kiểm thử 1 và 2 trong Bảng 4.8 đánh giá khả năng ghép khung và kiểm tra lỗi của `src/gateway/rs485_rx.cpp` cùng `src/common/protocol.cpp`. Ca 3 kiểm tra đường truyền dữ liệu qua USB do `src/gateway/usb_output.cpp` phụ trách, còn ca 4 kiểm chứng việc `src/gateway/main.cpp` vẫn duy trì song song hai ngõ ra USB và MQTT khi `mqtt_link.cpp` xử lý sự cố mất kết nối.

Quá trình kiểm thử sử dụng các khung mẫu đã chuẩn bị sẵn hoặc luồng byte giả lập đưa vào đầu nhận để xác minh từng bước xử lý của Gateway. Khi cần kiểm tra đồng bộ trên đường USB và giao diện IoT, việc đối chiếu được thực hiện thông qua cùng một số thứ tự bản tin `seq`.

*Bảng 4.8. Ca kiểm thử riêng Gateway.*

| STT | Nội dung kiểm | Dữ liệu thử và kết quả cần xác nhận | Tệp, hàm và biến đối chiếu |
|---|---|---|---|
| 1 | Ghép khung | Chia một khung thành nhiều lượt nhận, gửi hai khung liên tiếp rồi gửi một dòng dài vượt giới hạn. Gateway ghép đúng từng khung và nhận lại được khung hợp lệ ngay sau dòng quá dài. | `rs485_rx.cpp` → `nhanKhung()`, `doDaiNhan` và `dangBoDong`. |
| 2 | Kiểm tra khung | Gửi khung mẫu có CRC đúng, khung đổi một chữ số nhưng giữ CRC cũ, và khung thiếu trường có CRC được tính lại. Gateway chuyển khung đúng, đếm riêng lỗi CRC và lỗi định dạng. | `protocol.cpp` → `kiemTraKhung()`, `crcNhan` và `crcTinh`. `rs485_rx.cpp` → `soLoiDinhDang` và `soLoiCrc`. |
| 3 | Chuyển USB | Cấp một bản tin đo và một bản tin sự kiện. Đối chiếu loại bản tin, số thứ tự, nội dung và thời điểm có trong bản ghi máy tính. | `usb_output.cpp` → `usbGhiKhung()`, `khungHopLe` và `doDaiKhung`. |
| 4 | Mạng gián đoạn | Cấp khung liên tục khi ngắt Wi-Fi, rồi lặp lại khi Wi-Fi còn hoạt động nhưng MQTT gián đoạn. Đối chiếu dãy số thứ tự qua USB trong cả phiên và bản tin mới trên giao diện sau khi phục hồi. | `mqtt_link.cpp` → `capNhatMang()`, `wifiCoIp`, `mqttDaKetNoi` và `mocThuLaiMs`. |

# 4.6. Kiểm thử hệ thống

Sau khi từng thiết bị đạt yêu cầu ở mức đơn vị, hai chương trình tổng `src/node/main.cpp` và `src/gateway/main.cpp` được ghép nối để kiểm thử toàn hệ thống theo các kịch bản ở Bảng 4.9. Toàn bộ tham số của phiên thử được cố định trong `src/node/config.h` và `src/gateway/config.h`, đồng thời trường `seq` trong khung RS-485 đóng vai trò khóa đối chiếu giữa bản tin Node phát ra với bản ghi USB và dữ liệu hiển thị qua MQTT.

Phép thử hệ thống bao gồm đầy đủ Node, Gateway, máy tính ghi số liệu và tuyến giám sát IoT theo đúng kiến trúc ở Hình 4.1, vận hành trên bộ thử nghiệm tại mục 3.2.3. Số thứ tự các ca thử trong Bảng 4.9 được dùng để đối chiếu trực tiếp với các yêu cầu kỹ thuật ở Bảng 4.1 và kết quả thực nghiệm tại Chương 5 [37].

Quy trình thực hiện tuân thủ ba nguyên tắc sau:

1. Chốt trước toàn bộ cấu hình phiên thử, bao gồm dải tải, giới hạn sai số RMS, ngưỡng dòng và quang, dải độ rộng xung, cửa sổ phối hợp, giới hạn độ trễ và thời gian chờ cập nhật trước khi đánh giá.
2. Thực hiện một lượt đo riêng để hiệu chỉnh hệ số và ngưỡng, sau đó giữ nguyên cấu hình đã chốt (ghi lại ở mục 5.2) cho lượt đo đánh giá độc lập.
3. Ghi nhận đầy đủ số thứ tự ca thử trong Bảng 4.9, số thứ tự bản tin `seq` và các mốc thời gian liên quan; riêng độ trễ tại Node phải xác định hai mốc đầu–cuối trên cùng một cơ sở thời gian, tách biệt với thời điểm máy tính nhận và thời điểm giao diện cập nhật.

*Bảng 4.9. Ca kiểm thử hệ thống Node–Gateway.*

| STT | Tình huống | Kết quả cần xác nhận | Tệp, hàm và biến đối chiếu |
|---|---|---|---|
| 1 | Đo ở các mức tải thử, LED tắt | Tần số và thứ tự mẫu đúng. Sai số RMS nằm trong giới hạn đã chốt trên lượt đo đánh giá. | `sampling.cpp` → `layNuaBoDem()`, chỉ số và thứ tự cặp mẫu. `current.cpp` → `tinhDongRms()` và `heSoHieuChinhDong`. |
| 2 | Dòng dưới ngưỡng, LED tắt | Bản tin đo tiếp tục cập nhật và trạng thái cảnh báo tắt. | `main.cpp` của Node → `denKyBaoCao()`, `coRmsMoi`. `arc_detection.cpp` → `nguongDongA`. |
| 3 | Chỉ dòng đạt ngưỡng | Node ghi mốc dòng, trạng thái cảnh báo tắt. | `arc_detection.cpp` → `capNhatMocDong()` và `lichSuDongDatNguong`. |
| 4 | Chỉ có xung quang hợp lệ | Node ghi nhận xung, trạng thái cảnh báo tắt. | `optical.cpp` → `nhanXungQuang()`, hai ngưỡng và hai chỉ số cạnh. |
| 5 | Hai mốc trong cửa sổ, thử cả hai thứ tự | Node tạo một sự kiện cho mỗi xung thỏa điều kiện. Đo độ trễ tại Node và đối chiếu bản tin trên USB, IoT. | `arc_detection.cpp` → `duDieuKienCanhBao()`, `mocDongUs`, `mocQuangUs` và `mocQuyetDinhUs`. |
| 6 | Hai mốc ở ngoài cửa sổ | Trạng thái cảnh báo tắt. Ghi độ lệch của hai mốc để giải thích kết quả. | `arc_detection.cpp` → `duDieuKienCanhBao()`, `mocMauDaXuLyUs` và `nuaCuaSoPhoiHopUs`. |
| 7 | Chèn khung lỗi giữa hai khung hợp lệ | Gateway ghi lỗi, máy tính lưu đúng hai khung hợp lệ theo thứ tự. | `rs485_rx.cpp` → `nhanKhung()`, `doDaiNhan`. `protocol.cpp` → `kiemTraKhung()`, `crcNhan` và `crcTinh`. |
| 8 | Cảnh báo xuất hiện lúc đang phát bản tin đo | Node gửi hết khung hiện tại rồi ưu tiên sự kiện. Đối chiếu số mẫu, thứ tự khung và độ trễ. | `rs485_tx.cpp` → `chonKhung()`, `dangPhat`, `soThuTuPhat` và cờ USART `TC`. |
| 9 | Ngắt rồi khôi phục Wi-Fi. Lặp lại với máy chủ MQTT khi Wi-Fi vẫn hoạt động. | Bản ghi USB giữ đủ bản tin hợp lệ. Giao diện báo mất cập nhật khi quá thời gian chờ và hiển thị bản tin mới khi kết nối lại. | `mqtt_link.cpp` → `capNhatMang()`, `wifiCoIp` và `mqttDaKetNoi`. Đối chiếu `seq` trong khung qua `usb_output.cpp` với MQTT. |

Các ca kiểm thử ở Bảng 4.6 và Bảng 4.8 giúp xác nhận từng thiết bị trước khi ghép nối toàn hệ thống; với các kịch bản phần cứng trong vòng lặp (HIL), có thể sử dụng bộ mô phỏng tín hiệu để lặp lại các trường hợp biên khi điều kiện thiết bị cho phép. Kết quả thực tế của từng ca thử sẽ được tổng hợp theo tình trạng triển khai ở Chương 5.

# 4.7. Kết luận chương

Chương 4 đã trình bày hoàn chỉnh kiến trúc và thiết kế phần mềm cho hệ thống Node–Gateway theo hướng mô-đun hóa trên nền tảng Super Loop. Tại phía Node, `src/node/main.cpp` điều phối các khối lấy mẫu đồng bộ, tính dòng RMS, phát hiện xung quang và phối hợp tạo sự kiện cảnh báo. Tại phía Gateway, `src/gateway/main.cpp` quản lý việc thu nhận khung RS-485, kiểm tra toàn vẹn dữ liệu và chuyển tiếp đồng thời qua USB cũng như MQTT. Hai thiết bị dùng chung định dạng bản tin và thuật toán CRC-16/X-25 trong `src/common/protocol.cpp`, tạo cơ sở thống nhất để triển khai và đánh giá các yêu cầu ở Bảng 4.1 trong Chương 5.

# Tài liệu tham khảo

[37] Đào Đức Thịnh, [*Hướng dẫn thực hiện đồ án tốt nghiệp*](../Tai_lieu_tham_khao/HDDA.pdf), tr. 3, 7–8.

[38] STMicroelectronics, [*RM0008. STM32F101xx, STM32F102xx, STM32F103xx, STM32F105xx and STM32F107xx advanced Arm-based 32-bit MCUs*](https://www.st.com/resource/en/reference_manual/rm0008-stm32f103xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf), Rev. 21, các mục ADC, DMA, bộ định thời và USART.

[39] L. Kumpulainen, G. A. Hussain, M. Rival, M. Lehtonen và K. Kauhaniemi, [“Aspects of arc-flash protection and prediction”](https://doi.org/10.1016/j.epsr.2014.05.011), *Electric Power Systems Research*, tập 116, tr. 77–86, 2014, mục 5.6.

[40] L. Kumpulainen, A. Jäntti, J. Rintala và K. Kauhaniemi, [“Benefits and performance of IEC 61850 Generic Object Oriented Substation Event-based communication in arc protection”](https://doi.org/10.1049/iet-gtd.2016.1003), *IET Generation, Transmission & Distribution*, 2017, mục 2.

[41] ABB, [*REX640 Application Manual*, mục “Description of the example case”](https://techdoc.relays.protection-control.abb/r/REX640-Application-Manual/PCL4/en-US/Description-of-the-example-case?contentId=3vUkeqUypDrO~C4uvgf5qw), phân hệ bảo vệ hồ quang.

[42] Analog Devices, [*MAX3483/MAX3485/MAX3486/MAX3488/MAX3490/MAX3491*](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX3483-MAX3491.pdf), mô tả chân và bảng chức năng bộ thu phát MAX3485.

[43] Espressif Systems, [*ESP-IDF Programming Guide. Universal Asynchronous Receiver/Transmitter (UART), ESP32*](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/uart.html), các mục cấu hình tham số, định tuyến chân và thu phát UART.

[44] W. Simpson (biên tập), [*RFC 1662. PPP in HDLC-like Framing*](https://www.rfc-editor.org/rfc/rfc1662.html), 1994, phụ lục C.2, thuật toán FCS 16 bit.

[45] A. Banks và R. Gupta (biên tập), [*MQTT Version 3.1.1*](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html), OASIS Standard, 2014, mục 3.3 và 3.8.

[46] Espressif Systems, [*ESP-IDF Programming Guide. Wi-Fi Driver, ESP32*](https://docs.espressif.com/projects/esp-idf/en/release-v5.5/esp32/api-guides/wifi.html), các mục sự kiện mất kết nối Wi-Fi, nhận địa chỉ IP và kết nối lại.

[47] Espressif Systems, [*ESP-IDF Programming Guide. ESP-MQTT, ESP32*](https://docs.espressif.com/projects/esp-idf/en/release-v5.5/esp32/api-reference/protocols/mqtt.html), các mục sự kiện phiên MQTT và hàm `esp_mqtt_client_enqueue()`.

[48] M. Richards và N. Ford, [*Fundamentals of Software Architecture: An Engineering Approach*](https://www.oreilly.com/library/view/fundamentals-of-software/9781492043447/ch10.html), O’Reilly Media, 2020, chương 10 “Layered Architecture Style”, mục “Topology”.

[49] F. Buschmann, R. Meunier, H. Rohnert, P. Sommerlad và M. Stal, [*Pattern-Oriented Software Architecture, Volume 1: A System of Patterns*](https://www.wiley.com/en-us/pattern-oriented-software-architecture-volume-1-a-system-of-patterns-p-9780471958697), Wiley, 1996, mục “Layers”, tr. 31–51.

[50] Espressif Systems, [*ESP-IDF Programming Guide. FreeRTOS (IDF), ESP32*](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/system/freertos_idf.html), mục `xTaskCreate()`, cấp phát bộ nhớ cho tác vụ và ngăn xếp.

[51] Microsoft, [*Visual Studio Code. Icons and names usage guidelines*](https://code.visualstudio.com/brand), biểu trưng Visual Studio Code.

[52] PlatformIO, [*PlatformIO IDE*](https://marketplace.visualstudio.com/items?itemName=platformio.platformio-ide), biểu trưng của tiện ích PlatformIO.

[53] Microsoft, [*Programming Languages in Visual Studio Code*](https://code.visualstudio.com/docs/languages/overview) và [*Visual Studio Code FAQ*](https://code.visualstudio.com/docs/supporting/faq), hỗ trợ ngôn ngữ, tiện ích mở rộng và giấy phép sử dụng.

[54] Stack Overflow, [*2026 Developer Survey – Technology Data*](https://survey.stackoverflow.co/2026/technology/data#dev-ides), mục “Dev IDEs”, kết quả của toàn bộ người trả lời câu hỏi.

[55] PlatformIO, [*What is PlatformIO?*](https://docs.platformio.org/page/what-is-platformio.html), chức năng phát triển phần mềm nhúng và số lập trình viên đã cài tiện ích.

[56] PlatformIO, [*PlatformIO Community*](https://community.platformio.org/), diễn đàn trao đổi của người dùng.

[57] ams OSRAM, [*BPW 34 S – Silicon PIN Photodiode*](https://look.ams-osram.com/m/1f206a499ac1f0b2/original/BPW-34-S.pdf), Version 1.7, mục Ordering Information và Characteristics.

[58] NIST, [*Realization of the Candela*](https://www.nist.gov/pml/sensor-science/optical-radiation/realization-candela), đáp ứng phổ của quang kế chuẩn và phép đo độ rọi.
