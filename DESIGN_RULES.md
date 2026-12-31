# Quy tắc ưu tiên

- **Giải thích thiết kế bằng câu khẳng định, nêu thẳng lý do chọn và tác dụng trong mạch.** Áp dụng cho toàn bộ tài liệu module và PCB. Không chèn câu phủ định hoặc tự bình luận về mức độ chứng minh như “chưa phải yêu cầu tốc độ”, “không phải căn cứ lựa chọn”, “chỉ là khả năng cấu hình” vào đoạn giải thích. Viết rõ linh kiện đáp ứng yêu cầu nào, thông số hoặc phép tính dẫn đến tác dụng gì và tác dụng đó phục vụ hệ thống ra sao. Khi kết luận phụ thuộc điều kiện, nêu trực tiếp điều kiện bằng cấu trúc “Với… thì…”. Chỉ trình bày kết luận có căn cứ; nội dung thiếu căn cứ xử lý theo quy tắc tính chính xác bên dưới.

- **Không để một file Markdown chỉ có duy nhất một heading cấp 1 (`#`).** Không dùng H1 làm tiêu đề bao toàn file; dùng H1 cho các phần nội dung chính. Khi gặp cấu trúc một H1 tiêu đề và các phần bên dưới bắt đầu từ H2, bỏ tiêu đề bao ngoài và nâng các heading còn lại một cấp (`##` → `#`, `###` → `##`, …), giữ nguyên nội dung và số thứ tự. Quy tắc áp dụng cho toàn bộ tài liệu trong dự án.

**Phần người dùng đã xóa phải tiếp tục được để xóa. Không tự thêm lại, kể cả dưới cách diễn đạt hoặc vị trí khác. Chỉ khôi phục khi người dùng yêu cầu rõ ràng.**

Bản hiện tại trên đĩa là cơ sở chỉnh sửa. Quy tắc này áp dụng cho cả đoạn mở đầu và phần giới thiệu; không mặc định chúng phải được bổ sung vào mỗi tài liệu.

**Giữ nguyên những phần người dùng đã tự chỉnh sửa.** Trước mỗi lần sửa file, đọc bản hiện tại trên đĩa. Nếu nhận thấy một phần đã được người dùng chỉnh sửa từ trước, không tự ý sửa lại, viết lại, định dạng lại hoặc ghi đè phần đó, trừ khi người dùng yêu cầu chỉnh sửa chính phần đó. Không dùng bản cũ để thay thế nội dung hiện tại. Nếu không chắc phần đó có phải do người dùng chỉnh sửa hay không, giữ nguyên; nếu cần thay đổi để thực hiện yêu cầu, hỏi rõ trước.

# Văn phong báo cáo đồ án

- **Tên gọi phần cứng:** Dùng “mạch”, “mạch in”, “PCB” hoặc “mạch phát triển” theo ngữ cảnh trong tiêu đề, nội dung, bảng và chú thích hình.

Trước khi soạn hoặc sửa bất kỳ phần nào của báo cáo, đọc lại phần liên quan trong [Viết như người](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/viet-nhu-nguoi-main/skills/viet-nhu-nguoi/SKILL.md>). Khi viết mới, đọc thêm [hướng dẫn viết](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/viet-nhu-nguoi-main/skills/viet-nhu-nguoi/references/draft.md>). Khi sửa nội dung có sẵn, đọc [hướng dẫn biên tập](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/viet-nhu-nguoi-main/skills/viet-nhu-nguoi/references/edit.md>) và [sửa trực tiếp trong file](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/viet-nhu-nguoi-main/skills/viet-nhu-nguoi/references/edit-file.md>). Khi viết từ nguồn tiếng Anh hoặc rà một chương dài, dùng thêm [hướng dẫn viết từ nguồn tiếng Anh](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/viet-nhu-nguoi-main/skills/viet-nhu-nguoi/references/vietnamese.md>) hoặc [hướng dẫn rà bài dài](<D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/viet-nhu-nguoi-main/skills/viet-nhu-nguoi/references/long-form.md>). Dùng các tài liệu này để biên tập lời văn. Bố cục chương theo hướng dẫn của giảng viên, còn nhận định kỹ thuật phải dựa trên tài liệu chuyên môn hoặc kết quả đo phù hợp.

- **Vào thẳng nội dung.** Đặt nhiệm vụ của khối, lựa chọn thiết kế hoặc kết quả cần trình bày ở đầu đoạn. Mỗi câu bổ sung một thông tin. Bỏ câu dẫn chung chung, câu nhắc lại tiêu đề và câu cuối đoạn chỉ lặp ý đã nêu.
- **Viết từ góc nhìn người thiết kế.** Dùng các câu như “Đồ án chọn… vì…” hoặc “Node dùng… để…”. Gắn mỗi lựa chọn với số liệu, phép tính, kết quả đo hoặc tài liệu tham khảo phù hợp. Gọi rõ giá trị dùng để thử, giá trị đã chốt và kết quả đã đo. Đặt chỉ dẫn thao tác trong phần kiểm thử hoặc tài liệu hướng dẫn.
- **Trình bày thuật toán đo và cảnh báo theo thứ tự phụ thuộc.** Nêu cấu hình lấy mẫu, cách quy đổi và hiệu chỉnh phép đo trước. Sau đó nêu tín hiệu dùng để đặt ngưỡng, cách chọn ngưỡng từ tín hiệu đã hiệu chỉnh và điều kiện áp dụng. Khi các đại lượng và ngưỡng đã rõ, mới mô tả cách Node xét dấu hiệu, phân loại và gửi cảnh báo. Nêu mỗi thông số tại mục sử dụng nó để giải thích quyết định tương ứng.
- **Gọi đúng đối tượng và thao tác.** Dùng động từ cụ thể như đọc, tính, gửi, nhận và đối chiếu. Viết “Gateway nhận bản tin qua RS-485 và chuyển dữ liệu qua USB” thay cho “Gateway thực hiện việc tiếp nhận và tiến hành chuyển tiếp dữ liệu”. Khi một đoạn nói về cả Node và Gateway, ghi rõ thiết bị thực hiện từng việc.
- **Nối câu theo quan hệ kỹ thuật.** Trình bày theo đường đi của tín hiệu hoặc thứ tự thao tác. Nêu nguyên nhân và tác dụng khi có căn cứ. Tách câu ở chỗ đổi ý, gộp các câu ngắn chung chủ thể khi đọc liền mạch hơn. Giữ thuật ngữ chuyên ngành cần thiết và viết lại câu dịch sát theo trật tự tự nhiên của tiếng Việt.
- **Đặt tiêu đề và tên cột theo nội dung.** Dùng cụm từ ngắn, nhất quán với báo cáo. Chẳng hạn, bảng yêu cầu có thể dùng “Tính năng”, “Yêu cầu thiết kế” và “Phương thức xác nhận”. Dùng bảng cho nội dung cần đối chiếu, lưu đồ cho trình tự và điều kiện rẽ nhánh, đoạn văn để giải thích căn cứ thiết kế.
- **Dùng dấu hai chấm ở cuối nhãn in đậm** khi nhãn đi kèm giá trị, công thức hoặc các mục con. Đặt dấu bên trong phần in đậm, theo mẫu `**Dòng danh định:**` hoặc `**Hệ số hiệu chỉnh:**`. Giữ dấu chấm cuối câu hoàn chỉnh và giữ cách đánh số tiêu đề mục.
- **Giải thích ý nghĩa kỹ thuật của hình.** Nêu quan hệ, cơ chế hoặc kết luận mà hình minh họa và liên hệ với nội dung đang trình bày. Chỉ nhắc màu sắc, vị trí hoặc ký hiệu khi cần chỉ ra chi tiết làm căn cứ. Lược các câu chỉ kể lại những gì người đọc đã thấy trong hình hoặc đã đọc ở chú thích.
- **Giữ nguyên dữ kiện khi sửa lời văn.** Đối chiếu tên linh kiện, thông số, đơn vị, ký hiệu, liên kết, điều kiện áp dụng và mức độ chắc chắn. Giữ các từ như “chưa”, “chỉ” và “có thể” khi chúng ảnh hưởng đến nghĩa. Ghi rõ khi một giá trị là thông số đã chốt, kết quả tính, phương án thiết kế hoặc kết quả đo.
- **Rà lại bản đã sửa.** Đọc liền đoạn đặt trước và sau phần chỉnh để kiểm tra mạch giải thích. Đối chiếu bản mới với bản trên đĩa trước khi sửa để bảo đảm nội dung kỹ thuật và phần ngoài phạm vi được giữ đúng.

# Bố cục báo cáo theo hướng dẫn đồ án tốt nghiệp

Đối chiếu toàn bộ báo cáo với [Hướng dẫn thực hiện đồ án tốt nghiệp (HDDA.pdf)](Tai_lieu_tham_khao/HDDA.pdf). Áp dụng hướng dẫn cho đề tài thiết kế phần cứng và phần mềm nhúng Node–Gateway.

- **Phần đầu báo cáo.** Trình bày theo biểu mẫu của khoa được dẫn trong hướng dẫn.
- **Chương 1 – Giới thiệu đề tài và yêu cầu.** Nêu bài toán, bối cảnh, các giải pháp liên quan và phạm vi đồ án. Chốt các yêu cầu kỹ thuật có thể xác nhận bằng phép đo hoặc tình huống kiểm thử. Ghi rõ điều kiện và tiêu chí chấp nhận cho từng yêu cầu ở mức hệ thống.
- **Chương 2 – Cơ sở lý thuyết.** Trình bày nguyên lý, hệ thống liên quan, linh kiện, thiết bị và công cụ làm cơ sở thiết kế. Cuối chương giải thích vì sao các lựa chọn phù hợp với đề tài. Trình bày tính toán, sơ đồ và cách triển khai cụ thể tại chương thiết kế tương ứng.
- **Chương 3 – Thiết kế phần cứng.** Trình bày yêu cầu phần cứng và kế hoạch xác nhận trước sơ đồ khối. Đặt kịch bản kiểm thử hệ thống cùng phần sơ đồ khối. Khi thiết kế từng khối mạch, nêu tín hiệu kích thích, điểm đo và tiêu chí kiểm tra tương ứng. Trình bày PCB, gia công, lắp ráp và thiết kế cơ khí nếu thuộc phạm vi. Cuối chương đối chiếu thiết kế với yêu cầu ban đầu, nêu hạn chế và cách xử lý.
- **Chương 4 – Thiết kế phần mềm nhúng.** Trình bày yêu cầu phần mềm và cách xác nhận, kiến trúc Node–Gateway và kịch bản kiểm thử hệ thống, sau đó đến thiết kế chi tiết và triển khai. Nêu luồng dữ liệu, thuật toán, trạng thái và giao tiếp theo chức năng thực tế. Gắn phép kiểm thử đơn vị với từng chức năng và kiểm thử tích hợp với các giao tiếp giữa chức năng. Cuối chương đối chiếu thiết kế phần mềm với yêu cầu ban đầu.
- **Chương 5 – Thực nghiệm, đánh giá và hướng phát triển.** Mô tả cách bố trí thử nghiệm, thiết bị đo, điều kiện thử và các bước vận hành cần thiết. Trình bày kết quả kiểm tra mạch, từng khối, tích hợp phần cứng–phần mềm và toàn hệ thống theo các kịch bản đã lập. Ghi điều kiện hiệu chuẩn, số liệu hoặc minh chứng và kết luận đạt, không đạt hoặc chưa kiểm thử theo từng yêu cầu. Với mục chưa đạt, nêu nguyên nhân và hướng khắc phục. Kết thúc bằng kết luận chung và hướng phát triển. Ghi các mục kiểm định, chứng nhận hoặc phép thử chưa thực hiện ở phần kế hoạch.

Khi viết yêu cầu, đồng thời xác định cách xác nhận. Khi viết sơ đồ khối, đồng thời xác định kịch bản thử toàn hệ thống. Khi thiết kế từng khối mạch hoặc chức năng phần mềm, đồng thời xác định cách kiểm tra khối hoặc chức năng đó. Dùng cùng tên hoặc mã yêu cầu xuyên suốt từ yêu cầu, thiết kế và kịch bản đến kết quả. Chỉ kết luận đạt khi có minh chứng phù hợp với tiêu chí.

# Cấu hình đã chọn

- Mạch quang cố định: TIA_LIGHT → R6 1 kΩ → X → R7 1 kΩ → ADC_LIGHT/PA1; C5 10 nF từ X xuống GND, C6 10 nF từ ADC_LIGHT xuống GND (ký hiệu theo ảnh module). Hai trở và hai tụ là linh kiện lắp cố định. Không trình bày lựa chọn hoặc phép so sánh L0/L2; không hướng dẫn nối thẳng hoặc bỏ lọc. Kiểm đáp ứng xung trên nguyên mạch đã lắp.

- Module truyền thông node và gateway là hai mạch hoàn chỉnh theo ảnh người dùng cung cấp. Dùng linh kiện phụ trợ đã tích hợp, không mặc định thêm R/C ngoài. Bộ đổi mức UART chỉ xem xét sau khi kiểm module thực; không coi ảnh là bằng chứng RO đã tương thích 3,3 V. Quy tắc này không loại các R/C cần cho CT, BIAS, MCP6002 và lọc analog tự lắp, cũng không loại linh kiện phụ trợ IC rời trong BOM PCB.

- **CT DL-CT08CL6-1000/1 có tỷ số 1000:1, đã chốt theo xác nhận của người dùng.** Với một lượt dây sơ cấp: `Iout = Iin / 1000`; ví dụ 10 A AC cho dòng thứ cấp danh định 10 mA. Không ghi tỷ số là giả thiết hoặc chưa xác nhận. Tỷ số danh định không thay thế kiểm tra burden cho phép, tuyến tính, bão hòa, dải dòng và đáp ứng tần số; không coi ví dụ này là số đo thực nghiệm.

- Một node ở giai đoạn thử module: Blue Pill STM32F103, CT, BPW34, hai MCP6002 và module MAX13487E. Node phát qua PA9 → RXD/DI; module tự chuyển chiều, PB0 và TXD/RO để hở trong bài thử chỉ phát.
- PCB node dùng cấu hình trong BOM/schematic hiện hành; không tự đổi mã, giá trị, chân hoặc footprint.
- **Tên phần cứng của đồ án:** Ghi đầy đủ **STM32F103C8T6** khi nói về vi điều khiển trên Node và **ESP32 DevKit V1** khi nói về mạch Gateway. Dùng thống nhất các tên này trong nội dung, tiêu đề, bảng, chú thích và nhãn sơ đồ. Khi nói về họ vi điều khiển hoặc tên tài liệu tham khảo, giữ tên của họ hoặc tên tài liệu gốc. Khi sửa tên mạch, đối chiếu mạch thực và tài liệu đúng phiên bản trước khi ghi biến thể mô-đun và đặc tính phần cứng.
- Bài thử module chỉ dùng node → USB–RS485 CH340 → laptop, giữ đủ bốn trường hợp và sáu cột CSV.
- **Gateway của hệ thống PCB dùng mạch ESP32 DevKit V1 và module RS-485 MAX3485, theo xác nhận của người dùng.** Kết nối UART2 và chân điều khiển chiều GPIO21 theo Hình 3.7 của Chương 3.
- Node dùng adapter 5 V riêng; gateway lấy nguồn USB laptop.
- Trong hệ thống PCB, node–gateway dùng RS485; gateway–laptop dùng USB. Trong bài thử module, USB–RS485 nhận trực tiếp từ node. Không tự bổ sung LoRa, pin, cloud hoặc chức năng ngắt điện.
- **Cáp RS485 RBTF 2P22L2 có trở kháng đặc trưng 120 Ω, đã chốt theo xác nhận của người dùng.** Dùng giá trị này khi giải thích lựa chọn điện trở kết thúc đường truyền. Nguồn chốt thông số cáp là người dùng; không gọi là kết quả đo hoặc thông số đã kiểm chứng từ datasheet hãng. Cơ sở nguyên tắc kết thúc đường truyền là Texas Instruments, *The RS-485 Design Guide — SLLA272D*, mục 6 “Bus Termination and Stub Length”.
- Mạch thực của module MAX13487E dùng trong bài thử Node chưa được xác nhận. Không suy ra chân đầu nối hoặc mức logic UART từ ảnh.

# Lưu trữ phụ lục

- Các chương báo cáo và `phu_luc.md` đặt chung trong thư mục `Báo cáo đồ án tốt nghiệp/`. Mỗi chương dùng một tệp Markdown riêng. Hình lưu trong các thư mục `hinh_chuong_2` đến `hinh_chuong_5` và `hinh_phu_luc` bên cạnh các tệp báo cáo. Dùng đường dẫn tương đối trong Markdown.

# Trình bày tài liệu module

- **Không dùng dấu backtick (\`...\`) để bọc giá trị linh kiện, đơn vị, tên IC, tên chân hoặc nhãn tín hiệu trong văn bản báo cáo.** Viết bình thường (ví dụ: 10 kΩ, STM32F103C8T6, GND, 3,3 V); chỉ dùng backtick khi viết mã nguồn hoặc lệnh máy tính thực sự.

- **Viết phần giải thích nguyên lý trong báo cáo theo đường đi của tín hiệu.** Mở đầu bằng tín hiệu đầu vào và yêu cầu cụ thể của khối nhận. Sau đó trình bày các bước theo thứ tự trong mạch. Mỗi bước nêu linh kiện hoặc khối làm gì, tín hiệu thay đổi ra sao và kết quả đó dẫn đến bước kế tiếp như thế nào.
- Đặt công thức ngay sau thao tác mà nó mô tả. Sau công thức, dùng lời ngắn gọn để người đọc hình dung tín hiệu trước và sau khi xử lý. Nêu mốc tham chiếu, giá trị và đơn vị khi chúng giúp hiểu nguyên lý. Nếu kết quả phụ thuộc vào biên độ hoặc dải đo, nói rõ điều kiện ngay tại chỗ.
- Dùng mục 2.3.1.3 trong [Chương 2 Cơ sở lý thuyết.md](<Báo cáo đồ án tốt nghiệp/Chương 2 Cơ sở lý thuyết.md>) làm mẫu. Đoạn mở đầu nêu dải ADC 0–3,3 V so với GND. Bước điện trở gánh giải thích cách đổi dòng thứ cấp thành điện áp xoay chiều. Bước DC Bias giải thích vì sao dạng sóng chuyển từ quanh 0 V sang quanh 1,65 V và ADC đọc được cả hai nửa chu kỳ khi cả hai đỉnh nằm trong dải đo. Với đoạn chỉ trình bày nguyên lý, giữ phần giải thích gọn như mẫu. Thêm ví dụ tính hoặc thuật toán phần mềm khi nội dung của mục yêu cầu.

- **Chương 2 chỉ trình bày lý thuyết và chức năng linh kiện.** Mô tả nguyên lý, thông số và chức năng các chân theo cách tổng quát. Trình bày vai trò của linh kiện tại Node, Gateway và cách kết nối trong hệ thống ở Chương 3.
- **Chương 2 gọi linh kiện theo chức năng.** Dùng các tên như điện trở hồi tiếp, tụ hồi tiếp, bộ đệm mức nền và đầu nối nạp. Trong công thức, dùng ký hiệu tổng quát như $R_{\mathrm{f}}$ và $C_{\mathrm{f}}$ và giải thích theo chức năng. Các mã định danh linh kiện trên schematic và PCB như R6, C15, U3A và H1 dùng ở Chương 3 khi trình bày thiết kế phần cứng.
- **Trình bày theo thứ tự người đọc gặp thông tin.** Ở phần yêu cầu, sơ đồ khối và bảng đo kiểm tổng quan, gọi linh kiện, điểm đo và tín hiệu theo chức năng, ví dụ đầu ra bộ ổn áp, điện trở gánh, đầu ra khối đo quang hoặc đầu vào ADC của kênh đo. Giới thiệu mã linh kiện, số chân và nhãn tín hiệu cùng tên hoặc chức năng ở phần thiết kế chi tiết tương ứng, như bảng linh kiện, bảng chân hoặc sơ đồ nguyên lý. Từ vị trí giới thiệu trở đi mới dùng các ký hiệu như U1, R2, U4A, PA0 và PA1. Khi chuyển mục, chèn bảng hoặc sửa nội dung, rà lại thứ tự xuất hiện để mỗi ký hiệu được giải thích trước khi dùng.
- Khi giới thiệu một khái niệm, mở đầu bằng câu định nghĩa theo mẫu “Tên khái niệm là…”. Sau đó mới mô tả cấu tạo, chức năng hoặc nguyên lý hoạt động. Dùng văn phong báo cáo, tránh cách nói hội thoại như “nhé” và “này” khi dẫn vào lời giải thích.
- Công thức toán phải dùng LaTeX trong Markdown: `$...$` cho công thức trong dòng, `$$` trên các dòng riêng để bao công thức đứng riêng; chừa dòng trống trước và sau khối công thức. Không đặt công thức trong khối mã hoặc dấu backtick. Viết đúng cú pháp chỉ số, phân số và đơn vị; không escape dấu `_` bên trong công thức thành `\_`.
- Khi giải thích ký hiệu sau công thức, dùng “Trong đó:” rồi liệt kê mỗi ký hiệu trên một gạch đầu dòng. Đặt đơn vị trong ngoặc ngay sau phần định nghĩa, ví dụ (V), (W) hoặc (A/W). Viết nhận xét về ý nghĩa của công thức thành đoạn riêng sau danh sách.
- Viết tiếng Việt ngắn, dễ hiểu; mỗi bước một thao tác.
- Giải thích trực tiếp bằng câu khẳng định: đại lượng biểu thị gì, linh kiện có tác dụng gì và kết quả dẫn đến quyết định nào. Bỏ câu phủ định thừa như “không phải thời gian reset cố định” khi chỉ cần nói rõ ý nghĩa đúng của đại lượng; chỉ dùng phủ định khi cần nêu giới hạn kỹ thuật hoặc ngăn hiểu sai cụ thể.
- Mỗi phép tính phải có lời giải thích ngắn về ý nghĩa kết quả và mối liên hệ với thiết kế. Phân biệt phép tính mô tả hoạt động với căn cứ chọn linh kiện; nếu giá trị được chọn theo khuyến nghị hãng thì nêu và trích nguồn khuyến nghị đó, không dùng một kết quả tính minh họa để suy thành bằng chứng lựa chọn.
- Khi giải thích nguyên lý hoặc kết luận thiết kế, viết trực tiếp quan hệ nguyên nhân–kết quả và tác dụng của lựa chọn. Không dùng câu khuyến nghị như “cần kiểm tra”, “cần đo”, “cần chọn” để thay cho lời giải thích. Hướng dẫn thao tác đặt trong phần kiểm thử. Diễn đạt dứt khoát theo căn cứ hiện có, giữ đúng sự khác nhau giữa kết quả tính và số đo thực.
- Khi giải thích một lựa chọn thiết kế, nêu rõ lựa chọn đó đáp ứng yêu cầu nào, có tác dụng gì và phù hợp với cấu hình hiện tại ra sao. Không viết “không bắt buộc dùng”, “có thể dùng loại khác” hoặc diễn đạt tương tự làm trọng tâm của phần giải thích. Nếu so sánh phương án, dùng tiêu chí cụ thể để làm rõ tính hợp lý và đánh đổi của lựa chọn đã chọn. Chỉ khẳng định mức phù hợp có căn cứ; không suy thành ưu thế vượt trội hoặc tính tối ưu khi chưa có bằng chứng.
- Tiêu đề mục và tiêu đề in đậm dùng cụm từ cô đọng, ngắn gọn, thể hiện đúng nội dung; không dùng câu hỏi làm tiêu đề. Khi chỉ yêu cầu đổi tiêu đề, giữ nguyên từng chữ trong nội dung bên dưới.
- Trình bày trực tiếp nội dung kỹ thuật và đặt trích dẫn dạng [n] ngay sau ý được dẫn nguồn. Không thêm lời dẫn như “tài liệu cho biết”, “theo tài liệu” hoặc “phù hợp với quy luật trong tài liệu”; thông tin nguồn đặt ở mục tài liệu tham khảo.
- Trong toàn bộ file Chương 2–3, chú thích hình chỉ ghi số hình và tên mô tả ngắn theo mẫu *Hình 2.1. Tên hình.* Bỏ trích dẫn, liên kết nguồn và các cụm ghi công như “ảnh do người dùng cung cấp” khỏi chú thích. Khi chỉnh phần trình bày hình, rà toàn bộ file để áp dụng thống nhất.
- Phần 1 chỉ có ba mục: **1.1 Node**, **1.2 Gateway**, **1.3 Các phần bên ngoài**.
- Phần 2 chỉ có ba mục: **2.1 Nhận diện MCP6002 DIP-8**, **2.2 Nối dây node**, **2.3 Nối dây gateway**. Trong node chỉ chia nhóm bằng tiêu đề ngắn; giải thích R/C bằng chức năng, công thức và ví dụ tính cần thiết, không tách thành nhiều mục nhỏ lặp thao tác.
- Ảnh dùng trong Markdown chỉ giữ PNG; không tự tạo lại SVG hoặc ảnh không được sử dụng. Sau khi thay hình hoặc rút gọn nội dung, kiểm và xóa ảnh hết tham chiếu trong thư mục minh họa.
- Trong Node/Gateway, nhóm theo khối nguồn nếu có, MCU, dòng, quang và truyền thông. Không tạo khối không có trong thiết bị.
- Phần bên ngoài gồm nguồn cấp, dây, tải thử, nguồn sáng, dụng cụ và dự phòng; ghi trực tiếp chức năng trong hệ thống hoặc phép kiểm thử.
- Tài liệu báo cáo trình bày độc lập với giai đoạn dựng thử module; tài liệu module nháp không đưa vào báo cáo. Không mô tả linh kiện hoặc thiết bị trong báo cáo bằng các cụm “dùng lại”, “tái sử dụng”, “vẫn dùng”, “tiếp tục dùng” từ giai đoạn module; chỉ nêu cấu hình, chức năng và kết nối hiện tại.
- Mỗi bảng trong báo cáo có số và tên đặt ngay trên bảng, viết nghiêng theo mẫu *Bảng 3.1. Tên bảng.* Đánh số theo chương và thứ tự xuất hiện, bắt đầu từ 1 ở mỗi chương. Khi chèn, xóa hoặc di chuyển bảng, cập nhật số các bảng liên quan và mọi dẫn chiếu đến chúng trong báo cáo.
- Ghi chú trong bảng phải ngắn, dùng từ dễ hiểu. Không lặp lại cả hướng dẫn đấu dây trong ô ghi chú.
- Giữ đủ linh kiện phụ trợ; phân biệt lắp cố định, có điều kiện và dự phòng. Không cộng trùng linh kiện đã có trên mạch hoặc đếm một thiết bị nhiều lần.
- Khi yêu cầu bảng mua bổ sung, dùng bốn cột: **Linh kiện cần bổ sung | Giai đoạn phục vụ | Số lượng mua mới | Lý do**.

# Tính chính xác và hình minh họa

- **Trong báo cáo, chỉ trình bày nội dung có căn cứ và viết rõ ràng, dứt khoát. Nội dung chưa xác nhận hoặc chưa đủ căn cứ thì bỏ khỏi phần trình bày; không viết lấp lửng và không đổi thành khẳng định chắc chắn bằng cách xóa từ ngữ dè dặt.** Quy tắc áp dụng cho cả module, PCB, bảng linh kiện, ghi chú và phần giải thích nguyên lý.
- Ghi chú BOM nêu trực tiếp chức năng linh kiện. Không dùng các câu như “xác nhận pad thực”, “đúng pad A/K”, “DNP nếu không dùng” để thay cho thông tin thiết kế đã xác định. Không tự chốt chân, footprint hoặc trạng thái lắp khi chưa có căn cứ; không tự xóa linh kiện hay đổi thông số, số lượng để loại phần chưa rõ. Thao tác đối chiếu và đo kiểm chỉ đặt trong phần hướng dẫn hoặc kiểm thử tương ứng khi thuộc phạm vi yêu cầu.
- Không tự đổi thông số để rút gọn tài liệu. Lỗi kỹ thuật phải được chỉ rõ và sửa có căn cứ.
- Phân biệt cấu hình đề xuất, phép tính, giới hạn datasheet và số đo thực. Không tự điền kết quả hoặc ghi “đạt chuẩn”.
- Vẽ sơ đồ điện bằng SVG/công cụ kỹ thuật; không dùng ảnh AI hoặc pinout module phỏng đoán.
- Khi có yêu cầu tạo hình, đối chiếu hình với bảng chân, R/C, nguồn và GND; xuất PNG và dùng đường dẫn tương đối trong Markdown.
- Không nhắc đến "mô hình chữ V", "nhánh trái/nhánh phải chữ V" hay "đỉnh chữ V" trong nội dung tài liệu báo cáo; chỉ dùng các tiêu đề và diễn đạt kỹ thuật trực tiếp (ví dụ: kế hoạch kiểm thử phần cứng, phương thức xác nhận).
