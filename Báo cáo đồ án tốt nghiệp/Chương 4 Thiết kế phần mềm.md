Sau khi hoàn thiện mạch Node STM32F103C8T6 và Gateway ESP32 ở Chương 3, **Chương 4** trình bày thiết kế phần mềm nhúng và giao diện giám sát để thu nhận tín hiệu dòng–quang, xử lý phát hiện chớp hồ quang và truyền cảnh báo thời gian thực lên máy tính.

# 4.1. Yêu cầu thiết kế phần mềm

Bảng 4.1 tổng hợp các yêu cầu đối với phần mềm, từ thu tín hiệu đo đến hiển thị và lưu kết quả. Mỗi yêu cầu đi kèm phương thức xác nhận khi kiểm thử [37].

| Tính năng             | Yêu cầu thiết kế                                         | Phương thức xác nhận                                                                           | Kết quả cần đạt                                              |
| --------------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Lấy mẫu               | Node thu một mẫu dòng và một mẫu quang trong mỗi lượt.   | Dùng máy hiện sóng kiểm tra tần số lấy mẫu. Kiểm số mẫu từng kênh trong bản ghi trên máy tính. | Hai kênh được lấy mẫu đúng tần số, đủ mẫu và đúng thứ tự.    |
| Đo dòng điện          | Tính giá trị hiệu dụng (RMS) của dòng qua tải.           | So kết quả Node báo với số chỉ của đồng hồ VOM ở thang đo dòng điện xoay chiều.                | Sai số nằm trong giới hạn thử nghiệm.                        |
| Nhận xung sáng        | Ghi thời điểm và độ rộng của xung sáng hợp lệ.           | Chiếu xung LED và đối chiếu kết quả với dạng sóng trên máy hiện sóng.                          | Mỗi xung hợp lệ được ghi một lần, đúng thời điểm và độ rộng. |
| Cảnh báo              | Phát cảnh báo khi đủ điều kiện dòng và quang.            | Dùng tải thử và LED để tạo từng điều kiện riêng rồi thử kết hợp. Xem cảnh báo trên máy tính.   | Cảnh báo xuất hiện đúng ở các ca đủ điều kiện.               |
| Truyền và lưu dữ liệu | Gateway chuyển bản tin đo và bản tin sự kiện từ Node đến máy tính để lưu. | Dùng phần mềm trên máy tính thu dữ liệu qua USB và so với bản tin Node gửi. | Máy tính lưu đủ và đúng các bản tin hợp lệ. |
| Giám sát IoT          | Hiển thị số liệu và cảnh báo qua mạng.                   | Ngắt rồi khôi phục Wi-Fi hoặc máy chủ MQTT. So dashboard và số thứ tự bản tin ghi qua USB.   | USB tiếp tục ghi. Dashboard báo mất cập nhật rồi hiển thị đúng dữ liệu mới. |

*Bảng 4.1. Yêu cầu thiết kế, phương thức xác nhận và kết quả cần đạt.*

Các yêu cầu về thu nhận tín hiệu, cảnh báo và giám sát ở Bảng 4.1 được cụ thể hóa trong kiến trúc Node–Gateway ở mục 4.2. Kiến trúc này xác định nhiệm vụ của từng thiết bị và đường đi của dữ liệu, làm cơ sở cho thiết kế chi tiết, lập trình và kiểm thử ở các mục sau.

# 4.2. Kiến trúc phần mềm Node–Gateway

Phần mềm hai thiết bị được tổ chức thành ba lớp theo mẫu *Layers* trong sách *Pattern-Oriented Software Architecture, Volume 1* của Buschmann và cộng sự [49]. Mỗi lớp gồm các khối chức năng của Node và các khối chức năng tương ứng của Gateway.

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

Hệ thống Node–Gateway sử dụng kiến trúc Super Loop thay vì FreeRTOS do luồng xử lý tuần tự, ít tác vụ và không tranh chấp tài nguyên. FreeRTOS là hệ điều hành thời gian thực phổ biến trên vi điều khiển, phù hợp khi hệ thống có nhiều tác vụ chạy đồng thời cần lập lịch và đồng bộ [50]. Ngược lại, Super Loop chạy các bước lần lượt trong một vòng lặp mà không cần bộ lập lịch, nên đáp ứng đủ yêu cầu của hệ thống mà gọn hơn, không tốn thêm bộ nhớ và độ phức tạp cho lập lịch.

| Thiết bị | Phương án | Lý do lựa chọn |
|---|---|---|
| Node | Super Loop kết hợp ngắt | Việc lấy mẫu do phần cứng ngoại vi đảm nhiệm và báo ngắt khi có dữ liệu mới. Vòng lặp chính chỉ xử lý tín hiệu và xét điều kiện cảnh báo lần lượt trên dữ liệu đó. Các bước nối tiếp nhau trên cùng một luồng dữ liệu, không tranh chấp tài nguyên nên phù hợp với Super Loop. |
| Gateway | Super Loop | Hai tác vụ đưa dữ liệu ra là lưu về máy tính và giám sát qua mạng đều ngắn. Phần truyền qua mạng do thư viện đảm nhiệm, vòng lặp chỉ bàn giao bản tin rồi quay lại nhận dữ liệu từ Node. Hai tác vụ không tranh chấp tài nguyên nên không cần cơ chế đồng bộ của RTOS; khi mạng gián đoạn, Gateway vẫn nhận bản tin và lưu về máy tính. |

*Bảng 4.2. Lựa chọn cách tổ chức chương trình cho Node và Gateway.*

# 4.3. Thiết kế phần mềm Node

## 4.3.1. Lấy mẫu dòng và quang

```mermaid
flowchart TD
    A["TIM3 kích ADC lấy một cặp mẫu"] --> B["DMA ghi cặp mẫu vào bộ đệm"]
    B --> C{"Đầy một nửa bộ đệm?"}
    C -->|Chưa| A
    C -->|Có| D["Ngắt đánh dấu nửa đệm đã sẵn sàng"]
    D --> A
    D -.-> E["Super Loop đọc khối mẫu"]
    E --> F{"Dữ liệu liên tục?"}
    F -->|Không| G["Ghi lỗi và hủy cửa sổ đang xử lý"]
    F -->|Có| H["Đánh dấu mẫu chạm biên nếu có"]
    H --> I["Chuyển cặp mẫu cho khối dòng và quang"]
```

*Hình 4.2. Lưu đồ lấy mẫu dòng và quang.*

1. TIM3 kích ADC1 lần lượt đọc kênh dòng tại PA0 và kênh quang tại PA1. DMA ghi hai mẫu cùng lượt với một chỉ số quét. Với tần số $f_s=10\,\mathrm{kHz}$ mỗi kênh, chu kỳ lấy mẫu ban đầu là [38]

   $$
   T_s=\frac{1}{f_s}=100\,\mu\mathrm{s}\tag{4.1}
   $$

2. Khi một nửa bộ đệm đầy, ngắt đánh dấu khối sẵn sàng. Super Loop đọc khối đó bằng hàm `layNuaBoDem() trong khi DMA ghi tiếp vào nửa còn lại. Với $B$ cặp mẫu trong mỗi nửa, thời gian trước khi vùng đệm được ghi lại là

   $$
   T_{xl}=B\cdot T_s\tag{4.2}
   $$

3. Khi mất mẫu, Node ghi lỗi, hủy cửa sổ đang tính và xóa các mốc phối hợp chưa hoàn thành. Mẫu liên tục được bàn giao cho hai khối xử lý. Mẫu chạm biên ADC được gắn cờ chất lượng để nhận biết kết quả có thể bị ảnh hưởng do cắt đỉnh.

Ca N01 ở mục 4.3.7 kiểm tra chuỗi mẫu biết trước và chu kỳ quét trên bo khi Node đang truyền bản tin. Kết quả ghi tại mục 5.3.1.

## 4.3.2. Đo dòng điện RMS

```mermaid
flowchart TD
    A["Đổi mã ADC sang điện áp"] --> B["Thêm mẫu vào cửa sổ"]
    B --> C{"Đủ mẫu trong cửa sổ?"}
    C -->|Chưa| A
    C -->|Có| D["Tính và trừ mức nền"]
    D --> E["Quy đổi sang dòng sơ cấp"]
    E --> F["Tính RMS và cập nhật kết quả đo"]
    F --> A
```

*Hình 4.3. Lưu đồ đo dòng điện RMS.*

1. Hàm `tinhDongRms() nhận cửa sổ mẫu dòng liên tục. Cửa sổ ban đầu dài $T_{cs}=20\,\mathrm{ms}$, tương ứng một chu kỳ ở tần số danh định 50 Hz và có số mẫu

   $$
   N=f_sT_{cs}=10\,000\cdot0{,}020=200\ \text{mẫu}\tag{4.3}
   $$

2. Node đổi mã ADC 12 bit sang điện áp $v_k$ và lấy trung bình cửa sổ để xác định mức nền gần mức BIAS.

   $$
   v_k=\frac{\mathrm{ADC}_k}{4095}\cdot3{,}3\tag{4.4}
   $$

   $$
   V_{\mathrm{nền}}=\frac{1}{N}\sum_{k=1}^{N}v_k\tag{4.5}
   $$

3. Node trừ mức nền rồi quy đổi điện áp sang dòng điện sơ cấp. Hệ số 1000 ứng với tỷ số CT 1000:1 cho một lượt dây sơ cấp, 150 là điện trở gánh tính bằng Ω, còn $k_{hc}$ là hệ số hiệu chỉnh xác định ở mục 5.2.

   $$
   i_k=\frac{v_k-V_{\mathrm{nền}}}{150}\cdot1000\cdot k_{hc}\tag{4.6}
   $$

4. Node bình phương từng giá trị dòng, lấy trung bình rồi khai căn. Kết quả tính bằng A được đổi sang mA để đưa vào bản tin đo. Cửa sổ bị gián đoạn được hủy theo mục 4.3.1.

   $$
   I_{\mathrm{RMS}}=\sqrt{\frac{1}{N}\sum_{k=1}^{N}i_k^2}\tag{4.7}
   $$

[Phụ lục 1](phu_luc.md#phu-luc-1) giải thích cách tính RMS từ các mẫu rời rạc. Sai số RMS được đánh giá trên một lượt đo riêng sau khi chốt hệ số hiệu chỉnh.

## 4.3.3. Nhận xung quang

```mermaid
flowchart TD
    A["Đọc mẫu quang và trừ mức nền"] --> B{"Trạng thái đang theo dõi"}
    B -->|Chờ cạnh lên| C{"Đạt ngưỡng trên?"}
    C -->|Có| D["Lưu mốc cạnh lên"]
    C -->|Chưa| A
    D --> A
    B -->|Chờ cạnh xuống| E{"Đã giảm đến ngưỡng dưới?"}
    E -->|Có| F["Tính độ rộng, chỉ giữ xung trong dải cho phép"]
    F --> A
    E -->|Chưa| G{"Vượt độ rộng tối đa?"}
    G -->|Chưa| A
    G -->|Có| H["Ghi chiếu sáng kéo dài và chờ tín hiệu giảm"]
    H --> A
    B -->|Chờ tín hiệu giảm| I["Về trạng thái chờ cạnh lên khi tín hiệu giảm"]
    I --> A
```

*Hình 4.4. Lưu đồ nhận xung quang.*

1. Node đo mức nền khi khởi động trong điều kiện ánh sáng ổn định. Hàm `nhanXungQuang() xét độ tăng của mỗi mẫu so với nền.

   $$
   \Delta_k=\mathrm{ADC}_{\mathrm{quang},k}-\mathrm{ADC}_{\mathrm{nền}}\tag{4.8}
   $$

2. Khi tín hiệu đạt ngưỡng trên, Node ghi chỉ số cạnh lên. Khi tín hiệu giảm tới ngưỡng dưới, Node ghi cạnh xuống. Hai ngưỡng giúp tránh đếm lặp khi tín hiệu dao động gần ngưỡng.
3. Node tính độ rộng từ hai chỉ số mẫu. Với xung trong dải cho phép, khối quang trả mốc cạnh lên và độ rộng cho phần xét cảnh báo.

   $$
   T_{\mathrm{xung}}=(n_{\mathrm{xuống}}-n_{\mathrm{lên}})T_s\tag{4.9}
   $$

4. Nếu ánh sáng kéo dài quá giới hạn, Node giữ trạng thái chờ tín hiệu giảm về ngưỡng dưới rồi mới xét xung tiếp theo.

Mức nền, ngưỡng và dải độ rộng được đối chiếu với dạng sóng đo sau hai tầng RC ở mục 5.2. Các ca xác nhận gồm xung hợp lệ, xung sát biên và chiếu sáng kéo dài.

## 4.3.4. Phối hợp dòng và quang để quyết định cảnh báo

```mermaid
flowchart TD
    A["Ghi mốc mẫu dòng đạt ngưỡng"] --> B{"Có xung quang hợp lệ?"}
    B -->|Chưa| A
    B -->|Có| C["Đối chiếu mốc dòng với mốc cạnh lên"]
    C --> D{"Hai mốc trong cửa sổ phối hợp?"}
    D -->|Có| E["Tạo sự kiện và ghi thời điểm quyết định"]
    D -->|Chưa| F{"Cửa sổ đã hết?"}
    F -->|Chưa| G["Tiếp tục theo dõi dòng ở lượt sau"]
    F -->|Rồi| A
    G --> C
    E --> A
```

*Hình 4.5. Lưu đồ quyết định cảnh báo theo điều kiện dòng–quang.*

1. Node so độ lớn dòng tức thời với ngưỡng. Khi đạt ngưỡng, Node lưu mốc dòng $t_I$. Thời điểm ứng với chỉ số mẫu $n$ được tính bằng [39]–[41]

   $$
   t=nT_s\tag{4.10}
   $$

2. Khi có xung quang hợp lệ, Node lấy mốc cạnh lên $t_Q$. Hàm `duDieuKienCanhBao() so độ lệch giữa hai mốc với nửa độ rộng cửa sổ $T_c$. Cửa sổ xét được cả trường hợp dòng xuất hiện trước và quang xuất hiện trước.

   $$
   \left|t_I-t_Q\right|\leq T_c\tag{4.11}
   $$

3. Khi đủ điều kiện, Node tạo một sự kiện và ghi thời điểm quyết định $t_{qd}$. Khi còn thời gian trong cửa sổ, Node tiếp tục theo dõi dòng ở lượt sau. Khi hết cửa sổ mà chưa đủ điều kiện, Node bỏ xung đang xét.

   $$
   \Delta t_{\mathrm{Node}}=t_{qd}-t_Q\tag{4.12}
   $$

Độ trễ tại Node được đo từ mốc cạnh lên của tín hiệu quang đến lúc phần mềm tạo sự kiện. Độ trễ truyền bản tin và cập nhật giao diện được ghi riêng ở Chương 5.

## 4.3.5. Tạo và phát bản tin qua RS-485

```mermaid
flowchart TD
    A["Xếp bản tin đo hoặc bản tin sự kiện"] --> B["Áp dụng quy tắc khi hàng đợi đầy"]
    B --> C{"Có bản tin chờ và đường truyền rảnh?"}
    C -->|Chưa| D["Quay lại vòng lặp chính"]
    C -->|Có| E["Chọn bản tin, ưu tiên sự kiện"]
    E --> F["Gán số thứ tự, ghép khung và tính CRC-16"]
    F --> G["Bật chiều phát và gửi khung"]
    G --> H["Chuyển về chiều nhận khi phát xong"]
```

*Hình 4.6. Lưu đồ tạo và phát bản tin qua RS-485.*

1. Node đưa bản tin đo định kỳ và bản tin sự kiện vào hàng đợi. Bản tin đo mang dòng RMS và điện áp quang đỉnh, còn bản tin sự kiện mang mốc quyết định, mốc dòng và thông tin xung quang.
2. Khi hàng đợi đầy, Node ưu tiên sự kiện bằng cách bỏ bản tin đo đang chờ nếu có. Khi hàng đợi chỉ còn sự kiện, Node ghi lỗi nếu sự kiện mới bị bỏ. Khung đang phát được gửi hết trước khi chọn bản tin tiếp theo.
3. Hàm `chonKhung() ưu tiên bản tin sự kiện. Node gán số thứ tự theo thứ tự phát rồi đóng khung ASCII. Các trường gồm loại bản tin, định danh Node, số thứ tự, thời điểm, dữ liệu và cờ chất lượng. Dòng và điện áp được biểu diễn bằng mA và mV.
4. Node tính CRC-16 trên nội dung trước dấu sao. Khung kết thúc bằng bốn chữ số hệ 16 của CRC và ký tự xuống dòng. USART1 phát dữ liệu qua MAX3485. Node đưa PB0 về chiều nhận sau bit dừng cuối [38], [42], [44].

Với khung dài $L$ byte và mỗi byte truyền bằng 10 bit, thời gian phát ở tốc độ $R_b$ là

$$
T_{\mathrm{khung}}=\frac{10L}{R_b}\tag{4.13}
$$

Đối chiếu thời gian phát khung với chu kỳ báo cáo và thử tình huống sự kiện xuất hiện khi đang gửi bản tin đo.

## 4.3.6. Chương trình tổng của Node

```mermaid
flowchart TD
    A["Khởi tạo ngoại vi và đo mức nền quang"] --> B["Bật lấy mẫu"]
    B --> C{"Có khối mẫu mới?"}
    C -->|Có| D{"Dữ liệu liên tục?"}
    D -->|Có| I["Xử lý dòng và quang"]
    I --> E["Xét cảnh báo và xếp sự kiện nếu có"]
    D -->|Không| F
    C -->|Chưa| F["Xếp bản tin đo nếu đến kỳ"]
    E --> F
    F --> G{"Có bản tin chờ và đường truyền rảnh?"}
    G -->|Có| H["Phát bản tin, ưu tiên sự kiện"]
    G -->|Không| C
    H --> C
```

*Hình 4.7. Lưu đồ chương trình tổng của Node.*

1. `khoiTaoNode() cấu hình ngoại vi và xác định mức nền quang. `batLayMau() khởi động khối lấy mẫu.
2. Mỗi lượt, `main.cpp kiểm tra cờ báo khối mẫu sẵn sàng. Node kiểm tra tính liên tục rồi chuyển hai kênh cho các khối xử lý.
3. Vòng lặp xét điều kiện cảnh báo. Khi có sự kiện hoặc đến kỳ báo cáo, Node xếp loại bản tin tương ứng vào hàng đợi.
4. Khi đường truyền rảnh, Node phát bản tin đang chờ theo thứ tự ưu tiên rồi quay lại kiểm tra khối mẫu mới.

## 4.3.7. Kiểm thử riêng Node

Chạy các phép tính và nhánh quyết định với dữ liệu biết trước trên máy tính. Khi thử trên bo, đưa tín hiệu từ bộ thử vào Node và đọc dấu thời gian, cờ trạng thái hoặc bản tin đầu ra. Các ca này có thể thực hiện với thiết bị thu hoặc bộ cấp dữ liệu thử thay cho Gateway.

| Mã ca | Nội dung kiểm | Dữ liệu thử và kết quả cần xác nhận |
|---|---|---|
| N01 | Lấy mẫu và chất lượng dữ liệu | Cấp hai chuỗi mẫu dễ phân biệt. Kiểm thứ tự, chỉ số lượt quét và chu kỳ lấy mẫu. Thử mẫu chạm biên và gián đoạn để kiểm cờ chất lượng và việc hủy cửa sổ. |
| N02 | Tính RMS | Cấp cửa sổ có mã ADC cố định và dãy dòng sau khi trừ nền luân phiên +0,5 A, −0,5 A. Kết quả tương ứng là 0 A và 0,5 A. Trên bo, dùng lượt đo độc lập để kiểm sai số so với đồng hồ tham chiếu. |
| N03 | Nhận xung quang | Cấp mẫu dưới ngưỡng, xung ở hai biên độ rộng và ánh sáng kéo dài. Kiểm số xung được ghi, mốc cạnh và khả năng nhận lại sau khi tín hiệu giảm. |
| N04 | Quyết định cảnh báo | Thử từng điều kiện riêng, hai mốc trong cửa sổ, tại biên và ngoài cửa sổ với cả hai thứ tự. Mỗi xung đủ điều kiện tạo một sự kiện. |
| N05 | Tạo và phát bản tin | Giả lập đường truyền đang bận hoặc hàng đợi đầy. Kiểm CRC bằng khung biết trước, thứ tự ưu tiên sự kiện và bộ đếm bản tin bị bỏ. |

*Bảng 4.3. Ca kiểm thử riêng Node.*

# 4.4. Thiết kế phần mềm Gateway

## 4.4.1. Nhận và kiểm tra bản tin RS-485

```mermaid
flowchart TD
    A["Đọc dữ liệu RS-485 đang có"] --> B["Ghép dữ liệu vào bộ đệm"]
    B --> C{"Kết quả ghép dữ liệu?"}
    C -->|Chưa đủ| D["Giữ phần đã nhận cho lượt sau"]
    C -->|Quá dài| H["Bỏ đến ký tự xuống dòng kế tiếp"]
    C -->|Đủ khung| E{"Đúng định dạng và CRC-16?"}
    E -->|Có| F["Chuyển bản tin hợp lệ"]
    E -->|Không| G["Ghi lỗi và bỏ khung"]
```

*Hình 4.8. Lưu đồ nhận và kiểm tra bản tin RS-485.*

1. Hàm `nhanKhung() đọc số byte đang có trên UART2. Gateway giữ phần khung chưa đủ giữa các lượt và xử lý tối đa một khung hoàn chỉnh mỗi lượt [43].
2. Ký tự xuống dòng kết thúc khung. Với dòng quá dài, Gateway bỏ dữ liệu đến ký tự xuống dòng kế tiếp để bắt đầu nhận khung mới.
3. Gateway tách trường CRC, tính lại CRC-16 và kiểm tra định dạng. Khung hợp lệ được chuyển cho USB và IoT. Khung lỗi được ghi nhận và loại [44].

## 4.4.2. Chuyển dữ liệu qua USB

```mermaid
flowchart TD
    A["Gateway nhận bản tin hợp lệ"] --> B["Chuyển nguyên khung qua USB"]
    B --> C["Máy tính đọc khung và ghi thời điểm nhận"]
    C --> D{"Loại bản tin?"}
    D -->|Bản tin đo| E["Hiển thị và lưu số liệu"]
    D -->|Sự kiện| F["Hiển thị cảnh báo và lưu nhật ký"]
```

*Hình 4.9. Lưu đồ truyền và lưu dữ liệu qua USB.*

1. Hàm `usbGhiKhung() chuyển nguyên dòng hợp lệ ra USB để máy tính đọc qua cổng COM.
2. Máy tính phân loại bản tin đo và bản tin sự kiện. Bản tin đo cập nhật số liệu, còn bản tin sự kiện cập nhật cảnh báo và nhật ký.
3. Bản ghi lưu số thứ tự, mốc Node và thời điểm nhận trên máy tính để đối chiếu dữ liệu và phát hiện bản tin thiếu.

## 4.4.3. Gửi dữ liệu và giám sát qua IoT

```mermaid
flowchart TD
    A["Kiểm tra trạng thái mạng"] --> B{"Wi-Fi và MQTT sẵn sàng?"}
    B -->|Có| C{"Có bản tin hợp lệ mới?"}
    C -->|Có| D["Giao bản tin cho thư viện MQTT"]
    C -->|Không| H["Quay lại đọc RS-485"]
    D --> H
    B -->|Chưa| E{"Đến thời điểm thử lại?"}
    E -->|Có| F["Yêu cầu nối lại Wi-Fi hoặc MQTT"]
    E -->|Chưa| H
    F --> H
```

*Hình 4.10. Lưu đồ giám sát IoT và phục hồi kết nối.*

1. Sau bước nhận và ghi USB, hàm `capNhatMang() kiểm tra địa chỉ IP và trạng thái phiên MQTT.
2. Khi mạng sẵn sàng và có bản tin mới, Gateway bàn giao bản tin cho thư viện ESP-MQTT để gửi. Giao diện IoT nhận số liệu và cảnh báo theo từng Node [45]–[47].
3. Khi kết nối gián đoạn, Gateway tiếp tục nhận RS-485 và chuyển qua USB. Nếu đã đến hạn và chưa có lần thử đang chạy, Gateway thử kết nối Wi-Fi hoặc MQTT rồi quay lại nhận dữ liệu.
4. Khi quá thời gian chờ, giao diện báo mất cập nhật. Khi kết nối phục hồi, giao diện cập nhật từ bản tin mới. Bản ghi USB cho phép tra lại số liệu trong thời gian gián đoạn.

## 4.4.4. Chương trình tổng của Gateway

```mermaid
flowchart TD
    A["Khởi tạo RS-485, USB và mạng"] --> B["Đọc dữ liệu đang có"]
    B --> C{"Có khung hoàn chỉnh?"}
    C -->|Có| D{"Khung hợp lệ?"}
    D -->|Có| E["Chuyển qua USB và giữ để gửi IoT"]
    D -->|Không| F["Ghi lỗi và bỏ khung"]
    C -->|Chưa| G["Xử lý một bước mạng"]
    E --> G
    F --> G
    G --> B
```

*Hình 4.11. Lưu đồ chương trình tổng của Gateway.*

1. `main.cpp khởi tạo các cổng giao tiếp và kết nối mạng.
2. Mỗi lượt, Gateway đọc dữ liệu RS-485 đang có. Khung đầy đủ được kiểm tra trước khi chuyển qua USB hoặc ghi lỗi.
3. Gateway cập nhật mạng ở mỗi lượt, kể cả lượt chưa nhận đủ khung. Khi kết nối sẵn sàng, bản tin hợp lệ mới được giao cho thư viện MQTT.
4. Gateway quay lại nhận dữ liệu. Các ca thử ưu tiên đối chiếu bản tin USB khi kết nối mạng bị gián đoạn và khi phục hồi.

## 4.4.5. Kiểm thử riêng Gateway

Dùng khung đã chuẩn bị hoặc luồng byte giả lập tại đầu nhận để kiểm từng bước xử lý Gateway. Khi cần xác nhận đường USB hoặc IoT, quan sát trên máy tính và giao diện bằng cùng số thứ tự bản tin.

| Mã ca | Nội dung kiểm | Dữ liệu thử và kết quả cần xác nhận |
|---|---|---|
| G01 | Ghép khung | Chia một khung thành nhiều lượt nhận và thử dòng quá dài. Gateway giữ phần khung đang nhận, bỏ dòng quá dài rồi đọc được khung hợp lệ kế tiếp. |
| G02 | Kiểm tra khung | Đưa một khung hợp lệ, một khung sai định dạng hoặc CRC, rồi một khung hợp lệ. Kiểm bộ đếm lỗi và thứ tự hai khung được chuyển tiếp. |
| G03 | Chuyển USB | Cấp một bản tin đo và một bản tin sự kiện. Đối chiếu loại bản tin, số thứ tự, nội dung và thời điểm có trong bản ghi máy tính. |
| G04 | Mạng gián đoạn | Cấp khung liên tục khi Wi-Fi hoặc MQTT chưa sẵn sàng. Đối chiếu bản ghi USB trong cả phiên và bản tin mới trên giao diện sau khi kết nối phục hồi. |

*Bảng 4.4. Ca kiểm thử riêng Gateway.*

# 4.5. Tổ chức mã nguồn

## 4.5.1. Môi trường phát triển

Visual Studio Code dùng để chỉnh sửa và theo dõi quá trình biên dịch. PlatformIO quản lý cấu hình bo mạch, biên dịch, nạp firmware và theo dõi cổng nối tiếp.

![Logo Visual Studio Code và PlatformIO](hinh_chuong_4/4_02_vs_code_platformio.png)

*Hình 4.12. Biểu trưng Visual Studio Code và PlatformIO.* [51], [52]

Tệp `platformio.ini mô tả hai môi trường biên dịch riêng. Môi trường Node chọn bo Blue Pill STM32F103C8T6 và ST-Link. Môi trường Gateway chọn ESP32 DevKit V1 và nạp qua USB. Phương án cấu hình dùng framework Arduino, với tốc độ theo dõi cổng nối tiếp 115200. Mỗi môi trường chọn các tệp nguồn của firmware tương ứng.

## 4.5.2. Cấu trúc mã nguồn

[Chèn ảnh cây thư mục của hai dự án tại đây]

*Hình 4.13. Cây thư mục mã nguồn của Node và Gateway.*

1. **Node.** `main.cpp điều phối luồng ở Hình 4.7. `sampling.cpp bàn giao cặp mẫu cho `current.cpp và `optical.cpp. `arc_detection.cpp xét các mốc dòng và quang, còn `rs485_tx.cpp tạo khung, quản lý hàng đợi và phát bản tin.
2. **Gateway.** `main.cpp điều phối luồng ở Hình 4.11. `rs485_rx.cpp ghép và kiểm tra khung rồi chuyển kết quả cho `usb_output.cpp và `mqtt_link.cpp. Hai khối sau lần lượt phụ trách lưu qua máy tính và giám sát IoT.
3. **Giao diện giữa các khối.** Các tệp `.h khai báo kiểu cặp mẫu, mốc thời gian, bản tin và hàm bàn giao. Node và Gateway trao đổi qua định dạng khung RS-485 ở mục 4.3.5 và 4.4.1.

Danh sách tệp thể hiện phương án tổ chức khi lập trình. Các hàm xử lý số liệu có thể nhận mẫu hoặc khung đã chuẩn bị để kiểm thử riêng trước khi tích hợp với ngoại vi.

# 4.6. Kiểm thử hệ thống Node–Gateway

Phép thử hệ thống dùng cả Node, Gateway, máy tính ghi số liệu và tuyến giám sát IoT theo Hình 4.1. Chạy các ca trên bộ thử ở mục 3.2.3. Dùng mã ca để nối yêu cầu ở Bảng 4.1 với số liệu và minh chứng ở Chương 5 [37].

1. Chốt cấu hình phiên thử, dải tải, giới hạn sai số RMS, ngưỡng dòng và quang, độ rộng xung, cửa sổ phối hợp, giới hạn độ trễ và thời gian chờ cập nhật trước khi đánh giá.
2. Dùng một lượt đo để hiệu chỉnh rồi dùng lượt đo riêng để đánh giá. Giữ cấu hình đã chốt giữa các ca đối chiếu. Mục 5.2 lưu hệ số và ngưỡng thực tế.
3. Ghi mã ca, số thứ tự bản tin và các mốc thời gian liên quan. Với độ trễ tại Node, đặt mốc đầu và cuối trên cùng cơ sở thời gian. Ghi riêng thời điểm máy tính nhận và giao diện cập nhật.

| Mã ca | Tình huống | Kết quả cần xác nhận |
|---|---|---|
| HT01 | Đo ở các mức tải thử, LED tắt | Tần số và thứ tự mẫu đúng. Sai số RMS nằm trong giới hạn đã chốt trên lượt đo đánh giá. |
| HT02 | Dòng dưới ngưỡng, LED tắt | Bản tin đo tiếp tục cập nhật và trạng thái cảnh báo tắt. |
| HT03 | Chỉ dòng đạt ngưỡng | Node ghi mốc dòng, trạng thái cảnh báo tắt. |
| HT04 | Chỉ có xung quang hợp lệ | Node ghi nhận xung, trạng thái cảnh báo tắt. |
| HT05 | Hai mốc trong cửa sổ, thử cả hai thứ tự | Node tạo một sự kiện cho mỗi xung thỏa điều kiện. Đo độ trễ tại Node và đối chiếu bản tin trên USB, IoT. |
| HT06 | Hai mốc ở ngoài cửa sổ | Trạng thái cảnh báo tắt. Ghi độ lệch của hai mốc để giải thích kết quả. |
| HT07 | Chèn khung lỗi giữa hai khung hợp lệ | Gateway ghi lỗi, máy tính lưu đúng hai khung hợp lệ theo thứ tự. |
| HT08 | Cảnh báo xuất hiện lúc đang phát bản tin đo | Node gửi hết khung hiện tại rồi ưu tiên sự kiện. Đối chiếu số mẫu, thứ tự khung và độ trễ. |
| HT09 | Ngắt rồi khôi phục Wi-Fi. Lặp lại với máy chủ MQTT khi Wi-Fi vẫn hoạt động. | Bản ghi USB giữ đủ bản tin hợp lệ. Giao diện báo mất cập nhật khi quá thời gian chờ và hiển thị bản tin mới khi kết nối lại. |

*Bảng 4.5. Ca kiểm thử hệ thống Node–Gateway.*

Các ca N01–N05 và G01–G04 xác nhận riêng từng thiết bị trước khi ghép hệ thống. Với ca HIL, có thể dùng bộ mô phỏng tín hiệu để lặp các trường hợp biên khi có thiết bị phù hợp. Kết quả từng ca được ghi theo tình trạng thực hiện ở Chương 5.

# 4.7. Kết luận chương

Node xử lý hai kênh đo và quyết định cảnh báo tại nơi thu mẫu, còn Gateway chuyển bản tin đến máy tính và giao diện IoT. Các ca thử riêng giúp xác định khối gây lỗi trước khi ghép hai thiết bị. Kết quả thử toàn hệ thống ở Chương 5 là căn cứ đánh giá mức đáp ứng các yêu cầu ở Bảng 4.1.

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
