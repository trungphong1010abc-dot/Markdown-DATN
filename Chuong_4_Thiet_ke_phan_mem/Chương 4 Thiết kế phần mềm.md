# 4.1. Tổng quan thiết kế phần mềm

**Đề tài** Thiết kế hệ thống nhúng IoT phát hiện chớp hồ quang điện trong hệ thống điện hạ thế và trung thế.

Chương trình nhúng trên STM32 thu tín hiệu dòng từ CT và tín hiệu quang từ photodiode BPW34, xử lý hai kênh, xác định trạng thái cảnh báo và phát bản tin qua RS485. Trong kiến trúc hệ thống, gateway ESP32 tiếp nhận dữ liệu RS485 để chuyển về laptop qua USB. Quyết định cảnh báo được thực hiện tại node.

Chương này trình bày tổng quan, luồng hoạt động và chương trình nhúng [37]. Các bước dưới đây mô tả một chương trình vận hành chính, lấy `src/main.cpp` làm điểm vào và sử dụng các hàm xử lý trong `include/test_logic.h` [38], [39].

# 4.2. Luồng hoạt động của chương trình chính

1. **Khởi tạo.** STM32 cấu hình ADC 12 bit, UART 115200 baud ở chế độ 8N1 và lấy trung bình kênh quang trong khoảng một giây để xác lập mức nền. Sau đó chương trình khởi động timer TIM2.
2. **Thu mẫu.** Tại mỗi ngắt timer, node đọc lần lượt kênh dòng PA0 và kênh quang PA1. Hai kết quả dùng chung chỉ số lượt lấy mẫu. Node cộng dồn dữ liệu dòng, cập nhật đỉnh quang và xử lý cạnh xung quang.
3. **Chuyển khối sang vòng lặp chính.** Cứ đủ 40 lượt lấy mẫu, trình ngắt chuyển khối đã thu vào hàng đợi. Vòng lặp chính lấy từng khối, tính RMS và cập nhật điều kiện cảnh báo.
4. **Phối hợp dòng và quang.** Node cập nhật mốc dòng khi RMS vượt ngưỡng và mốc quang khi khối có xung hợp lệ. Cảnh báo được xác định theo độ mới của hai mốc.
5. **Phát kết quả.** Sau khi tích lũy đủ 2.000 mẫu, node đóng gói kết quả, phát qua RS485, đặt lại bộ tích lũy báo cáo và xử lý tiếp các khối sau.

Các bước 2 và 3 chạy trong ngắt TIM2. Các bước 4 và 5 chạy trong vòng lặp chính. Cách tổ chức này cho phép ngắt tiếp tục thu mẫu trong khi vòng lặp chính xử lý khối hoặc phát bản tin [38].

## 4.2.1. Tham số vận hành

| Nhóm | Tham số | Giá trị và cách áp dụng |
|---|---|---|
| Thu mẫu | Nhịp TIM2 | 2 kHz, tương ứng 0,5 ms mỗi lượt đọc hai kênh |
| Xử lý dòng | Khối tính RMS | 40 mẫu, tương ứng 20 ms ở nhịp danh định |
| Quy đổi dòng | ADC, tham chiếu, burden và hệ số hiệu chỉnh | ADC 12 bit, 3,3 V, 150 Ω và $K_I=1$ theo cấu hình firmware hiện tại |
| Quy đổi dòng | Tỷ số CT | 1000:1 với một lượt dây sơ cấp, theo xác nhận của người dùng |
| Điều kiện dòng | Ngưỡng RMS | Ghi nhận điều kiện dòng khi RMS khối **lớn hơn** 0,40 A |
| Đo quang | Thời gian lấy nền | Khoảng 1 s sau khi khởi động |
| Nhận cạnh quang | Ngưỡng lên và xuống so với nền | Cạnh lên khi tăng ít nhất 50 mV, cạnh xuống khi mức tăng giảm còn 25 mV hoặc thấp hơn |
| Xác nhận xung | Độ rộng và khoảng cách | 1–100 ms, hai cạnh xuống được đếm cách nhau ít nhất 50 ms |
| Phối hợp hai kênh | Cửa sổ xác nhận | Mỗi mốc dòng và quang được sử dụng trong 200 ms kể từ lần cập nhật gần nhất |
| Chất lượng mẫu | ADC sát biên và sai nhịp | Mã ADC ≤ 1 hoặc ≥ 4094, hoặc khoảng cách giữa hai lượt ngắt liên tiếp > 750 µs |
| Báo cáo | Chu kỳ và UART | Tích lũy đủ 2.000 mẫu, xấp xỉ 1 s theo nhịp danh định. UART 115200 baud, 8N1 |

*Bảng 4.1. Tham số thu mẫu, xử lý và phát bản tin.*

Các ngưỡng được lấy từ cấu hình firmware hiện tại. Ngưỡng dòng áp dụng cho kết quả RMS của khối 40 mẫu. Ngưỡng quang áp dụng cho điện áp ADC sau lọc so với nền quang. Cửa sổ 200 ms áp dụng cho hai mốc ở cuối khối [38], [39].

## 4.2.2. Lưu đồ chương trình tổng

Lưu đồ tổng gọi hai khối con theo thứ tự thực thi. Tại mỗi ngắt TIM2, node **đọc và tích lũy dòng** theo Hình 4.2, đồng thời **đọc và xử lý quang** theo Hình 4.3. Khi vòng lặp chính lấy được khối từ hàng đợi, node gọi phần **tính RMS** của Hình 4.2, dùng kết quả cùng số xung quang để cập nhật cảnh báo. Cách trình bày một lưu đồ tổng và lưu đồ cho từng cảm biến tham khảo mục 3.5.1–3.5.3 của báo cáo mẫu [38], [42].

```mermaid
flowchart TD
    A(["Cấp nguồn"]) --> B["Cấu hình ADC và UART<br/>Đo nền quang khoảng 1 s<br/>Bật TIM2 ở 2 kHz"]
    B --> I["Ngắt TIM2 mỗi 0,5 ms danh định"]
    I --> T["Kiểm tra nhịp và tăng chỉ số mẫu"]
    T --> D[["Gọi khối đo dòng<br/>Đọc PA0 và tích lũy · Hình 4.2"]]
    D --> Q[["Gọi khối đo quang<br/>Đọc PA1 và xử lý xung · Hình 4.3"]]
    Q --> C{"Đủ 40 mẫu?"}
    C -->|Chưa| I
    C -->|Đủ| H{"Hàng đợi còn chỗ?"}
    H -->|Không| X["Ghi cờ tràn và đặt lại khối"]
    H -->|Có| E["Đưa khối vào hàng đợi<br/>Đặt lại khối đang thu"]
    X --> I
    E --> I

    B --> L{"Vòng lặp chính<br/>Có khối trong hàng đợi?"}
    E -.-> L
    L -->|Chưa| L
    L -->|Có| P["Lấy khối và xác định mốc cuối khối"]
    P --> R[["Gọi phần tính RMS dòng · Hình 4.2"]]
    R --> U["Cập nhật mốc dòng nếu RMS > 0,40 A<br/>Cập nhật mốc quang nếu có xung hợp lệ"]
    U --> V{"Cả hai mốc đã có<br/>và mỗi mốc còn trong 200 ms?"}
    V -->|Có| W["Bật cờ cảnh báo kỳ báo cáo"]
    V -->|Không| G["Cộng dồn dữ liệu và cờ lỗi"]
    W --> G
    G --> K{"Đủ 2.000 mẫu báo cáo?"}
    K -->|Chưa| L
    K -->|Đủ| F["Tính dữ liệu kỳ và tạo khung DATA<br/>Phát RS485, đặt lại bộ tích lũy kỳ"]
    F --> L
```

*Hình 4.1. Lưu đồ chương trình tổng trên node STM32.*

Mũi tên nét đứt biểu diễn khối mẫu được chuyển qua hàng đợi. TIM2 tiếp tục tạo lượt lấy mẫu trong khi vòng lặp chính đọc khối đã hoàn tất. Khi hàng đợi đầy, khối vừa thu bị bỏ và cờ tràn được chuyển vào lần xử lý tiếp theo. Cờ chất lượng đi cùng dữ liệu báo cáo [38].

# 4.3. Thiết kế xử lý tín hiệu và quyết định cảnh báo

## 4.3.1. Thu mẫu và tính RMS dòng

Tần số lấy mẫu danh định là 2 kHz, tương ứng một lượt đọc mỗi 0,5 ms. Một khối 40 mẫu dài 20 ms, bằng một chu kỳ dòng điện ở 50 Hz danh định. Với $N$ mẫu ADC dòng $x_i$, chương trình tính trung bình và RMS của thành phần xoay chiều theo biểu thức:

$$
\bar{x}=\frac{\sum_{i=0}^{N-1}x_i}{N},
\qquad
X_{\mathrm{AC,RMS}}=
\sqrt{\frac{\sum_{i=0}^{N-1}x_i^2}{N}-\bar{x}^{\,2}}.
$$

Việc trừ thành phần trung bình loại mức BIAS trong phép tính. Giá trị RMS của dòng sơ cấp được quy đổi từ điện áp xoay chiều trên burden:

$$
I_{\mathrm{RMS}}=
X_{\mathrm{AC,RMS}}\frac{V_{\mathrm{ref}}}{4095}
\frac{1000}{R_b}K_I.
$$

$V_{\mathrm{ref}}$ là điện áp tham chiếu ADC (V), $R_b$ là điện trở burden (Ω) và $K_I$ là hệ số hiệu chỉnh dòng. Hệ số 1000 lấy theo tỷ số CT 1000:1 do người dùng xác nhận cho một lượt dây sơ cấp. Firmware hiện dùng $V_{\mathrm{ref}}=3{,}3$ V, $R_b=150$ Ω và $K_I=1$ để quy đổi [39].

**Lưu đồ đo dòng.** Trong ngắt, phần đo dòng trả về số mẫu $N$, tổng $S=\sum x_i$ và tổng bình phương $Q=\sum x_i^2$ thông qua khối dữ liệu. Vòng lặp chính dùng ba giá trị này để tính RMS. Cùng phép tính được dùng cho kỳ báo cáo một giây bằng cách cộng dồn $N$, $S$ và $Q$ của các khối [38], [39].

```mermaid
flowchart TD
    A(["Gọi khối đo dòng từ chương trình tổng"]) --> B{"Giai đoạn xử lý"}
    B -->|Trong ngắt TIM2| C["Đọc ADC dòng PA0"]
    C --> D{"Mã ADC ≤ 1 hoặc ≥ 4094?"}
    D -->|Có| E["Ghi cờ ADC sát biên"]
    D -->|Không| F["Cộng mẫu vào S và bình phương vào Q<br/>Tăng số mẫu N"]
    E --> F
    F --> G(["Trả dữ liệu tích lũy về chương trình tổng"])
    B -->|Khi có dữ liệu khối hoặc kỳ| H["Lấy N, S và Q đã tích lũy"]
    H --> I["Tính phương sai AC từ Q/N và bình phương S/N"]
    I --> J["Giới hạn phương sai tối thiểu bằng 0<br/>Lấy căn để được RMS theo mã ADC"]
    J --> K["Quy đổi sang điện áp RMS<br/>Tính dòng sơ cấp RMS từ burden và tỷ số CT"]
    K --> L(["Trả dòng RMS về chương trình tổng"])
```

*Hình 4.2. Lưu đồ thu mẫu và tính RMS kênh dòng.*

Ví dụ tính với các hệ số trong Bảng 4.1, RMS thành phần AC bằng 90 mã ADC tương ứng khoảng 72,5 mV trên burden và dòng sơ cấp khoảng 0,484 A. Nếu đây là giá trị của khối 40 mẫu, chương trình tổng cập nhật mốc dòng vì 0,484 A lớn hơn 0,40 A [39].

## 4.3.2. Nhận xung quang

Tín hiệu ADC quang được đọc sau hai tầng RC. Chương trình so sánh mẫu quang với mức nền đã thu lúc khởi động. Khi điện áp tăng ít nhất 50 mV so với nền, thuật toán ghi mốc bắt đầu xung. Khi độ lệch điện áp giảm xuống còn 25 mV hoặc thấp hơn, thuật toán ghi mốc kết thúc. Hai mức ngưỡng giúp giữ trạng thái khi tín hiệu dao động giữa chúng.

Độ rộng xung bằng hiệu chỉ số hai mẫu nhân với chu kỳ lấy mẫu. Bộ nhận công nhận xung rộng từ 1 đến 100 ms và yêu cầu hai cạnh xuống được đếm cách nhau ít nhất 50 ms. Kết quả của bước này là số xung hợp lệ trong từng khối [39].

**Lưu đồ đo quang.** Gọi $q_0$ là mức nền tính theo mã ADC và $q[n]$ là mẫu quang tại lượt $n$. Độ lệch điện áp được tính theo:

$$
\Delta V_q[n]=(q[n]-q_0)\frac{V_{\mathrm{ref}}}{4095}.
$$

Với điện áp tham chiếu 3,3 V, các ngưỡng 50 mV và 25 mV tương ứng khoảng 62 và 31 mã ADC trên nền. Độ rộng xung là $T_q=(n_{\downarrow}-n_{\uparrow})T_s$, với $T_s=0{,}5$ ms. Khoảng hợp lệ 1–100 ms tương ứng 2–200 nhịp. Khoảng cách 50 ms giữa hai cạnh xuống tương ứng 100 nhịp. Trạng thái chờ cạnh xuống được giữ qua ranh giới khối, vì vậy xung đi qua hai khối sẽ được tính vào khối chứa cạnh xuống hợp lệ [38], [39].

```mermaid
flowchart TD
    A(["Gọi khối đo quang từ chương trình tổng"]) --> B["Đọc ADC quang PA1<br/>Cập nhật đỉnh quang và cờ ADC sát biên"]
    B --> C{"Đang chờ cạnh xuống?"}
    C -->|Không| D{"Mẫu cao hơn nền ít nhất 50 mV?"}
    D -->|Có| E["Ghi chỉ số cạnh lên<br/>Chuyển sang chờ cạnh xuống"]
    D -->|Không| Z(["Trả kết quả mẫu về chương trình tổng"])
    E --> Z
    C -->|Có| F{"Mức tăng so với nền ≤ 25 mV?"}
    F -->|Chưa| Z
    F -->|Có| G["Ghi chỉ số cạnh xuống và tính độ rộng<br/>Chuyển về chờ cạnh lên"]
    G --> H{"Độ rộng từ 1 đến 100 ms?"}
    H -->|Không| Z
    H -->|Có| I{"Xung hợp lệ đầu tiên hoặc cách<br/>cạnh xuống đã đếm ít nhất 50 ms?"}
    I -->|Không| Z
    I -->|Có| J["Tăng bộ đếm xung trong khối<br/>Cập nhật mốc cạnh xuống đã đếm"]
    J --> Z
```

*Hình 4.3. Lưu đồ đo quang và nhận xung bằng hai ngưỡng.*

Ví dụ, cạnh lên ở mẫu 1000 và cạnh xuống ở mẫu 1020 cho độ rộng 10 ms. Nếu cạnh xuống đã đếm trước đó ở mẫu 900, khoảng cách là 60 ms và xung được chấp nhận. Nếu mốc trước ở mẫu 950, khoảng cách chỉ 35 ms nên bộ đếm giữ nguyên [39].

## 4.3.3. Phối hợp dòng và quang

Điều kiện ánh sáng và quá dòng được phối hợp để xác nhận sự kiện hồ quang trong tủ điện [40].

Trong firmware hiện tại, nếu RMS khối lớn hơn 0,40 A, node cập nhật mốc $t_I$. Nếu khối có ít nhất một xung quang hợp lệ, node cập nhật mốc $t_Q$. Hai mốc được gắn theo thời điểm cuối khối. Khi đã ghi nhận cả hai điều kiện, cảnh báo tại thời điểm $t$ được xác định bởi:

$$
A(t)=(t-t_I\le 200\ \mathrm{ms})\land(t-t_Q\le 200\ \mathrm{ms}).
$$

Ngưỡng 0,40 A và cửa sổ 200 ms là tham số của firmware hiện tại. Khi dòng tải duy trì trên ngưỡng, mốc dòng được cập nhật ở mỗi khối. Một xung quang hợp lệ trong lúc đó có thể kích hoạt cờ cảnh báo. Cờ trong bản tin có giá trị 1 nếu ít nhất một khối thuộc kỳ báo cáo đã thỏa luật [39], [38].

**Ví dụ quyết định theo mốc cuối khối.** Nếu khối tại 100 ms có dòng vượt ngưỡng và khối tại 160 ms có xung quang hợp lệ, ở thời điểm 160 ms tuổi của hai mốc lần lượt là 60 ms và 0 ms. Cả hai nằm trong cửa sổ nên cờ cảnh báo kỳ được bật. Nếu xung quang chỉ được xác nhận tại 320 ms và mốc dòng vẫn là 100 ms, mốc dòng đã cũ 220 ms nên điều kiện phối hợp không thỏa. Cờ kỳ đã bật ở một khối trước đó được giữ đến lúc phát bản tin [38], [39].

# 4.4. Mã giả chương trình chính

Phần khởi tạo chạy một lần. Trình ngắt tạo dữ liệu cho hàng đợi. Vòng lặp chính lấy dữ liệu từ hàng đợi để xử lý và phát kết quả. Đây là ba điểm thực thi của cùng một chương trình.

```text
KHỞI TẠO
    Cấu hình ADC 12 bit và UART 115200 baud, 8N1
    Đo mức nền quang trong khoảng một giây
    Khởi tạo bộ nhận xung, hàng đợi và các bộ tích lũy
    Bật ngắt TIM2 ở 2 kHz

KHI CÓ NGẮT TIM2
    Kiểm tra khoảng cách thời gian từ lượt lấy mẫu trước
    Đọc ADC dòng và ADC quang
    Tăng chỉ số mẫu
    Cộng dồn mẫu dòng và bình phương mẫu dòng vào khối
    Cập nhật đỉnh quang và trạng thái nhận xung
    NẾU xác nhận xung quang hợp lệ
        Tăng số xung của khối
    NẾU mã ADC chạm vùng giới hạn
        Ghi cờ lỗi ADC
    NẾU khối đủ 40 mẫu
        Ghi chỉ số mẫu cuối khối
        NẾU hàng đợi còn chỗ
            Đưa khối vào hàng đợi
        NGƯỢC LẠI
            Ghi cờ tràn hàng đợi để chuyển sang lần xử lý kế tiếp
        Đặt lại bộ tích lũy khối

LẶP LIÊN TỤC
    TRONG KHI còn khối trong hàng đợi
        Lấy khối và các cờ lỗi đi kèm
        Tính RMS dòng của khối
        Đổi chỉ số mẫu cuối khối sang thời gian node
        NẾU RMS khối > 0,40 A
            Ghi mốc dòng theo thời gian cuối khối
        NẾU khối có xung quang hợp lệ
            Ghi mốc quang theo thời gian cuối khối
        NẾU có cả hai mốc và mỗi mốc cách hiện tại tối đa 200 ms
            Bật cờ cảnh báo của kỳ báo cáo
        Cộng dồn dữ liệu và cờ lỗi vào kỳ báo cáo

        NẾU kỳ báo cáo đã tích lũy đủ 2.000 mẫu
            Tính RMS kỳ từ tổng mẫu và tổng bình phương mẫu
            Lấy giá trị đỉnh quang, tổng số xung, cờ cảnh báo và cờ lỗi
            Tăng số thứ tự, tạo khung DATA và tính checksum XOR
            Phát khung qua RS485
            Đặt lại bộ tích lũy và cờ cảnh báo của kỳ báo cáo
```

Mốc dòng và mốc quang được duy trì qua các kỳ báo cáo. Cờ cảnh báo tổng hợp được đặt lại sau mỗi lần phát [38].

# 4.5. Định dạng dữ liệu đầu ra

Node chủ động phát một khung văn bản sau mỗi kỳ tổng hợp 2.000 mẫu, tương ứng khoảng một giây ở nhịp danh định. Khung kết thúc bằng ký tự xuống dòng.

```text
DATA,<seq>,<ms>,<mA>,<mV>,<flashes>,<alarm>,<flags>*<checksum>
```

| Trường   | Ý nghĩa                                                             |
| -------- | ------------------------------------------------------------------- |
| seq      | Số thứ tự khung                                                     |
| ms       | Thời gian danh định tại mẫu cuối khối theo bộ đếm mẫu của node (ms) |
| mA       | Dòng RMS trên kỳ báo cáo (mA)                                       |
| mV       | Điện áp quang đỉnh ghi nhận tại ADC trong kỳ báo cáo (mV)           |
| flashes  | Tổng số xung quang hợp lệ                                           |
| alarm    | Cờ cảnh báo tổng hợp của kỳ báo cáo                                 |
| flags    | Mặt nạ lỗi ADC sát giới hạn, sai nhịp mẫu và tràn hàng đợi          |
| checksum | Kết quả XOR các byte trước dấu sao, biểu diễn bằng hai chữ số hệ 16 |

*Bảng 4.2. Các trường trong khung dữ liệu do node phát.*

Trường mV biểu diễn đỉnh điện áp ADC quy đổi sang mV. Bộ nhận xung ở mục 4.3.2 sử dụng độ lệch so với nền quang để quyết định cạnh lên và cạnh xuống [38].

# 4.6. Thiết kế hướng IoT

Phương án đề xuất mở rộng gateway ESP32 thành điểm kết nối giữa đường RS485 và mạng Wi‑Fi nội bộ. STM32 tiếp tục quyết định cảnh báo tại node. Gateway đưa kết quả lên mạng để giao diện giám sát hiển thị dòng RMS, đỉnh quang, số xung, cờ cảnh báo và tình trạng dữ liệu.

Luồng dữ liệu đề xuất là **STM32 → RS485 → ESP32 → Wi‑Fi → MQTT broker → giao diện giám sát**. Gateway kiểm tra định dạng và checksum của khung DATA, gắn mã node theo cấu hình và thời điểm nhận rồi công bố bản tin. Có thể đặt MQTT broker trên laptop trong cùng mạng nội bộ. Giao diện đăng ký chủ đề của node để nhận số liệu mới và hiển thị lịch sử cảnh báo. MQTT cung cấp cơ chế publish/subscribe giữa gateway và ứng dụng giám sát [41].

Số thứ tự và thời gian theo bộ đếm mẫu của node được giữ trong bản tin IoT. Thời điểm gateway nhận giúp xác định độ mới của dữ liệu. Khi giao diện quá hạn nhận bản tin, trạng thái hiển thị chuyển sang mất cập nhật. Khi Wi‑Fi gián đoạn, gateway tiếp tục nhận RS485 và thử kết nối lại theo định kỳ. Việc thu mẫu và quyết định cảnh báo tại STM32 tiếp tục theo nhịp của node.

Mã giả cho phần mở rộng tại gateway:

    LẶP LIÊN TỤC
        Nhận khung DATA qua RS485
        NẾU khung hợp lệ
            Gắn mã node và thời điểm nhận
            NẾU đã kết nối MQTT
                Công bố dữ liệu lên chủ đề của node
        NẾU mất kết nối mạng và đã đến hạn thử lại
            Yêu cầu kết nối lại

Wi‑Fi, MQTT và giao diện giám sát là phần thiết kế đề xuất. Đường USB từ gateway đến laptop là đường truyền cục bộ trong kiến trúc hiện tại.

# 4.7. Kết luận chương

Node thu hai kênh theo nhịp timer, xử lý từng khối để cập nhật cảnh báo và gửi kết quả tổng hợp qua RS485. Khi chuyển mã giả thành lưu đồ, điểm nối giữa nhánh lấy mẫu và vòng lặp chính là **khối 40 mẫu được đưa vào hàng đợi**. Hai quyết định cần thể hiện rõ là **có đủ điều kiện dòng–quang hay chưa** và **đã đến kỳ phát bản tin hay chưa**.

# Tài liệu tham khảo

[37] Đào Bá Khánh, [*Thiết kế, triển khai hệ thống IoT phát hiện và cảnh báo mất trộm, tai nạn xe máy*](<../Tai_lieu_tham_khao/Do_An_Tham_Khao/ĐATN IoT phát hiện và cảnh báo mất trộm, tai nạn xe máy.pdf#page=59>), đồ án tốt nghiệp, Đại học Bách khoa Hà Nội, 2023, Chương 4, tr. 31–34 và mục chương trình nhúng từ tr. 48.

[38] Mã nguồn đồ án, [src/main.cpp](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/Code_DATN/src/main.cpp>), phần thu mẫu, xử lý theo khối và phát khung RS485.

[39] Mã nguồn đồ án, [include/test_logic.h](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/Code_DATN/include/test_logic.h>), hàm tính RMS, bộ nhận xung quang và luật phối hợp dòng–quang.

[40] L. Kumpulainen, G. A. Hussain, M. Rival, M. Lehtonen và K. Kauhaniemi, [“Aspects of arc-flash protection and prediction”](https://www.sciencedirect.com/science/article/pii/S0378779614001990), *Electric Power Systems Research*, tập 116, tr. 77–86, 2014, mục 5.6 và Hình 6.

[41] A. Banks và R. Gupta (biên tập), [*MQTT Version 3.1.1*](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html), OASIS Standard, 29/10/2014, mục 3.3 và 3.8.

[42] [*Báo cáo Đồ án 2*](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DoAn2/BÁO CÁO ĐỒ ÁN 2.docx>), mục 3.5.1–3.5.3, tr. 39–44, bố cục lưu đồ tổng quát và lưu đồ xử lý cảm biến.
