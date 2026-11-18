# 1. Phạm vi

Thiết kế sơ đồ nguyên lý và PCB hai lớp cho node đo dòng điện, ánh sáng trên Altium Designer 2021. Mạch gồm nguồn 5 V/3,3 V, STM32F103C8T6, khối dòng và BIAS dùng MCP6002, khối quang BPW 34 S-Z với TIA và hai tầng RC cố định 1 kΩ/10 nF, cùng giao tiếp RS485 MAX3485ESA+.

Linh kiện và tín hiệu chủ yếu bố trí trên Top; Bottom ưu tiên GND liên tục. Nội dung gồm thiết kế, xuất dữ liệu chế tạo JLCPCB, hàn lắp và kiểm thử. CT 1000:1, adapter, dây tải và gateway ESP32-DevKitC V4/module MAX3485 đặt ngoài bo; node nối gateway bằng cáp RS485 120 Ω.

# 2. Chuẩn bị dự án và sơ đồ nguyên lý

Quy trình trên Altium Designer 2021 gồm: chuẩn bị thư viện → thiết kế và kiểm tra schematic → chuyển sang PCB, thiết lập Design Rules → bố trí linh kiện, đi dây và đổ đồng → kiểm tra, xuất Gerber và dữ liệu khoan → đặt PCB tại JLCPCB → hàn lắp → kiểm thử toàn mạch.

## 2.1. Khởi tạo dự án và thư viện

Dự án PCB được tổ chức gồm sơ đồ nguyên lý, tài liệu mạch in và các thư viện linh kiện cần thiết. Việc kiểm tra thư viện tập trung vào quan hệ giữa chân symbol và pad footprint, kích thước package, cực tính và hướng lắp. Các đầu nối được đối chiếu cả bước chân, kích thước lỗ và không gian cắm dây.

**Thao tác trên Altium:** File → New → Project; Add New to Project → Schematic; Panels → Components. Nháy đúp linh kiện để mở Properties, xem Footprint và Pin Map; `Ctrl+S` lưu tài liệu. Tài liệu PCB được tạo ở bước chuyển dữ liệu tại mục 3.1. [1], [2]

![Cấu trúc dự án PCB_DATN và các thư viện trong Altium Designer 21.3.2](hinh_minh_hoa_pcb/12_du_an_anh_nguoi_dung.png)

*Hình 2.1. Cây dự án PCB_DATN và tổng quan sơ đồ nguyên lý trong Altium Designer 21.3.2.*

![Model footprint được gán cho STM32F103C8T6](hinh_minh_hoa_pcb/13_footprint_anh_nguoi_dung.png)

![Trích bảng ánh xạ chân symbol sang pad footprint của STM32](hinh_minh_hoa_pcb/14_model_map_anh_nguoi_dung.png)

*Hình 2.2. Model footprint của STM32F103C8T6 trong Phong.IntLib và một phần bảng ánh xạ chân–pad.*

## 2.2. Xây dựng sơ đồ nguyên lý

Sơ đồ được chia thành các khối nguồn, vi điều khiển, đo dòng, đo quang và truyền thông RS485. Các net nguồn và tín hiệu được đặt tên thống nhất. Mạch quang giữ hai tầng RC 1 kΩ/10 nF; mạch dòng thể hiện đầy đủ burden, BIAS và đường tới ADC. Các chân nguồn, reset, BOOT, thạch anh và SWD được nối theo cấu hình phần cứng.

Validation kiểm tra kết nối logic và xung đột loại chân theo cấu hình dự án. Điện áp nguồn, mức logic và khoảng dao động tín hiệu tại op-amp/ADC được đối chiếu riêng bằng datasheet và tính toán. Sai khác được xử lý trước khi chuyển sang PCB; các cảnh báo được xem xét theo từng kết nối. [6]

**Thao tác trên Altium:** Place → Part / Wire / Net Label / Power Port; Project → Project Options → Error Reporting / Connection Matrix; Project → Validate PCB Project. Kết quả hiển thị trong Messages. `Ctrl+W` đặt dây; `Tab` sửa thuộc tính khi đặt; `Space` xoay symbol. [2], [6]

![Tổng quan sơ đồ nguyên lý node trong Altium Designer 2021](hinh_minh_hoa_pcb/10_tong_quan_anh_nguoi_dung.png)

*Hình 2.3a. Sơ đồ nguyên lý node gồm các khối nguồn, MCU, dòng, quang và RS485.*

![Chi tiết khối nguồn LD1117](hinh_minh_hoa_pcb/03_khoi_nguon.png)

*Hình 2.3b. Khối nguồn đầu vào 5 V và bộ ổn áp LD1117 tạo nguồn 3,3 V.*

![Chi tiết khối STM32F103C8T6](hinh_minh_hoa_pcb/04_khoi_mcu.png)

*Hình 2.3c. Khối MCU với tụ nguồn, reset, BOOT, đầu nối lập trình và thạch anh.*

![Chi tiết khối đo dòng và BIAS](hinh_minh_hoa_pcb/05_khoi_dong.png)

*Hình 2.3d. Khối đo dòng với đầu nối CT, điện trở burden và mạch BIAS dùng MCP6002.*

![Chi tiết khối quang và hai tầng RC](hinh_minh_hoa_pcb/06_khoi_quang.png)

*Hình 2.3e. Khối quang BPW 34 S-Z, TIA và hai tầng RC trước ADC_LIGHT.*

![Chi tiết khối truyền thông MAX3485](hinh_minh_hoa_pcb/07_khoi_truyen_thong.png)

*Hình 2.3f. Khối RS485 với MAX3485ESA+, điện trở bias, điện trở kết thúc và đầu nối A/B/GND.*

![Danh sách cảnh báo sau Validate PCB Project](hinh_minh_hoa_pcb/11_validation_anh_nguoi_dung.png)

*Hình 2.4. Kết quả validation với các cảnh báo về loại chân trên net +3V3, net không có nguồn kích và đối tượng lệch lưới.*

Các cảnh báo trong Hình 2.4 được rà theo chân linh kiện và từng net trước khi chuyển dữ liệu. Kết quả kiểm tra sau xử lý được lưu cùng phiên bản schematic sử dụng cho PCB.

# 3. Chuyển dữ liệu sang PCB và thiết lập luật thiết kế

## 3.1. Chuyển dữ liệu từ schematic sang PCB

Sau khi kiểm tra schematic, tạo tài liệu PCB trong cùng dự án và chuyển linh kiện, footprint cùng các kết nối bằng Engineering Change Order (ECO). Đối chiếu danh sách thay đổi, chạy Validate Changes rồi Execute Changes. Kiểm tra mã linh kiện, số pad và net sau cập nhật; thiết lập hai lớp Top/Bottom và đường bao sơ bộ theo yêu cầu lắp đặt. [7], [8]

**Thao tác trên Altium:** Design → Update PCB Document → Validate Changes → Execute Changes; Design → Layer Stack Manager; Design → Board Shape. `Q` chuyển đơn vị; `G` chọn bước lưới. [3]

**Vị trí Hình 3.1 — Chuyển dữ liệu sang PCB:** chụp ECO và linh kiện sau khi cập nhật.

<div style="height: 140px;"></div>

**Cấu trúc lớp và độ dày bo:** nền FR-4 là tấm sợi thủy tinh liên kết bằng nhựa epoxy, tạo phần thân cứng và cách điện giữa đồng Top và Bottom. Hai mặt đồng dùng để đi dây, đặt pad và đổ vùng đồng; via có mạ nối điện giữa hai mặt. [19]

**Lựa chọn độ dày:** bo danh định 1,6 mm là bo đặt hàng với độ dày mục tiêu 1,6 mm. Xưởng chế tạo áp dụng dung sai quanh giá trị này; JLCPCB công bố khoảng 1,44–1,76 mm cho bo danh định 1,6 mm với dung sai ±10%. Chọn mức đặt hàng 1,6 mm vì đây là độ dày tiêu chuẩn phổ biến được xưởng cung cấp. [9], [37]

**Độ dày nền trong mô hình:** hai lớp đồng và hai lớp sơn đang có cộng lại 0,09144 mm. Phần nền để Total Thickness trong Altium bằng đúng 1,6 mm theo phép cộng là $1{,}6-0{,}09144=1{,}50856\,\mathrm{mm}$. Giá trị FR-4 1,5 mm được dùng như một xấp xỉ làm tròn, cho tổng 1,59144 mm; sai khác với mục tiêu mô hình 1,6 mm là 0,00856 mm. Đây là lựa chọn dựng mô hình gần độ dày đặt hàng, còn độ dày nền và từng lớp chế tạo lấy theo cấu trúc xưởng xác nhận. Chiều dài chân xuyên bo và khoảng lắp hộp được đối chiếu với độ dày bo hoàn thiện và dung sai. [9]

| Thành phần trong Layer Stack Manager | Giá trị thiết lập | Giải thích |
| --- | --- | --- |
| Dielectric 1 | FR-4; Thickness = 1,5 mm | Nền cách điện ở giữa hai lớp đồng. Sửa độ dày nền từ giá trị đang có 0,32004 mm thành 1,5 mm. |
| Top Layer / Bottom Layer | Giữ 1 oz; mỗi lớp 0,03556 mm trong mô hình | Hai lớp đồng để tạo đường mạch và vùng đồng. |
| Top Solder / Bottom Solder | Giữ mỗi lớp 0,01016 mm | Hai lớp sơn chống hàn bảo vệ đồng và chừa cửa sổ tại pad để hàn. |
| Total Thickness | 1,59144 mm, xấp xỉ 1,59 mm | Tổng độ dày nền, đồng và sơn trong mô hình; gần độ dày đặt hàng danh định 1,6 mm. |

**Phép cộng độ dày mô hình:**

$$
t_{\mathrm{PCB}}=1{,}5+2\times0{,}03556+2\times0{,}01016
=1{,}59144\,\mathrm{mm}.
$$

Kết quả dùng để kiểm tổng độ dày sau khi sửa nền; giá trị chế tạo và dung sai lấy theo cấu hình xưởng đã xác nhận.

**Thao tác chỉnh độ dày:** Design → Layer Stack Manager → chọn Dielectric 1 → tại Properties, sửa Thickness thành `1.5mm` → nhấn Tab → kiểm Total Thickness = `1.59144mm` → Ctrl+S để lưu và cập nhật PCB khi được hỏi. Giữ các lớp đồng và sơn như bảng trên.

**Vị trí Hình 3.2 — Cấu trúc và kích thước bo:** chụp stackup hai lớp và outline có kích thước/lỗ bắt vít.

<div style="height: 140px;"></div>

## 3.2. Thiết lập luật thiết kế (Design Rules)

Bảng dưới là bộ thông số dùng chung cho hướng dẫn và hai ảnh Top/Bottom V2 ở cuối mục này. Rule chung lấy từ bản `PCB_DATN.PcbDoc` đã lưu; hai ngoại lệ U2 được bổ sung từ hình học footprint và tuyến thoát chân trong ảnh, ghi riêng tại dòng 2a–2b. Đơn vị đổi theo $1\,\mathrm{mil}=0{,}0254\,\mathrm{mm}$. Các ngoại lệ là thiết lập cần nhập trong Altium khi vẽ lại; việc cập nhật tài liệu và ảnh không tự cập nhật rule trong file PCB.

Ảnh V2 dùng bo **80 × 60 mm**, cấu trúc lớp và độ dày tại mục 3.1. Đây là cấu hình tham khảo bố trí/đi dây; bề rộng nguồn hiện giữ theo rule chung, còn xác nhận tải và các phép kiểm chế tạo thực hiện trước khi chốt Gerber. Không coi bảng số liệu đang lưu là chứng nhận toàn bộ rule đã phù hợp chế tạo.

| STT | Quy tắc | Ý nghĩa | Giá trị lựa chọn | Giải thích |
| --: | --- | --- | --- | --- |
| 1 | Electrical → Clearance — chung | Khoảng hở giữa mép đồng thuộc các net khác nhau. | **0,254 mm (10 mil)**; scope All–All, Different Nets; ưu tiên thấp hơn ngoại lệ U2 dòng 2b. | Giữ rule chung đang lưu. Đo từ mép đồng đến mép đồng. Ngoài phạm vi U2, dùng tối thiểu 0,254 mm; giữ phép kiểm pad–pad và kích thước footprint. [30] |
| 2 | Routing → Width — chung | Giới hạn bề rộng đường đồng ngoài vùng thoát chân U2. | **Min = Preferred = Max = 0,254 mm (10 mil)**; scope All; ưu tiên thấp hơn dòng 2a. | Giữ rule chung đang lưu. Ảnh dùng 0,254 mm cho tín hiệu, đường quanh U1/U3/U4/U5 và đường nguồn +5V/+3V3. Giá trị nguồn này là cấu hình tham khảo, chưa được xác nhận theo dòng tải, chiều dài và sụt áp; không suy khả năng tải chỉ từ điện áp nguồn. Ảnh Bottom dùng 0,254 mm cho mọi đường dây riêng lẻ. [29] |
| 2a | Routing → Width — U2_ESCAPE | Cho phép đoạn thoát chân U2 hẹp hơn đường chính. | **Min = 0,127 mm; Preferred = Max = 0,254 mm**; chỉ các đoạn Top trong vùng U2_ESCAPE; ưu tiên cao hơn dòng 2. | Ảnh dùng 0,127 mm tại đoạn thoát chân, rồi chuyển sang 0,254 mm. Footprint U2 có bước chân 0,50 mm. Hai tuyến song song chéo 45° xuất phát từ bước này có khoảng cách tâm $0{,}50/\sqrt{2}=0{,}35355\,\mathrm{mm}$. Với clearance 0,22 mm, bề rộng tối đa theo hình học này là $0{,}35355-0{,}22=0{,}13355\,\mathrm{mm}$; chọn 5 mil = 0,127 mm để nằm dưới giới hạn đó. Đây là căn cứ hình học cho ảnh, không phải lựa chọn bề rộng nguồn. [29] |
| 2b | Electrical → Clearance — U2_ESCAPE | Ngoại lệ cho khe pad và tuyến thoát chân U2. | **0,22 mm** giữa các đối tượng đồng Top cùng nằm trong vùng U2_ESCAPE; ưu tiên cao hơn dòng 1. | Pad U2 rộng 0,28 mm, bước 0,50 mm nên khe pad khác net là $0{,}50-0{,}28=0{,}22\,\mathrm{mm}$. Rule chung 0,254 mm sẽ báo chính khe pad này dù chưa đi dây. Dùng ngoại lệ cục bộ 0,22 mm, giữ nguyên footprint và rule chung của phần còn lại; không giảm clearance toàn bo. [30] |
| 3 | Routing → Routing Via Style | Kích thước via xuyên nối hai lớp đồng. | **Giữ Diameter = 1,27 mm (50 mil); Hole Size = 0,7112 mm (28 mil)** cho cả Min / Preferred / Max; Through Hole. | Diameter là đường kính pad đồng bên ngoài, Hole Size là đường kính lỗ bên trong. Vành đồng của via này tính trực tiếp là $(1{,}27-0{,}7112)/2=0{,}2794\,\mathrm{mm}$. Giữ cặp kích thước đang có; via chiếm vùng đồng đường kính 1,27 mm nên bố trí vị trí đổi lớp có đủ chỗ cho pad và clearance. Đây là kích thước via, tách biệt với lỗ để cắm chân linh kiện. [29] |
| 4 | Manufacturing → Hole Size | Phạm vi đường kính lỗ được rule cho phép. | **Giữ Min = 0,0254 mm (1 mil); Max = 2,54 mm (100 mil)**; chế độ Absolute Values. | Đây là hai giới hạn kiểm đang lưu trong phần mềm. Rule báo lỗi khi đường kính lỗ của đối tượng nằm ngoài khoảng này; nó giữ nguyên lỗ của footprint. Giới hạn dưới 0,0254 mm trong rule là cấu hình phần mềm, còn đường kính khoan gia công được lấy từ bảng năng lực xưởng. Lỗ chân J1/P1/J2/H1 được đối chiếu với kích thước chân và dung sai lỗ hoàn thiện khi kiểm footprint. [9], [31] |
| 5 | Manufacturing → Hole To Hole Clearance | Khoảng hở giữa mép hai lỗ khoan. | **Giữ giá trị đang lưu 0,254 mm (10 mil)** trong bước thiết lập. | Khoảng này đo từ mép lỗ tới mép lỗ, khác Clearance đo mép đồng. Với tâm hai lỗ cách nhau $s$ và đường kính $d_1,d_2$, khoảng hở là $s-(d_1+d_2)/2$. Khi kiểm chế tạo, các cặp lỗ linh kiện được đối chiếu riêng với yêu cầu pad-hole-to-hole 0,45 mm của xưởng; scope và giá trị theo loại lỗ được sửa khi xác định cặp lỗ thực liên quan. [9], [31] |
| 6 | Mask → Solder Mask Expansion | Độ mở rộng cửa sổ hàn so với mép pad. | **Giá trị đang lưu: +0,1016 mm (4 mil) mỗi phía.** | Cửa sổ hàn rộng hơn pad tổng cộng 0,2032 mm theo mỗi chiều. Với hàng pad có bước $p$, bề rộng $b$, dải sơn còn lại giữa hai cửa sổ là $p-b-0{,}2032$. Vì vậy phải lấy pad của footprint thực để biết cửa sổ còn tách nhau hay đã chạm nhau. Giữ nguyên số đang lưu ở bước này; phần mask được xét cùng footprint và khả năng giữ dải sơn của xưởng trước khi xuất Gerber. [28], [32] |
| 7 | Manufacturing → Minimum Solder Mask Sliver | Bề rộng tối thiểu của dải sơn giữa hai cửa sổ hàn. | **Giá trị đang lưu: 0,254 mm (10 mil).** | Đây là ngưỡng DRC dùng để báo dải sơn quá hẹp. Rule kiểm dải sơn do pad và Expansion tạo ra; sửa ngưỡng chỉ đổi điều kiện báo lỗi, còn hình học cửa sổ do Expansion quyết định. Khi đánh giá chân IC sát nhau, dùng đồng thời hai dòng 6 và 7 để phân biệt nguyên nhân mất dải sơn với ngưỡng kiểm đang đặt. [31], [32] |
| 8 | Manufacturing → Silk To Solder Mask Clearance | Khoảng cách chữ/ký hiệu tới vùng hàn. | **Giữ 0,254 mm (10 mil)**; tùy chọn Clearance To Exposed Copper đang bật. | Giá trị và tùy chọn lấy từ rule đang lưu. Phép kiểm hiện nhắm khoảng hở tới đồng hở theo tùy chọn này, nên đối chiếu đúng mốc đo khi kiểm Gerber. Với chữ vướng pad, ưu tiên dời hoặc xoay chữ để đọc rõ mã linh kiện, chân 1 và cực tính. Cỡ chữ và độ rộng nét là thuộc tính riêng của text. [31] |
| 9 | Placement → Component Clearance | Khoảng cách giữa biên linh kiện trong phép kiểm bố trí. | **Giữ Horizontal Gap = 0,254 mm; Vertical Gap = 0,254 mm (đều 10 mil).** | Khoảng ngang kiểm giữa các biên linh kiện theo hình học được Altium sử dụng; khoảng đứng liên quan độ hở theo chiều cao. Hai giá trị này lấy trực tiếp từ rule đang lưu. Vùng đưa mỏ hàn, nhíp, tua vít và cắm dây được chừa thêm khi bố trí thực; DRC hình học được dùng cùng việc quan sát lối thao tác. [33] |
| 10 | Plane → Polygon Connect Style | Cách pad nối với vùng đồng đổ cùng net. | **Giữ Relief Connect; 4 nhánh; rộng nhánh 0,254 mm; Air Gap 0,254 mm; hướng 90°.** | Thermal relief nối pad bằng bốn nhánh đồng, với khe giữa pad và vùng đồng xung quanh. Các nhánh hạn chế lượng nhiệt truyền sang mảng đồng lớn trong lúc hàn tay. Sau repour, quan sát cả bốn nhánh có còn kết nối thực hay bị đường dây/vật cản cắt mất. Đây là cấu hình chung đang lưu; tab tản nhiệt VOUT của U1 được xử lý theo yêu cầu nhiệt riêng khi bố trí vùng đồng. [16], [34] |
| 11 | Electrical → Short-Circuit / Un-Routed Net | Kiểm chập net và thiếu kết nối. | **Giữ Enabled = True cho cả hai rule; Short-Circuit: Allowed = False.** | Enabled bật hiệu lực rule; Allowed = False yêu cầu báo các nối chập giữa net khác nhau thuộc phạm vi kiểm. Un-Routed Net phát hiện kết nối còn thiếu so với netlist. Việc chạy kiểm Online/Batch được thiết lập trong cấu hình DRC; giữ hai rule hoạt động khi rà PCB sau đi dây và cập nhật polygon. [30] |
| 12 | Polygon GND — Bottom | Vùng đồng hồi GND trong ảnh V2. | **Cách mép bo 0,5 mm; clearance tới đồng khác net 0,254 mm; thermal theo dòng 10.** | 0,5 mm là khoảng lùi polygon đã dùng trong bố trí ảnh, không phải giá trị đọc từ rule Board Outline Clearance. GND là vùng đồng rộng; Width 0,254 mm của đường riêng lẻ không giới hạn bề rộng polygon. Kiểm các vùng cô lập và đoạn thắt sau repour. [10], [34] |
| 13 | Routing Corners | Hình dạng góc đường dây trong ảnh V2. | **Hướng đoạn thẳng 0°/45°/90°; đổi hướng từng lần 45°.** | Chuyển ngang sang dọc bằng đoạn vát chéo 45°; góc trong tại mỗi chỗ gấp là 135°. Chiều dài vát theo chỗ trống và clearance, không đặt một chiều dài hoặc bán kính tùy ý cho toàn bo. [3] |

**Phạm vi ngoại lệ U2 trong ảnh V2:** vùng Top có $35<X<51{,}6\,\mathrm{mm}$ và $23{,}5<Y<40{,}6\,\mathrm{mm}$, lấy gốc ở góc dưới trái bo. Vùng này bao các pad U2 và toàn bộ đoạn 0,127 mm trong ảnh; các đoạn 0,127 mm thực tế nằm trong khoảng X = 35,3–50,8 mm, Y = 24,3–39,8 mm. Khi nhập rule, dùng phạm vi vùng hình học tương ứng, không chỉ chọn các pad bằng InComponent rồi coi là đã áp dụng cho track. Khi bố trí U2 khác ảnh, cập nhật vùng theo vị trí thật của pad và tuyến thoát chân.

**Thiết lập trong Altium:** Design → Rules để đọc giá trị, scope và priority. Giữ rule chung, bổ sung rule riêng khi có căn cứ; rule riêng được ưu tiên trước rule chung cho đúng đối tượng. Design → Classes dùng để nhóm các net có cùng yêu cầu đã xác định. [5]

**Ưu tiên hàn tay:** bố trí đủ khoảng đưa dụng cụ, giữ pad đúng footprint, kiểm dải sơn giữa các chân và cách pad nối vùng đồng. Clearance là khoảng hở tối thiểu giữa mép đồng; thay rule không thay bước chân hoặc làm rộng khe pad sẵn có của IC.

**Vị trí Hình 3.3 — Thiết lập rules:** chụp giá trị, scope và priority thực tế của Clearance, Width, Via Style; ghi căn cứ cho các rule đã sửa.

<div style="height: 140px;"></div>

**Hai ảnh tham khảo V2 — dùng chung thông số mục 3.1–3.2:**

![Top Layer V2 với chú thích thống nhất mục 3.1–3.2](../output/pcb_reference/node_top_reference_v2.png)

![Bottom Layer V2 với chú thích thống nhất mục 3.1–3.2](../output/pcb_reference/node_bottom_reference_v2.png)

*Hai ảnh cùng nhìn từ mặt Top, Bottom chưa lật gương. Bản V2 thay cho ảnh tham khảo trước trong hướng dẫn này. Hình thể hiện đồng và tuyến tham khảo; kết quả DRC Altium, cửa sổ mask, silkscreen và xác nhận bề rộng nguồn là các bước kiểm riêng trước chế tạo.*

# 4. Bố trí linh kiện và hoàn thiện đường mạch

Sau khi chuyển đủ footprint và thiết lập rules, xác định vị trí các khối, đi dây theo thứ tự ưu tiên rồi cập nhật polygon. Đường bao và lỗ cơ khí được hoàn thiện cùng vị trí đầu nối trước khi kiểm tra toàn bo.

## 4.1. Bố trí linh kiện

Lớp Top bố trí phần lớn linh kiện, tín hiệu và đường nguồn; lớp Bottom ưu tiên vùng đồng GND liên tục. Các khối analog và digital được phân khu theo vị trí linh kiện để hạn chế dòng hồi số đi qua vùng đo nhạy. [15]

| Khối | Phương án bố trí | Cơ sở lựa chọn |
|---|---|---|
| Đầu nối | J1/J2/P1 ở mép; H1 và reset dễ thao tác; chừa đầu vít và dây | Thuận lắp hộp, nạp và sửa bo. |
| Quang | D1 ở mép thuận chiếu; U4, R6/C15 sát nhau; đầu vào TIA cùng mặt, ưu tiên ≤ 5 mm và không via | R6 = 10 kΩ và C15 = 100 pF tạo hằng số thời gian 1 µs; ký sinh PCB làm thay đổi hồi tiếp. Thu gọn cụm theo [11]; 5 mm là mục tiêu bố trí, chưa phải giới hạn tính được. |
| Lọc quang | R11/C17 → R12/C18 → PA1; C18 gần ADC | Giữ đúng hai tầng cố định, thu ngắn đoạn sau lọc. |
| CT/BIAS | R2 gần P1; U3 và R4/R5 thành cụm, lấy tín hiệu trực tiếp từ burden | Thu gọn đường analog và vòng dòng [15]. |
| MCU | Xoay phía ADC về analog; tụ nguồn sát chân tương ứng, mục tiêu khoảng 1–3 mm | Tụ 100 nF từng VDD và cặp lọc VDDA thực hiện theo ST AN2586 [13]; bố trí gần chân giảm vòng cấp bù. Khoảng 1–3 mm là mục tiêu layout, không phải khoảng cách hãng bắt buộc. |
| Thạch anh | Y1/C8/C11 sát chân OSC, đường gọn, tránh tín hiệu khác chạy qua | Hai tụ 27 pF cho tải nối tiếp 13,5 pF; điện dung chân và PCB cộng thêm vào tải. Đường ngắn kiểm soát phần ký sinh theo ST AN2867 [12]. |
| Nguồn | J1–U1–tụ vào/ra gần nhau; dành đồng tản nhiệt tại tab U1 | Dựa công suất mất trên U1 và điều kiện nhiệt tại mục 4.1; tab SOT-223 là VOUT nên đồng tản nhiệt thuộc 3,3 V [16]. |
| RS485 | U5 gần J2, C16 sát nguồn; A/B đi cùng nhau, R9 có nhánh ngắn | Giảm stub và vòng ghép nhiễu [14], [17]. |

**Bố trí vùng đồng tản nhiệt U1:**

**Cơ sở từ linh kiện:** U1 LD1117S33TR dùng SOT-223, hạ nguồn 5 V xuống 3,3 V và truyền nhiệt qua pad/tab. Thành phần tổn hao do chênh lệch điện áp là:

$$
P_{\mathrm{U1}}\approx(V_{\mathrm{in}}-V_{\mathrm{out}})I_{\mathrm{out}}
=(5-3{,}3)I_{\mathrm{out}}=1{,}7I_{\mathrm{out}}.
$$

Tại dòng minh họa 0,20 A, công suất này bằng 0,34 W; phép tính đầy đủ cộng ảnh hưởng dòng tĩnh. Nhiệt độ mối nối ước lượng theo:

$$
T_J\approx T_A+P\theta_{JA}.
$$

$T_A$ là nhiệt độ môi trường; $\theta_{JA}$ phụ thuộc package và điều kiện PCB trong phép xác định nhiệt trở. Diện tích đồng tản nhiệt được xác lập từ công suất ở tải lớn nhất của node và điều kiện nhiệt của PCB; mức 0,34 W ở trên minh họa cách tính. Tab SOT-223 thuộc VOUT nên vùng đồng tản nhiệt U1 nối net 3,3 V. [16]

**Khi hoàn thiện:** kiểm công suất ở tải node đã chốt, đường dẫn nhiệt tab–pad–đồng, các chỗ thắt và kết quả đo nhiệt sau lắp. Phép kiểm này tách biệt với kiểm sụt áp đường 5 V/3,3 V.

**Thao tác trên Altium:** đặt đầu nối và lỗ cơ khí trước, tiếp theo là cụm TIA, thạch anh, tụ nguồn và các khối còn lại. Sử dụng Properties → Location / Rotation / Locked; kéo chuột để di chuyển, `Space` để xoay linh kiện đang cầm. Kiểm tra khoảng hàn, hướng cắm dây và mô hình 3D bằng `2`/`3`. [3], [4]

**Vị trí Hình 4.1 — Bố trí linh kiện:** chụp toàn bo trước routing, thể hiện từng khối và các đầu nối.

<div style="height: 140px;"></div>

## 4.2. Đi dây tín hiệu và nguồn

Thứ tự đi dây ưu tiên đầu vào TIA và hồi tiếp → thạch anh → vòng decoupling → analog/ADC → nguồn → RS485 → tín hiệu số còn lại. Các tuyến được kiểm tra cùng đường hồi GND và quy tắc đã thiết lập.

Đường mạch sử dụng góc chuyển hướng **45°**, ưu tiên tuyến ngắn và ít via. Bề rộng tuân theo các rule hiện có đã được đối chiếu ở mục 3.2; đường nguồn và đoạn thu hẹp được kiểm theo tải, chiều dài thực và sụt áp cho phép trước khi điều chỉnh. Đầu vào TIA, hồi tiếp, thạch anh và tụ nguồn được thu ngắn bằng bố trí linh kiện trước khi routing. Cặp A/B đi gần nhau, hạn chế nhánh rẽ và đổi lớp; yêu cầu cân bằng chiều dài được xét theo tốc độ giao tiếp. Trở kháng cáp **120 Ω** là căn cứ chọn R9; hình học A/B trên PCB được xét theo cấu trúc lớp và tuyến đi thực tế. [3], [14]

Vùng đồng sát/dưới đầu vào TIA được đánh giá riêng để giảm điện dung ký sinh; giữ đường hồi quanh vùng này hợp lý. [11]

**Thao tác trên Altium:** Route → Interactive Routing. Bảng phím dưới đây áp dụng theo trạng thái của PCB Editor.

| Phím | Chức năng trong PCB Editor |
|---|---|
| `Space` | Xoay linh kiện đang di chuyển; đổi hướng góc khi đi dây. |
| `Ctrl+W` | Bắt đầu routing khi ở trạng thái chờ; đổi hiển thị clearance khi đang routing. |
| `Shift+Space` | Chuyển kiểu góc trong routing; chọn chế độ 45°. |
| `Shift+W` / `Shift+R` | Chọn width / chuyển chế độ tránh vật cản khi routing. |
| `*` bàn phím số | Chuyển lớp và tạo via theo cấu hình routing. |
| `Backspace` / `Esc` | Lùi đoạn vừa đi / thoát thao tác. |
| `Shift+S` | Chuyển chế độ hiển thị từng lớp. |
| `2` / `3` | Xem 2D / 3D khi đã thoát thao tác tương tác. |
| `Shift+F1` | Hiển thị phím tắt theo thao tác hiện tại. |

Các phím được sử dụng theo ngữ cảnh của editor. [1], [3], [4]

**Vị trí Hình 4.2 — Các tuyến ưu tiên:** chụp cận cảnh TIA, thạch anh, decoupling, ADC và cặp A/B sau routing.

<div style="height: 140px;"></div>

## 4.3. Đổ đồng và hoàn thiện PCB

Polygon GND được bố trí để duy trì đường hồi liên tục dưới tín hiệu. Sau mỗi thay đổi routing, lớp đồng được cập nhật và kiểm tra vùng cô lập, đoạn thắt cổ chai, kết nối pad và vòng dòng tại các tụ nguồn. Vùng tản nhiệt U1 thuộc net 3,3 V theo chân tab VOUT. [10], [15], [16]

**Thao tác trên Altium:** Place → Polygon Pour, chọn lớp và net GND; Tools → Polygon Pours → Repour All. Dùng `Shift+S` quan sát riêng từng lớp. Hoàn thiện silkscreen với mã linh kiện, chân 1, cực tính và nhãn cổng; chữ tuân theo quy tắc tại mục 3.2.

**Vị trí Hình 4.3 — PCB sau đổ đồng:** chụp riêng Top và Bottom để kiểm đường hồi GND và vùng tản nhiệt.

<div style="height: 140px;"></div>

# 5. Kiểm tra và xuất dữ liệu chế tạo

PCB hoàn thiện được kiểm tra trước khi tạo bộ file gửi xưởng. Mỗi lần sửa schematic, footprint hoặc routing đều được đồng bộ và chạy lại các phép kiểm liên quan.

## 5.1. Kiểm tra điện, hình học và lắp ráp

Thiết kế được kiểm tra đồng bộ schematic–PCB, kiểm tra quy tắc điện và hình học, đồng thời quan sát mô hình 3D. Nội dung kiểm tra gồm chập net, thiếu kết nối, khoảng cách, bề rộng, lỗ khoan, lớp mask, ký hiệu cực tính và khoảng lắp ráp. Các lỗi được xử lý và kiểm tra lại sau khi cập nhật polygon. [6], [7]

**Thao tác trên Altium:** Project → Show Differences; Project → Validate PCB Project; Tools → Design Rule Check; Panels → PCB Rules And Violations. Nhấn `2`/`3` để đối chiếu 2D và 3D.

**Vị trí Hình 5.1 — Kết quả kiểm tra:** chụp báo cáo DRC và các ngoại lệ được giải thích, nếu có.

<div style="height: 140px;"></div>

**Vị trí Hình 5.2 — Mô hình lắp ráp:** chụp 3D mặt trên và mặt dưới, thể hiện đầu nối, chiều lắp và lỗ bắt vít.

<div style="height: 140px;"></div>

## 5.2. Xuất và đối chiếu dữ liệu chế tạo

Bộ file đặt PCB trần gồm Gerber của hai lớp đồng, các lớp solder mask, silkscreen sử dụng, đường bao và NC Drill cho lỗ mạ/lỗ không mạ. BOM và bản vẽ lắp được lưu riêng để chuẩn bị linh kiện, hàn và kiểm tra chiều lắp. Các dữ liệu xuất dùng cùng đơn vị, gốc tọa độ và phiên bản thiết kế. [18]

1. Hoàn tất kiểm tra DRC, kết nối còn thiếu, đường bao và lỗ cơ khí.
2. Cấu hình OutJob để xuất Gerber và NC Drill; xuất riêng BOM và bản vẽ lắp.
3. Mở bộ Gerber–khoan bằng trình xem CAM, kiểm thứ tự lớp, vị trí lỗ, cửa sổ hàn và outline kín.
4. Đối chiếu kích thước bo, tenting via, chữ/cực tính và sự trùng khớp giữa pad–lỗ khoan.
5. Đóng gói Gerber và NC Drill của cùng phiên bản để tải lên JLCPCB ở phần 6.

**Thao tác trên Altium:** Add New to Project → Output Job File → Fabrication Outputs / Report Outputs.

**Vị trí Hình 5.3 — Dữ liệu chế tạo:** chụp cấu hình OutJob và Gerber viewer có lớp đồng, mask, outline, khoan.

<div style="height: 140px;"></div>

# 6. Đặt chế tạo PCB tại JLCPCB

Sau khi hoàn thành bộ Gerber–khoan, tải file lên JLCPCB, kiểm hình xem trước và đối chiếu các lựa chọn chế tạo với thiết kế. Chi phí và thời gian giao được xác định trên báo giá của bộ file thực tế.

## 6.1. Đối chiếu cấu hình chế tạo

![Giao diện lựa chọn thông số đặt PCB tại JLCPCB do người dùng cung cấp](hinh_minh_hoa_pcb/09_tuy_chon_dat_pcb_jlcpcb.png)

*Hình 6.1. Giao diện lựa chọn thông số chế tạo tại JLCPCB. Các giá trị trên ảnh là trạng thái tham chiếu; cấu hình đề xuất trình bày trong bảng dưới.*

Phương án chế tạo sử dụng PCB trần hai lớp, sau đó lắp linh kiện và kiểm thử. Các thông số vật liệu, lớp phủ và gia công dưới đây được đề xuất cho lô mẫu; chi phí xác định sau khi tải bộ Gerber hoàn chỉnh.

| Thông số đặt hàng | Lựa chọn đề xuất | Cơ sở lựa chọn |
|---|---|---|
| Base Material / Material Type | FR-4 / FR4 TG135 | Lựa chọn vật liệu theo điều kiện bo mẫu trong phòng và quy trình hàn; nhiệt cục bộ U1 kiểm bằng công suất tại mục 4.1. Tg135 là đặc tính nền, không thay phép tính nhiệt linh kiện [19]. |
| Layers | 2 | Phù hợp cấu trúc Top/Bottom của node. |
| Dimensions | Theo outline cuối | Chiều dài và chiều rộng lấy từ đường bao PCB hoàn chỉnh. |
| PCB Qty / Different Design | 5 / 1 | Một mẫu node, năm bo thử/dự phòng; số bộ linh kiện tính riêng. |
| Product Type | Industrial/Consumer electronics | Phù hợp đồ án. |
| Delivery Format | Single PCB | Nhận bo rời, thuận tự lắp. |
| PCB Thickness | 1.6 mm | Đối chiếu chiều dài chân xuyên bo của J1/P1/J2/H1 và khoảng lắp hộp. |
| PCB Color / Silkscreen | Green / White | Dễ quan sát và đọc nhãn. |
| Surface Finish | ENIG | Chọn theo package LQFP-48 và phương pháp hàn: lớp phủ phẳng thuận căn chân; đánh đổi chi phí theo so sánh công nghệ JLCPCB [20]. |
| Outer Copper Weight | 1 oz | Tương đương khoảng 35 µm mỗi lớp; khớp đầu vào tính đường nguồn tại bảng mục 3.2. Dòng sơ cấp CT đi ngoài bo. |
| Via Covering | Tented | Phủ mask via, giảm đồng hở [21]. |
| Via Plating Method | Not Specified | Xưởng chọn quy trình cho via xuyên có mạ. |
| Min via hole size/diameter | Theo lỗ via nhỏ nhất trong NC Drill cuối | Đối chiếu kích thước via đã kiểm trong bảng mục 3.2 với nhóm công nghệ khoan của xưởng. |
| Board Outline Tolerance | ±0.2 mm Regular | Chừa dung sai này trong hộp. |
| Confirm Production file | Yes | Tải và so file xưởng xử lý trước xác nhận [22]. |
| Mark on PCB | Remove Mark | Giữ nhãn thiết kế; xem phụ phí. |
| Electrical Test | Flying Probe Fully Test | Kiểm điện bo trần; chức năng kiểm sau lắp [23]. |
| Gold Fingers / Castellated Holes | No / No | BOM dùng đầu nối hàn, không có hai dạng cạnh này. |
| Edge Plating / Blind Slots | No / No | Phương án dùng via và lỗ xuyên thông thường. |
| UL Marking / Humidity Indicator Card | No / No | Đề xuất cho lô mẫu, lắp sau nhận; đổi thẻ ẩm nếu có yêu cầu lưu kho. |
| Advanced Options / PCB Remark | Mặc định / để trống | Rà mục mở rộng sau tải Gerber; chỉ ghi yêu cầu đặc biệt thực có. |
| PCB Assembly | Off | Theo phương án tự lắp. |
| Stencil | Off khi hàn mỏ hàn | Chuyển On nếu in kem hàn để khò/reflow. |

**Ý nghĩa đồng 1 oz:** khối lượng đồng 1 ounce trên mỗi foot vuông diện tích, tương đương độ dày danh định khoảng 35 µm cho mỗi lớp ngoài. Đây là thông số chế tạo được lựa chọn cho bo; phép tính đường nguồn và cấu hình đơn hàng sử dụng cùng độ dày đồng.

ENIG được đề xuất nhờ bề mặt pad phẳng, thuận lợi khi căn chỉnh và hàn MCU LQFP-48. HASL có chì hoặc LeadFree HASL có chi phí thấp hơn nhưng độ phẳng kém hơn; OSP phù hợp với quy trình kiểm soát lưu kho, cầm nắm và thời gian lắp. Tùy chọn Confirm Production file được đặt Yes để kiểm tra dữ liệu xưởng xử lý trước khi sản xuất. [20], [22]

Lớp mask được xuất với tenting cho via và mở tại pad linh kiện THT để hàn. Tented là phương pháp phủ mask lên via; lỗ linh kiện được xác định riêng theo kích thước chân và dung sai lắp. Giá trị Tg135 mô tả đặc tính chuyển trạng thái của vật liệu nền, còn nhiệt độ làm việc được đánh giá theo điều kiện của toàn mạch. [19], [21]

## 6.2. Tải file và xác nhận sản xuất

1. Tải bộ Gerber–khoan đã kiểm ở mục 5.2, chọn số lượng và đối chiếu kích thước xưởng nhận diện với outline.
2. Chọn cấu hình tại mục 6.1; kiểm hai lớp, độ dày bo/đồng, màu sơn, bề mặt và tùy chọn via. Nếu cấu hình thay đổi so với thiết kế, kiểm lại các rules và phép tính chịu ảnh hưởng trước khi tiếp tục.
3. Xem báo giá, thông tin giao hàng và chọn xác nhận file sản xuất.
4. Khi có file xưởng xử lý, tải về và so với bản đã gửi: đường bao, khoan, đồng, mask, chữ và chiều bo. [22]
5. Xác nhận sản xuất sau khi xử lý các sai khác; lưu cấu hình đơn hàng cùng bộ file và phiên bản PCB.

**Vị trí Hình 6.2 — Cấu hình chế tạo cuối:** chụp thông số sau khi tải Gerber, thể hiện kích thước bo và các tùy chọn đã thống nhất.

<div style="height: 140px;"></div>

# 7. Hàn lắp linh kiện

Sau khi nhận và kiểm PCB trần, hàn theo thứ tự **nguồn → MCU → dòng/BIAS → quang → RS485 và đầu nối còn lại**. Mỗi khối được kiểm sơ bộ trước khi chuyển bước để xác định sai lệch ngay tại giai đoạn vừa lắp. Trong từng khối, hàn linh kiện thấp trước linh kiện cao và chừa lối tiếp cận mỏ hàn.

## 7.1. Chuẩn bị và kiểm tra PCB trần

1. Đối chiếu bo nhận được với bản vẽ lắp: chiều linh kiện, ký hiệu chân 1, cực tụ, tên đầu nối và phiên bản PCB.
2. Quan sát hai mặt dưới kính phóng đại, kiểm pad bong, đường đứt, cầu đồng, lỗ bị bít và sai lệch lớp mask.
3. Khi bo chưa cấp điện, đo giữa 5 V–GND, 3,3 V–GND và 5 V–3,3 V để phát hiện nối tắt ngoài ý muốn; đối chiếu với schematic. Ghi kết quả trước khi lắp để làm mốc so sánh.
4. Phân linh kiện theo khối và mã vị trí. Kiểm điện trở bằng đồng hồ; kiểm tụ bằng nhãn bao bì hoặc máy đo phù hợp, vì nhiều tụ SMD không có mã trên thân.
5. Chuẩn bị mỏ hàn điều chỉnh nhiệt, đầu hàn nhỏ dạng dẹt phù hợp pad, nhíp, thiếc, flux điện tử, dây hút thiếc, kính phóng đại, đồng hồ và nguồn có giới hạn dòng. Dùng giá giữ bo, hút khói và biện pháp chống tĩnh điện khi thao tác IC. [24]

**Vị trí Hình 7.1 — PCB trần và linh kiện chuẩn bị:** ảnh hai mặt bo, mã phiên bản và linh kiện đã phân nhóm.

<div style="height: 140px;"></div>

## 7.2. Phương pháp hàn và kiểm tra mối hàn

Nhiệt độ mỏ, thời gian tiếp xúc và quy trình khò được chọn theo hợp kim thiếc, flux và giới hạn hàn của đúng mã linh kiện. Nhiệt độ hiển thị của máy khò là nhiệt khí tại hệ thống, khác với nhiệt độ thực trên linh kiện; quá trình reflow được kiểm soát theo profile của kem hàn và linh kiện.

| Loại linh kiện / công việc | Cách thực hiện | Điểm cần chú ý |
|---|---|---|
| Điện trở, tụ 0805 | Phủ ít flux; tráng một lượng thiếc nhỏ lên một pad; dùng nhíp đặt linh kiện và hàn cố định đầu đó, sau đó hàn đầu còn lại | Hai đầu nằm trên pad; tránh dựng linh kiện, lệch tâm và ép thân tụ gốm khi còn nóng. |
| IC SOIC-8 | Xác định chân 1, căn toàn bộ chân; cố định hai chân chéo, kiểm lại rồi hàn các chân còn lại | Phân biệt dấu chân 1 trên IC với dấu linh kiện khác; kiểm chân không chạm pad và cầu thiếc. |
| MCU LQFP-48 | Căn đủ bốn hàng chân, cố định hai góc đối diện; phủ flux và hàn từng hàng bằng lượng thiếc nhỏ | Quan sát dưới kính sau mỗi hàng; sửa lệch trước khi hàn tiếp. Có thể dùng drag soldering với đầu hàn phù hợp [24]. |
| Cầu thiếc giữa chân | Bổ sung flux, dùng dây hút thiếc và đầu hàn phù hợp để lấy phần dư | Khi dây hút dính vào pad, làm chảy thiếc trước khi nhấc; tránh kéo làm bong pad [25]. |
| Pad lớn, tab U1, chân nối vùng đồng | Dùng đầu hàn có diện tích tiếp xúc phù hợp để truyền nhiệt vào pad và chân | Tăng khả năng truyền nhiệt trước khi tăng nhiệt độ hoặc kéo dài thời gian giữ mỏ. |
| Terminal, jack và header | Cố định một chân, chỉnh thẳng/vuông góc rồi hàn các chân còn lại | Mối hàn bám cả chân và pad; bảo đảm lỗ cắm, vít kẹp dây và nhựa đầu nối không bị thiếc hoặc nhiệt làm hỏng. |

Sau mỗi cụm, kiểm mối hàn đã bám chân/pad, chân bị hở, lượng thiếc dư và mạt thiếc. Độ bóng mối hàn phụ thuộc hợp kim nên được đánh giá cùng hình dạng và độ thấm ướt.

Chỉ cấp điện sau khi bo nguội, làm sạch phù hợp với loại flux và khô hoàn toàn. Trước khi hàn tiếp, ngắt nguồn ngoài, ST-Link và các dây giao tiếp; chờ tụ xả rồi kiểm điện áp còn lại. Mỗi lần cấp thử dùng giới hạn dòng theo tải đã lắp. Khi xuất hiện dòng bất thường hoặc linh kiện nóng nhanh, ngắt nguồn và kiểm lại khối vừa lắp. [24], [25]

## 7.3. Hàn khối nguồn

**Linh kiện:** U1 LD1117S33TR, C19 100 nF, C1 tantalum 10 µF/16 V, C2 tantalum 22 µF/16 V và J1.

1. Hàn C19, sau đó U1; kiểm hướng IC và các pad nguồn trước khi hàn tab.
2. Hàn C1 và C2 đúng cực. Xác định cực từ datasheet/nhãn đúng loại tụ và dấu trên PCB; tụ tantalum thường đánh dấu cực dương, khác cách đánh dấu thường gặp trên tụ hóa nhôm. [26]
3. Hàn J1 để cấp thử khối nguồn; xác định đúng các chân tiếp điểm và chân chuyển mạch nếu jack có chân phụ.
4. Đo lại các đường nguồn với GND khi chưa cấp điện. Chờ giá trị ổn định để phân biệt quá trình nạp tụ với nối tắt; tiếng bíp đơn lẻ không đủ để kết luận chập.
5. Cấp 5 V qua J1 bằng nguồn có giới hạn dòng phù hợp với riêng khối đã lắp. Đo 5 V tại đầu vào U1, điện áp đầu ra và dòng tiêu thụ; quan sát nhiệt U1 và các tụ.
6. Đánh giá đầu ra theo điều kiện tải của LD1117; phép thử khi chưa lắp các khối còn lại là kiểm tra sơ bộ. Điện áp và nhiệt tiếp tục được kiểm sau mỗi lần tăng tải. [16]

**Lưu ý:** tab U1 thuộc VOUT/3,3 V; tránh tạo cầu sang GND hoặc VIN. Giữ thời gian gia nhiệt tụ trong giới hạn của linh kiện thực; tránh chạm đầu mỏ vào thân tụ tantalum. [16], [26]

**Điều kiện chuyển bước:** đúng cực nguồn, không có nối tắt bất thường, điện áp đầu ra phù hợp và không có biểu hiện quá dòng/nóng nhanh chưa xử lý.

**Vị trí Hình 7.2 — Khối nguồn sau hàn:** ảnh cực C1/C2, chân và tab U1; kèm ảnh phép đo điện áp đầu ra.

<div style="height: 140px;"></div>

## 7.4. Hàn khối vi điều khiển

**Linh kiện:** U2 STM32F103C8T6; C3–C6, C9/C10; Y1 và C8/C11; R1, C7, nút reset BT1 và header SWD H1.

1. Ngắt nguồn, hàn điện trở và tụ thấp quanh MCU; phân biệt C8/C11 27 pF với tụ nguồn 100 nF và tụ 1 µF/10 µF.
2. Hàn U2 theo phương pháp LQFP-48 tại mục 7.2. Kiểm chân 1 và toàn bộ bốn cạnh trước khi cấp điện.
3. Hàn Y1, C8/C11, BT1 và H1; tránh giữ nhiệt lâu trên thạch anh và tránh thiếc nối sang các pad không cùng net.
4. Kiểm đường nguồn MCU, BOOT0, reset, SWDIO và SWCLK so với schematic. Đo các chân nghi ngờ có cầu thiếc bằng cách đối chiếu net; một số chân GND hoặc VDD nối chung là kết nối chủ ý.
5. Cấp nguồn có giới hạn dòng, đo VDD/VDDA và kiểm nhiệt U2.
6. Nối ST-Link theo đúng H1 để kiểm nhận MCU và nạp chương trình kiểm tra. Nguồn tham chiếu của ST-Link được đấu theo đúng thiết bị sử dụng; tránh cấp đồng thời hai nguồn vào đường 3,3 V. Ngắt ST-Link trước khi hàn các khối tiếp theo.

**Lưu ý:** nhận MCU qua SWD xác nhận đường nạp hoạt động; thạch anh ngoài được kiểm riêng bằng chương trình sử dụng HSE. Các tụ nguồn tương ứng được lắp đầy đủ trước khi cấp điện cho U2. [13]

**Điều kiện chuyển bước:** nguồn MCU phù hợp, đã xử lý cầu/hở chân, nhận được MCU qua SWD và reset hoạt động theo chương trình thử.

**Vị trí Hình 7.3 — Khối MCU sau hàn:** ảnh bốn hàng chân U2, thạch anh và kết quả nhận chip qua ST-Link.

<div style="height: 140px;"></div>

## 7.5. Hàn khối đo dòng và điện áp BIAS

**Linh kiện:** R2 150 Ω, R4/R5 10 kΩ, R3 1 kΩ, C12 100 nF, C13 100 nF và U3 MCP6002-I/SN.

1. Hàn các R/C của khối, sau đó hàn U3 đúng chân 1.
2. Kiểm giá trị R2, R3, R4/R5 và đường hồi tiếp hai kênh U3; loại bỏ cầu thiếc ở chân vào/ra.
3. Làm sạch vùng BIAS và đầu vào analog, để khô rồi đo lại nguồn–GND.
4. Khi chưa nối CT, cấp nguồn và đo điểm chia áp R4/R5 cùng đầu ra bộ đệm BIAS. Giá trị thiết kế khoảng 1,65 V với nguồn 3,3 V; kết quả thực được ghi cùng điện áp nguồn đo được.
5. Đo đầu ra bộ đệm dòng và phía ADC khi đầu vào CT chưa có dòng để kiểm mức nền theo schematic. Ngắt nguồn trước khi tiếp tục lắp.

**Lưu ý:** P1 và dây CT được lắp/nối ở giai đoạn hoàn thiện. Khi thử CT có dòng sơ cấp, bảo đảm thứ cấp nối đúng mạch burden; việc đóng/cắt tải thực hiện theo bố trí thử đã xác định.

**Điều kiện chuyển bước:** BIAS và mức nền có giá trị phù hợp mạch, không có dấu hiệu chập hoặc U3 nóng bất thường.

**Vị trí Hình 7.4 — Khối dòng và BIAS sau hàn:** ảnh U3, R2, mạng chia áp và phép đo BIAS.

<div style="height: 140px;"></div>

## 7.6. Hàn khối đo quang

**Linh kiện:** U4 MCP6002-I/SN, D1 BPW 34 S-Z, R6 10 kΩ, C15 100 pF, C14 100 nF, R11/R12 1 kΩ và C17/C18 10 nF.

1. Hàn mạng hồi tiếp R6/C15, tụ nguồn C14 và hai tầng lọc R11/C17, R12/C18; kiểm riêng các giá trị 100 pF, 10 nF và 100 nF.
2. Hàn U4 đúng chân 1, kiểm hồi tiếp TIA và cấu hình kênh còn lại theo sơ đồ.
3. Hàn D1 sau khi hoàn thành các mối gần cảm biến. Đối chiếu A/K theo đúng mã và package; giữ bề mặt nhận sáng sạch, tránh dụng cụ và flux chạm mặt quang.
4. Làm sạch phần dư flux quanh đầu vào TIA bằng phương pháp phù hợp linh kiện, rồi để khô hoàn toàn. Vết bẩn và đường rò tại đầu vào có thể làm sai lệch tín hiệu quang. [11]
5. Cấp nguồn, che sáng và đo mức nền; sau đó chiếu sáng để quan sát thay đổi đầu ra U4 và ADC. Kiểm tra đáp ứng chi tiết được thực hiện ở phần 8.

**Lưu ý:** kiểm tra trên nguyên mạch hai tầng RC đã lắp đủ. Khi đầu ra sát giới hạn nguồn, kiểm điều kiện chiếu sáng, cực D1, BIAS và hồi tiếp trước khi kết luận lỗi hàn; ánh sáng mạnh có thể làm mạch bão hòa.

**Điều kiện chuyển bước:** đúng linh kiện/cực tính, vùng TIA sạch, có đáp ứng với ánh sáng trong điều kiện thử và không có bất thường về nguồn/nhiệt.

**Vị trí Hình 7.5 — Khối quang sau hàn:** ảnh cận cảnh D1, hồi tiếp TIA, hai tầng lọc và trạng thái che/chiếu sáng.

<div style="height: 140px;"></div>

## 7.7. Hàn khối RS485 và đầu nối còn lại

**Linh kiện:** U5 MAX3485ESA+, C16 100 nF, R7 10 kΩ, R8/R10 330 Ω, R9 120 Ω/1206, terminal P1 và J2.

1. Hàn các R/C của khối RS485, sau đó U5. Phân biệt R9 120 Ω với các điện trở 1 kΩ và giữ đúng package 1206.
2. Kiểm chân nguồn, DI, RO, DE, /RE và A/B theo schematic; kiểm R7 và mạng bias/kết thúc đường truyền trước khi nối cáp. [17]
3. Hàn P1 và J2 ở cuối để các linh kiện cao không che thao tác với IC. Cố định một chân, kiểm đầu nối áp sát bo và đúng hướng cắm dây rồi hàn các chân còn lại.
4. Kiểm A/B/GND trên J2 và đường từ P1 tới burden bằng đồng hồ khi ngắt nguồn. Giá trị đo giữa A/B có ảnh hưởng mạng điện trở và IC; đối chiếu sơ đồ thay vì chỉ dựa tiếng bíp.
5. Cấp nguồn để kiểm điện áp và nhiệt U5; sau đó nối gateway có nguồn/mass phù hợp, kiểm một chu kỳ gửi yêu cầu–nhận phản hồi. Các phép thử bản tin và đánh giá lỗi được ghi ở phần 8.

**Lưu ý:** kiểm đúng nhãn A/B hai đầu trước khi thử. Mạng R8/R9/R10 trên PCB được lắp theo thiết kế; cấu hình kết thúc/bias toàn tuyến được đối chiếu với module gateway thực trước khi chạy thử. [14]

**Điều kiện chuyển bước:** đầu nối chắc, đúng net, không có chập nguồn và đường truyền có thể thực hiện phép thử giao tiếp.

**Vị trí Hình 7.6 — RS485 và đầu nối sau hàn:** ảnh U5, R9, P1/J2 và nhãn dây A/B/GND.

<div style="height: 140px;"></div>

## 7.8. Hoàn thiện và ghi nhận quá trình lắp ráp

Sau khi lắp đủ linh kiện, kiểm lại hai mặt bo dưới kính, thu dọn đầu chân thừa và mạt thiếc, làm sạch phù hợp loại flux và để khô. Đối chiếu lần cuối số lượng, giá trị, chiều lắp và các đầu nối trước khi chuyển sang kiểm thử toàn mạch ở phần 8.

| Giai đoạn | Linh kiện/khối vừa hàn | Kết quả kiểm tra sơ bộ | Sửa lỗi đã thực hiện | Ảnh |
|---|---|---|---|---|
| Nguồn | … | … | … | Hình 7.2 |
| MCU | … | … | … | Hình 7.3 |
| Dòng và BIAS | … | … | … | Hình 7.4 |
| Quang | … | … | … | Hình 7.5 |
| RS485 và đầu nối | … | … | … | Hình 7.6 |

Hồ sơ lắp ráp gồm ảnh toàn cảnh, cận cảnh mối hàn, số đo sơ bộ và nội dung sửa lỗi của từng khối.

# 8. Kết quả PCB và kiểm thử toàn mạch

## 8.1. Kết quả chế tạo PCB

Hình 8.1 dành cho ảnh PCB node sau chế tạo và lắp linh kiện, thể hiện bố trí thực tế ở mặt trên và mặt dưới của bo.

**Vị trí Hình 8.1 — PCB node sau lắp ráp:** ảnh mặt trên và mặt dưới.

<div style="height: 140px;"></div>

## 8.2. Kiểm thử và ghi nhận kết quả

Kiểm thử toàn mạch được thực hiện sau khi hoàn thành các phép kiểm sơ bộ trong quá trình hàn. Trước khi đo, ghi phiên bản PCB/firmware, nguồn cấp, cấu hình lấy mẫu, tốc độ RS485 và thiết bị tham chiếu. Kết quả được điền từ số đo trên bo thực.

**Trình tự kiểm thử:**

1. **Nguồn:** khi ngắt điện, kiểm lại cực nguồn và các điểm nghi nối tắt. Cấp 5 V với giới hạn dòng theo tải đã lắp; đo đầu vào U1, đầu ra 3,3 V, VDD/VDDA của U2 và nguồn U3–U5. Ghi dòng toàn bo và nhiệt U1 khi MCU lấy mẫu, khi truyền RS485 và khi chạy liên tục.
2. **MCU:** kiểm nhận chip qua SWD, nạp firmware, thử reset và chương trình sử dụng HSE 8 MHz. Ghi trạng thái khởi động và cấu hình clock thực dùng cho lấy mẫu, truyền thông.
3. **BIAS:** đo nguồn 3,3 V thực, điểm chia R4/R5 và đầu ra bộ đệm U3B. Với hai điện trở bằng nhau, mức nền thiết kế bằng nửa điện áp nguồn; so số đo BIAS với giá trị này trước khi thử tín hiệu dòng/quang.
4. **Đo dòng:** nối CT đúng burden R2, bắt đầu ở mức tải thấp rồi tăng trong dải đã xác định của mạch. Tại mỗi mức, ghi dòng tham chiếu, dạng sóng trước/sau R3–C12 và kết quả ADC; kiểm mức nền, đỉnh tín hiệu và hiện tượng cắt đỉnh. Tỷ số CT 1000:1 được dùng để tính dòng thứ cấp; giới hạn đo còn phụ thuộc burden, biên độ đầu ra op-amp và ADC.
5. **Đo quang:** cố định vị trí và khoảng cách nguồn sáng, đo khi che sáng rồi chiếu sáng liên tục và xung. Đo đầu ra TIA, điểm giữa hai tầng RC và ADC_LIGHT trên nguyên mạch R11/C17–R12/C18. Ghi mức nền, biên độ, thời gian lên/xuống và độ trễ; đồng thời lưu dạng sóng kích sáng để đối chiếu thời điểm đáp ứng.
6. **RS485 và toàn hệ thống:** nối A/B/GND tới gateway, ghi tốc độ truyền và cấu hình đường dây. Cho gateway gửi yêu cầu, node trả lời trong khi lấy mẫu; đếm bản tin gửi, nhận hợp lệ, lỗi và hết thời gian chờ. Khi thử liên tục, ghi thời gian chạy, hiện tượng reset, gián đoạn dữ liệu và nhiệt độ U1.

| Khối kiểm thử | Cách kiểm tra | Kết quả cần ghi | Số liệu thực tế |
|---|---|---|---|
| Nguồn | Cấp 5 V, đo đầu ra U1 và dòng cấp; theo dõi nhiệt U1 | Điện áp 3,3 V, dòng tiêu thụ, nhiệt độ và thời gian chạy | … |
| Vi điều khiển | Kết nối ST-Link qua SWD, nạp chương trình và nhấn reset | Kết quả nhận chip, nạp và khởi động lại | … |
| BIAS | Đo đầu ra bộ đệm điện áp nền | Điện áp DC so với giá trị thiết kế 1,65 V | … |
| Đo dòng | Cấp các mức tải thử, đo dòng tham chiếu và tín hiệu tới ADC | Dòng tải, biên độ tín hiệu, giá trị ADC và sai lệch phép đo | … |
| Đo quang | Chiếu sáng liên tục và xung; đo trước/sau hai tầng lọc trên nguyên mạch | Mức nền, biên độ và thời gian đáp ứng tại các điểm đo | … |
| RS485 | Cho gateway gửi yêu cầu và node trả lời | Baudrate, số bản tin gửi/nhận và số bản tin lỗi | … |

**Căn cứ đánh giá:** nguồn và tín hiệu nằm trong điều kiện hoạt động của LD1117, STM32F103C8T6, MCP6002 và MAX3485ESA+; biên độ đưa vào ADC được đối chiếu với VDDA thực. Sai số đo dòng được tính so với thiết bị tham chiếu; đáp ứng quang và tỷ lệ lỗi truyền thông được đối chiếu yêu cầu của hệ thống đã xác định trước phép thử. [16], [17], [35], [36]

Với dòng tham chiếu khác 0, sai số tương đối được tính bằng:

$$
\varepsilon_I=\frac{\left|I_{\mathrm{PCB}}-I_{\mathrm{tham\ chiếu}}\right|}{I_{\mathrm{tham\ chiếu}}}\times100\%.
$$

Tại mức 0 A, ghi độ lệch nền và nhiễu thay cho sai số tương đối. Báo cáo kết quả gồm số đo, điều kiện thử và kết luận theo tiêu chí đã đặt; các ô kết quả chỉ được điền sau khi đo.

Mỗi phép thử ghi kèm điều kiện tải hoặc chiếu sáng, thiết bị đo và ảnh cách mắc đo hoặc dạng sóng tương ứng trong mục này. Khi phát hiện sai lệch, ghi rõ điểm đo, hiện tượng, nguyên nhân xác định được và kết quả đo lại sau hiệu chỉnh.

# 9. Tài liệu tham khảo

Các tài liệu được truy cập ngày 11/11/2026. Thông số đề xuất của thiết kế được phân biệt với giới hạn và khuyến nghị của nhà sản xuất.

[1] Altium, [Shortcuts](https://www.altium.com/documentation/altium-designer/shortcut-keys). Phím theo ngữ cảnh, trợ giúp F1/Shift+F1 và menu accelerator.

[2] Altium, [Schematic Editor & Schematic Library Editor Shortcuts](https://www.altium.com/documentation/altium-designer/shortcut-keys/schematic-editors). Thao tác schematic và đối tượng.

[3] Altium, [PCB Editor & PCB Library Editor Shortcuts](https://www.altium.com/documentation/altium-designer/shortcut-keys/pcb-editors). Đơn vị, lưới, routing, góc, via, hiển thị và ngữ cảnh phím.

[4] Altium, [Placing Components and Routing the Board](https://www.altium.com/documentation/altium-designer/tutorial/component-placement-routing-board). Di chuyển/xoay linh kiện, Interactive Routing và xem 3D.

[5] Altium, [PCB Design Rule Types](https://www.altium.com/documentation/altium-designer/pcb/design-rule-types). Hệ rule/constraint, scope và phương pháp quản lý; tra các rule con tại danh mục tương ứng khi triển khai.

[6] Altium, [Validating Your Design Project](https://www.altium.com/documentation/altium-designer/schematic/design-validation). Project Options, validation, Messages và No ERC.

[7] Altium, [Keeping the Schematics & PCB Synchronized](https://www.altium.com/documentation/altium-designer/sch-pcb/keeping-synchronized). Comparator, Show Differences, cập nhật và ECO.

[8] Altium, [Defining the Board Shape](https://www.altium.com/documentation/altium-designer/pcb/defining-board-shape). Biên bo và các chế độ định nghĩa Board Shape.

[9] JLCPCB, [PCB Manufacturing & Assembly Capabilities](https://jlcpcb.com/capabilities/pcb-capabilities/). Đối chiếu đường đồng, khoảng cách, khoan, mask, silk và phạm vi dịch vụ controlled impedance cho phương án đặt tại JLCPCB.

[10] Altium, [Polygons on Signal Layers](https://www.altium.com/documentation/altium-designer/pcb/signal-layer-polygons). Polygon, net, connection style, chỉnh sửa và Repour All.

[11] Luis Orozco, Analog Devices, [Optimizing Precision Photodiode Sensor Circuit Design](https://www.analog.com/en/resources/technical-articles/optimizing-precision-photodiode-sensor-circuit-design.html), các phần “DC Considerations” và “AC Considerations”. Dòng rò, điện dung ký sinh và hồi tiếp TIA.

[12] STMicroelectronics, [AN2867 — Guidelines for oscillator design on STM8AF/AL/S and STM32 MCUs/MPUs](https://www.st.com/resource/en/application_note/an2867-oscillator-design-guide-for-stm8afals-stm32-mcus-and-mpus-stmicroelectronics.pdf), Rev 25, mục 7 “Tips for improving oscillator stability”, đặc biệt 7.1 và các hình layout. Dùng nguyên tắc bố trí, không lấy ví dụ khác để thay giá trị tụ của BOM.

[13] STMicroelectronics, [AN2586 — Getting started with STM32F10xxx hardware development](https://www.st.com/resource/en/application_note/an2586-getting-started-with-stm32f10xxx-hardware-development-stmicroelectronics.pdf), Rev 8, mục 2.2 và mục 6.1–6.4, đặc biệt 6.4 “Decoupling”, trang 21. Decoupling VDD, VDDA và vòng nguồn.

[14] Texas Instruments, [The RS-485 Design Guide — SLLA272D](https://www.ti.com/lit/an/slla272d/slla272d.pdf), mục 3, 5–7. Topology, twisted pair, kết thúc hai đầu, stub và fail-safe bias.

[15] Kevin Chesser và May Porley, Analog Devices, [What Are the Basic Guidelines for Layout Design of Mixed-Signal PCBs?](https://www.analog.com/en/resources/analog-dialogue/articles/2022/09/02/02/40/what-are-the-basic-guidelines-for-layout-design-of-mixed-signal-pcbs.html), các phần component placement và ground plane. Phân khu, vòng dòng và mặt phẳng tham chiếu.

[16] STMicroelectronics, [LD1117](https://www.st.com/resource/en/datasheet/ld1117.pdf), pin configuration SOT-223, application information và thermal information. Tab VOUT, tụ và tản nhiệt.

[17] Analog Devices, [MAX3483–MAX3491](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX3483-MAX3491.pdf), pin description và applications information. MAX3485 3,3 V, điều khiển hướng và bố trí nguồn.

[18] Altium, [Preparing Manufacturing Data with Output Jobs](https://www.altium.com/documentation/altium-designer/preparing-for-manufacture/output-jobs). OutJob, fabrication, assembly, BOM và báo cáo validation.

[19] JLCPCB, [PCB Base Materials](https://jlcpcb.com/help/article/jlcpcb-base-material). Phân biệt FR-4 với các nhóm nền khác; lựa chọn laminate/Tg cụ thể đối chiếu giao diện báo giá và dữ liệu vật liệu khi chốt đơn.

[20] JLCPCB, [Surface Finishes Guide: HASL, ENIG, and OSP](https://jlcpcb.com/help/article/jlcpcb-surface-finish). Độ phẳng, khả năng hàn, lưu trữ và đánh đổi của từng bề mặt.

[21] JLCPCB, [Via Covering: Tented, Untented, Plugged, Epoxy-Filled and Copper-Filled](https://jlcpcb.com/help/article/pcb-via-covering). Phủ mask, phân biệt via với pad THT và giới hạn che lỗ.

[22] JLCPCB, [How to Confirm the Production File](https://jlcpcb.com/help/article/how-to-confirm-the-production-file). Chọn bước xác nhận, tải file xưởng xử lý và kiểm trước khi tiếp tục sản xuất.

[23] JLCPCB, [PCB Functional Testing](https://jlcpcb.com/blog/pcb-functional-testing-guide). Phân biệt kiểm điện PCB trần và kiểm chức năng sau lắp.

[24] JLCPCB, [SMD Rework Guide](https://jlcpcb.com/blog/smd-rework-guide). Dụng cụ, thao tác SOIC/QFP, kiểm mối hàn và cấp nguồn có giới hạn dòng.

[25] JLCPCB, [Using Solder Flux for SMD Component Repair](https://jlcpcb.com/blog/how-to-use-solder-flux-for-smd-rework-and-repair). Lựa chọn flux, dùng dây hút thiếc, làm sạch và bảo vệ pad khi sửa hàn.

[26] KYOCERA AVX, [TAJ Series](https://datasheets.kyocera-avx.com/TAJ.pdf), phần “Marking” và “Polarity Band (Anode+)”; [Technical Summary and Application Guidelines](https://www.kyocera-avx.com/docs/techinfo/TechSumAppGuide.pdf). Tham khảo cực tính và hướng dẫn ứng dụng tụ tantalum; điều kiện hàn cuối cùng lấy theo đúng mã tụ sử dụng.

[27] Larry Spaziani, Texas Instruments, [DN-71 — Using Copper PCB Etch for Low Value Resistance](https://www.ti.com/lit/an/slua236/slua236.pdf). Quan hệ điện trở với chiều dài, bề rộng, chiều dày đường đồng và điện trở suất theo nhiệt độ; dùng cho phép tính sụt áp, không thay đánh giá tải nhiệt.

[28] JLCPCB, [Basic Design of Solder Mask](https://jlcpcb.com/blog/basic-design-of-solder-mask). Cửa sổ mask, expansion và dải mask giữa pad; đối chiếu giới hạn công nghệ hiện hành tại [9].

[29] Altium, [Routing Rule Types](https://www.altium.com/documentation/altium-designer/pcb/design-rule-types/routing). Width và Routing Via Style; ý nghĩa Min, Preferred, Max.

[30] Altium, [Electrical Rule Types](https://www.altium.com/documentation/altium-designer/pcb/design-rule-types/electrical). Clearance, Short-Circuit và Un-Routed Net.

[31] Altium, [Manufacturing Rule Types](https://www.altium.com/documentation/altium-designer/pcb/design-rule-types/manufacturing). Vành khuyên, lỗ khoan, khoảng lỗ, mép bo và silkscreen.

[32] Altium, [Mask Rule Types](https://www.altium.com/documentation/altium-designer/pcb/design-rule-types/mask). Solder Mask Expansion và quan hệ cửa sổ mask với pad.

[33] Altium, [Placement Rule Types](https://www.altium.com/documentation/altium-designer/pcb/design-rule-types/placement). Kiểm khoảng cách và biên linh kiện.

[34] Altium, [Plane Rule Types](https://www.altium.com/documentation/altium-designer/pcb/design-rule-types/plane). Polygon Connect Style, thermal relief và nối trực tiếp.

[35] STMicroelectronics, [STM32F103x8/xB — DS5319](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf). Điều kiện nguồn, dòng tiêu thụ theo chế độ, ADC và package LQFP-48 của STM32F103C8T6.

[36] Microchip, [MCP6001/1R/1U/2/4 — DS20001733L](https://ww1.microchip.com/downloads/aemDocuments/documents/MSLD/ProductDocuments/DataSheets/MCP6001-1R-1U-2-4-1-MHz-Low-Power-Op-Amp-DS20001733L.pdf). Nguồn cấp, dòng tĩnh, tải đầu ra và package SOIC-8 của MCP6002.

[37] JLCPCB, [PCB Thickness Guide: Standard Layers, Impedance and JLCPCB Capabilities](https://jlcpcb.com/blog/standard-pcb-thickness). Độ dày danh định 1,6 mm là lựa chọn tiêu chuẩn phổ biến; dùng làm căn cứ đề xuất độ dày đặt hàng ban đầu.
