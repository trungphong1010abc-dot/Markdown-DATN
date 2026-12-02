# Quy tắc ưu tiên

- **Giải thích thiết kế bằng câu khẳng định, nêu thẳng lý do chọn và tác dụng trong mạch.** Áp dụng cho toàn bộ tài liệu module và PCB. Không chèn câu phủ định hoặc tự bình luận về mức độ chứng minh như “chưa phải yêu cầu tốc độ”, “không phải căn cứ lựa chọn”, “chỉ là khả năng cấu hình” vào đoạn giải thích. Viết rõ linh kiện đáp ứng yêu cầu nào, thông số hoặc phép tính dẫn đến tác dụng gì và tác dụng đó phục vụ hệ thống ra sao. Khi kết luận phụ thuộc điều kiện, nêu trực tiếp điều kiện bằng cấu trúc “Với… thì…”. Chỉ trình bày kết luận có căn cứ; nội dung thiếu căn cứ xử lý theo quy tắc tính chính xác bên dưới.

- **Không để một file Markdown chỉ có duy nhất một heading cấp 1 (`#`).** Không dùng H1 làm tiêu đề bao toàn file; dùng H1 cho các phần nội dung chính. Khi gặp cấu trúc một H1 tiêu đề và các phần bên dưới bắt đầu từ H2, bỏ tiêu đề bao ngoài và nâng các heading còn lại một cấp (`##` → `#`, `###` → `##`, …), giữ nguyên nội dung và số thứ tự. Quy tắc áp dụng cho toàn bộ tài liệu trong dự án.

**Phần người dùng đã xóa phải tiếp tục được để xóa. Không tự thêm lại, kể cả dưới cách diễn đạt hoặc vị trí khác. Chỉ khôi phục khi người dùng yêu cầu rõ ràng.**

Bản hiện tại trên đĩa là cơ sở chỉnh sửa. Quy tắc này áp dụng cho cả đoạn mở đầu và phần giới thiệu; không mặc định chúng phải được bổ sung vào mỗi tài liệu.

**Giữ nguyên những phần người dùng đã tự chỉnh sửa.** Trước mỗi lần sửa file, đọc bản hiện tại trên đĩa. Nếu nhận thấy một phần đã được người dùng chỉnh sửa từ trước, không tự ý sửa lại, viết lại, định dạng lại hoặc ghi đè phần đó, trừ khi người dùng yêu cầu chỉnh sửa chính phần đó. Không dùng bản cũ để thay thế nội dung hiện tại. Nếu không chắc phần đó có phải do người dùng chỉnh sửa hay không, giữ nguyên; nếu cần thay đổi để thực hiện yêu cầu, hỏi rõ trước.

# Cấu hình đã chọn

- Mạch quang cố định: TIA_LIGHT → R6 1 kΩ → X → R7 1 kΩ → ADC_LIGHT/PA1; C5 10 nF từ X xuống GND, C6 10 nF từ ADC_LIGHT xuống GND (ký hiệu theo ảnh module). Hai trở và hai tụ là linh kiện lắp cố định. Không trình bày lựa chọn hoặc phép so sánh L0/L2; không hướng dẫn nối thẳng hoặc bỏ lọc. Kiểm đáp ứng xung trên nguyên mạch đã lắp.

- Module truyền thông node và gateway là hai bo hoàn chỉnh theo ảnh người dùng cung cấp. Dùng linh kiện phụ trợ đã tích hợp, không mặc định thêm R/C ngoài. Bộ đổi mức UART chỉ xem xét sau khi kiểm module thực; không coi ảnh là bằng chứng RO đã tương thích 3,3 V. Quy tắc này không loại các R/C cần cho CT, BIAS, MCP6002 và lọc analog tự lắp, cũng không loại linh kiện phụ trợ IC rời trong BOM PCB.

- **CT DL-CT08CL6-1000/1 có tỷ số 1000:1, đã chốt theo xác nhận của người dùng.** Với một lượt dây sơ cấp: `Iout = Iin / 1000`; ví dụ 10 A AC cho dòng thứ cấp danh định 10 mA. Không ghi tỷ số là giả thiết hoặc chưa xác nhận. Tỷ số danh định không thay thế kiểm tra burden cho phép, tuyến tính, bão hòa, dải dòng và đáp ứng tần số; không coi ví dụ này là số đo thực nghiệm.

- Một node ở giai đoạn thử module: Blue Pill STM32F103, CT, BPW34, hai MCP6002 và module MAX13487E. Node phát qua PA9 → RXD/DI; module tự chuyển chiều, PB0 và TXD/RO để hở trong bài thử chỉ phát.
- PCB node dùng cấu hình trong BOM/schematic hiện hành; không tự đổi mã, giá trị, chân hoặc footprint.
- Bài thử module chỉ dùng node → USB–RS485 CH340 → laptop, giữ đủ bốn trường hợp và sáu cột CSV. Cấu hình gateway của hệ thống PCB giữ nguyên ESP32 DevKit và module MAX13487E.
- Node dùng adapter 5 V riêng; gateway lấy nguồn USB laptop.
- Trong hệ thống PCB, node–gateway dùng RS485; gateway–laptop dùng USB. Trong bài thử module, USB–RS485 nhận trực tiếp từ node. Không tự bổ sung LoRa, pin, cloud hoặc chức năng ngắt điện.
- **Cáp RS485 RBTF 2P22L2 có trở kháng đặc trưng 120 Ω, đã chốt theo xác nhận của người dùng.** Dùng giá trị này khi giải thích lựa chọn điện trở kết thúc đường truyền. Nguồn chốt thông số cáp là người dùng; không gọi là kết quả đo hoặc thông số đã kiểm chứng từ datasheet hãng. Cơ sở nguyên tắc kết thúc đường truyền là Texas Instruments, *The RS-485 Design Guide — SLLA272D*, mục 6 “Bus Termination and Stub Length”.
- Mạch thực của module MAX13487E chưa được xác nhận; không đoán header hoặc mặc định mức UART tương thích ESP32.

# Lưu trữ phụ lục

- Khi người dùng yêu cầu tạo file phụ lục, lưu tại thư mục `Phu_luc/` ở gốc dự án. Không tạo trong `module/` hoặc `module/Phu_luc/`, trừ khi người dùng yêu cầu vị trí khác. Dùng đường dẫn ảnh và liên kết tương đối phù hợp với vị trí file.

# Trình bày tài liệu module

- **Không dùng dấu backtick (\`...\`) để bọc giá trị linh kiện, đơn vị, tên IC, tên chân hoặc nhãn tín hiệu trong văn bản báo cáo.** Viết bình thường (ví dụ: 10 kΩ, STM32F103C8T6, GND, 3,3 V); chỉ dùng backtick khi viết mã nguồn hoặc lệnh máy tính thực sự.

- **Viết phần giải thích nguyên lý trong báo cáo theo đường đi của tín hiệu.** Mở đầu bằng tín hiệu đầu vào và yêu cầu cụ thể của khối nhận. Sau đó trình bày các bước theo thứ tự trong mạch. Mỗi bước nêu linh kiện hoặc khối làm gì, tín hiệu thay đổi ra sao và kết quả đó dẫn đến bước kế tiếp như thế nào.
- Đặt công thức ngay sau thao tác mà nó mô tả. Sau công thức, dùng lời ngắn gọn để người đọc hình dung tín hiệu trước và sau khi xử lý. Nêu mốc tham chiếu, giá trị và đơn vị khi chúng giúp hiểu nguyên lý. Nếu kết quả phụ thuộc vào biên độ hoặc dải đo, nói rõ điều kiện ngay tại chỗ.
- Dùng mục 2.2.1.3 trong [Chuong_2_3.md](Chuong_2_3_Phan_cung/Chuong_2_3.md) làm mẫu. Đoạn mở đầu nêu dải ADC 0–3,3 V so với GND. Bước điện trở gánh giải thích cách đổi dòng thứ cấp thành điện áp xoay chiều. Bước DC Bias giải thích vì sao dạng sóng chuyển từ quanh 0 V sang quanh 1,65 V và ADC đọc được cả hai nửa chu kỳ khi cả hai đỉnh nằm trong dải đo. Với đoạn chỉ trình bày nguyên lý, giữ phần giải thích gọn như mẫu. Thêm ví dụ tính hoặc thuật toán phần mềm khi nội dung của mục yêu cầu.

- **Chương 2 chỉ trình bày lý thuyết và chức năng linh kiện.** Mô tả nguyên lý, thông số và chức năng các chân theo cách tổng quát. Trình bày vai trò của linh kiện tại Node, Gateway và cách kết nối trong hệ thống ở Chương 3.
- **Chương 2 gọi linh kiện theo chức năng.** Dùng các tên như điện trở hồi tiếp, tụ hồi tiếp, bộ đệm mức nền và đầu nối nạp. Trong công thức, dùng ký hiệu tổng quát như $R_{\mathrm{f}}$ và $C_{\mathrm{f}}$ và giải thích theo chức năng. Các mã định danh linh kiện trên schematic và PCB như R6, C15, U3A và H1 dùng ở Chương 3 khi trình bày thiết kế phần cứng.
- Khi giới thiệu một khái niệm, mở đầu bằng câu định nghĩa theo mẫu “Tên khái niệm là…”. Sau đó mới mô tả cấu tạo, chức năng hoặc nguyên lý hoạt động. Dùng văn phong báo cáo, tránh cách nói hội thoại như “nhé” và “này” khi dẫn vào lời giải thích.
- Công thức toán phải dùng LaTeX trong Markdown: `$...$` cho công thức trong dòng, `$$` trên các dòng riêng để bao công thức đứng riêng; chừa dòng trống trước và sau khối công thức. Không đặt công thức trong khối mã hoặc dấu backtick. Viết đúng cú pháp chỉ số, phân số và đơn vị; không escape dấu `_` bên trong công thức thành `\_`.
- Khi giải thích ký hiệu sau công thức, dùng “Trong đó:” rồi liệt kê mỗi ký hiệu trên một gạch đầu dòng. Đặt đơn vị trong ngoặc ngay sau phần định nghĩa, ví dụ (V), (W) hoặc (A/W). Viết nhận xét về ý nghĩa của công thức thành đoạn riêng sau danh sách.
- Viết tiếng Việt ngắn, dễ hiểu; mỗi bước một thao tác.
- Giải thích trực tiếp bằng câu khẳng định: đại lượng biểu thị gì, linh kiện có tác dụng gì và kết quả dẫn đến quyết định nào. Bỏ câu phủ định thừa như “không phải thời gian reset cố định” khi chỉ cần nói rõ ý nghĩa đúng của đại lượng; chỉ dùng phủ định khi cần nêu giới hạn kỹ thuật hoặc ngăn hiểu sai cụ thể.
- Mỗi phép tính phải có lời giải thích ngắn về ý nghĩa kết quả và mối liên hệ với thiết kế. Phân biệt phép tính mô tả hoạt động với căn cứ chọn linh kiện; nếu giá trị được chọn theo khuyến nghị hãng thì nêu và trích nguồn khuyến nghị đó, không dùng một kết quả tính minh họa để suy thành bằng chứng lựa chọn.
- Khi giải thích nguyên lý hoặc kết luận thiết kế, viết trực tiếp quan hệ nguyên nhân–kết quả và tác dụng của lựa chọn. Không dùng câu khuyến nghị như “cần kiểm tra”, “cần đo”, “cần chọn” để thay cho lời giải thích. Hướng dẫn thao tác đặt trong phần kiểm thử. Diễn đạt dứt khoát theo căn cứ hiện có, giữ đúng sự khác nhau giữa kết quả tính và số đo thực.
- Khi giải thích một lựa chọn thiết kế, nêu rõ lựa chọn đó đáp ứng yêu cầu nào, có tác dụng gì và phù hợp với cấu hình hiện tại ra sao. Không viết “không bắt buộc dùng”, “có thể dùng loại khác” hoặc diễn đạt tương tự làm trọng tâm của phần giải thích. Nếu so sánh phương án, dùng tiêu chí cụ thể để làm rõ tính hợp lý và đánh đổi của lựa chọn đã chọn. Chỉ khẳng định mức phù hợp có căn cứ; không suy thành ưu thế vượt trội hoặc tính tối ưu khi chưa có bằng chứng.
- Tiêu đề mục và tiêu đề in đậm dùng cụm từ cô đọng, ngắn gọn, thể hiện đúng nội dung; không dùng câu hỏi làm tiêu đề. Khi chỉ yêu cầu đổi tiêu đề, giữ nguyên từng chữ trong nội dung bên dưới.
- Nhãn in đậm đứng riêng trên một gạch đầu dòng và dẫn vào các ý con phải có dấu hai chấm bên trong phần in đậm, theo mẫu `- **IC ổn áp U1 (LD1117S33TR):**`.
- Trình bày trực tiếp nội dung kỹ thuật và đặt trích dẫn dạng [n] ngay sau ý được dẫn nguồn. Không thêm lời dẫn như “tài liệu cho biết”, “theo tài liệu” hoặc “phù hợp với quy luật trong tài liệu”; thông tin nguồn đặt ở mục tài liệu tham khảo.
- Trong toàn bộ file Chương 2–3, chú thích hình chỉ ghi số hình và tên mô tả ngắn theo mẫu *Hình 2.1. Tên hình.* Bỏ trích dẫn, liên kết nguồn và các cụm ghi công như “ảnh do người dùng cung cấp” khỏi chú thích. Khi chỉnh phần trình bày hình, rà toàn bộ file để áp dụng thống nhất.
- Phần 1 chỉ có ba mục: **1.1 Node**, **1.2 Gateway**, **1.3 Các phần bên ngoài**.
- Phần 2 chỉ có ba mục: **2.1 Nhận diện MCP6002 DIP-8**, **2.2 Nối dây node**, **2.3 Nối dây gateway**. Trong node chỉ chia nhóm bằng tiêu đề ngắn; giải thích R/C bằng chức năng, công thức và ví dụ tính cần thiết, không tách thành nhiều mục nhỏ lặp thao tác.
- Ảnh dùng trong Markdown chỉ giữ PNG; không tự tạo lại SVG hoặc ảnh không được sử dụng. Sau khi thay hình hoặc rút gọn nội dung, kiểm và xóa ảnh hết tham chiếu trong thư mục minh họa.
- Trong Node/Gateway, nhóm theo khối nguồn nếu có, MCU, dòng, quang và truyền thông. Không tạo khối không có trong thiết bị.
- Phần bên ngoài gồm nguồn cấp, dây, tải thử, nguồn sáng, dụng cụ và dự phòng; ghi trực tiếp chức năng trong hệ thống hoặc phép kiểm thử.
- Tài liệu báo cáo trình bày độc lập với giai đoạn dựng thử module; tài liệu module nháp không đưa vào báo cáo. Không mô tả linh kiện hoặc thiết bị trong báo cáo bằng các cụm “dùng lại”, “tái sử dụng”, “vẫn dùng”, “tiếp tục dùng” từ giai đoạn module; chỉ nêu cấu hình, chức năng và kết nối hiện tại.
- Mỗi bảng trong báo cáo có số và tên đặt ngay dưới bảng, viết nghiêng theo mẫu *Bảng 3.1. Tên bảng.* Đánh số theo chương và thứ tự xuất hiện, bắt đầu từ 1 ở mỗi chương. Khi chèn, xóa hoặc di chuyển bảng, cập nhật số các bảng liên quan và mọi dẫn chiếu đến chúng trong báo cáo.
- Ghi chú trong bảng phải ngắn, dùng từ dễ hiểu. Không lặp lại cả hướng dẫn đấu dây trong ô ghi chú.
- Giữ đủ linh kiện phụ trợ; phân biệt lắp cố định, có điều kiện và dự phòng. Không cộng trùng linh kiện đã có trên bo hoặc đếm một thiết bị nhiều lần.
- Khi yêu cầu bảng mua bổ sung, dùng bốn cột: **Linh kiện cần bổ sung | Giai đoạn phục vụ | Số lượng mua mới | Lý do**.

# Tính chính xác và hình minh họa

- **Trong báo cáo, chỉ trình bày nội dung có căn cứ và viết rõ ràng, dứt khoát. Nội dung chưa xác nhận hoặc chưa đủ căn cứ thì bỏ khỏi phần trình bày; không viết lấp lửng và không đổi thành khẳng định chắc chắn bằng cách xóa từ ngữ dè dặt.** Quy tắc áp dụng cho cả module, PCB, bảng linh kiện, ghi chú và phần giải thích nguyên lý.
- Ghi chú BOM nêu trực tiếp chức năng linh kiện. Không dùng các câu như “xác nhận pad thực”, “đúng pad A/K”, “DNP nếu không dùng” để thay cho thông tin thiết kế đã xác định. Không tự chốt chân, footprint hoặc trạng thái lắp khi chưa có căn cứ; không tự xóa linh kiện hay đổi thông số, số lượng để loại phần chưa rõ. Thao tác đối chiếu và đo kiểm chỉ đặt trong phần hướng dẫn hoặc kiểm thử tương ứng khi thuộc phạm vi yêu cầu.
- Không tự đổi thông số để rút gọn tài liệu. Lỗi kỹ thuật phải được chỉ rõ và sửa có căn cứ.
- Phân biệt cấu hình đề xuất, phép tính, giới hạn datasheet và số đo thực. Không tự điền kết quả hoặc ghi “đạt chuẩn”.
- Vẽ sơ đồ điện bằng SVG/công cụ kỹ thuật; không dùng ảnh AI hoặc pinout module phỏng đoán.
- Khi có yêu cầu tạo hình, đối chiếu hình với bảng chân, R/C, nguồn và GND; xuất PNG và dùng đường dẫn tương đối trong Markdown.
