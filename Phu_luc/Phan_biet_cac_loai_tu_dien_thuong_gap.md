# Bảng so sánh các loại tụ điện SMD phổ biến

| Đặc tính / Thông số                          | Tụ gốm (MLCC) <br><img src="hinh_minh_hoa/09_tu_gom_smd.png" alt="Tụ gốm SMD" height="90"> [1]                   | Tụ hóa nhôm <br><img src="hinh_minh_hoa/12_tu_hoa_nhom_smd.png" alt="Tụ hóa nhôm SMD" height="90"> [2]                      | Tụ tantalum <br><img src="hinh_minh_hoa/07_tantalum_smd.png" alt="Tụ tantalum SMD" height="90"> [3]                                   |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| **Dải điện dung**                            | **Nhỏ đến trung bình**, từ cỡ pF đến hàng chục µF. Có nhiều trị số nhỏ để lọc và xử lý tín hiệu. [1], [4], [9]   | **Lớn**, từ cỡ µF đến hàng nghìn µF. Phù hợp khi cần nhiều điện dung để giữ điện áp nguồn. [2], [5]                         | **Trung bình đến lớn**, từ dưới 1 µF đến hàng trăm µF. Cho điện dung lớn trong vỏ nhỏ hơn tụ hóa nhôm cùng trị số. [3], [9]           |
| **Dải điện áp**                              | **Rộng**. Có cả loại vài vôn cho mạch điện áp thấp và loại hàng trăm vôn trở lên. [1], [9]                       | **Rộng**. Có loại vài vôn cho đầu ra nguồn và loại hàng trăm vôn cho mạch nguồn điện áp cao. [2], [10]                      | **Hẹp hơn**, chủ yếu từ vài vôn đến vài chục vôn. Thường dùng ở các đường nguồn DC điện áp thấp. [3], [9]                             |
| **Độ ổn định nhiệt độ**                      | Có loại giữ điện dung rất ổn định. Các loại ưu tiên điện dung lớn thường biến thiên theo nhiệt độ nhiều hơn. [4] | **Kém hơn khi làm việc ở nhiệt độ thấp**. Chất điện phân dẫn điện kém đi, làm giảm điện dung và tăng trở kháng. [5], [9]    | **Ổn định hơn tụ hóa nhôm thông dụng**, nhất là ở nhiệt độ thấp, nhờ dùng chất điện phân rắn. [9]                                     |
| **Điện trở ESR** <br> (Tương đương nối tiếp) | **Rất thấp** trong so sánh điển hình, phù hợp lọc cao tần. [6], [9]                                              | **Thường cao hơn** hai loại còn lại, đặc biệt ở nhiệt độ thấp. Có các dòng ESR thấp chuyên dùng cho bộ nguồn. [2], [5], [9] | **Thường ở giữa** tụ gốm và tụ hóa nhôm thông dụng, với ESR ít thay đổi theo nhiệt độ hơn tụ hóa nhôm. [9]                            |
| **Chịu dòng gợn sóng**                       | **Hiệu quả ở tần số cao**. ESR thấp giúp tụ ít nóng lên ở cùng mức dòng gợn. [6], [7]                            | **Phù hợp lọc gợn nguồn có dòng lớn**, nhất là ở tần số thấp. Dòng gợn cao làm tăng nhiệt và rút ngắn tuổi thọ. [2], [5]    | **Có giới hạn về nhiệt và dòng xung**. ESR cao hơn tụ gốm làm tụ tỏa nhiều nhiệt hơn ở cùng dòng gợn. [3], [9]                        |
| **Phân cực**                                 | **Không phân cực**. Có thể lắp theo cả hai chiều. [9]                                                            | **Có phân cực** ở loại thông dụng. Vạch mang dấu “−” thường chỉ **cực âm**. [2], [5]                                        | **Có phân cực**. Vạch trên vỏ tụ tantalum rắn dạng khối thường chỉ **cực dương (+)**. [3]                                             |
| **Tuổi thọ & Độ tin cậy**                    | Điện môi rắn bền khi vận hành trong định mức. Rủi ro đặc trưng là nứt thân gốm do uốn PCB. [8], [9]              | Chất điện phân lỏng hao hụt theo thời gian, làm giảm điện dung và tăng ESR. Nhiệt độ cao làm tụ lão hóa nhanh hơn. [5], [9] | Chất điện phân rắn tránh cơ chế khô dung dịch của tụ hóa nhôm. Tụ nhạy với quá áp, điện áp ngược và dòng xung khi cấp nguồn. [3], [9] |
| **Giá thành**                                | **Thường thấp với các trị số nhỏ và phổ thông**, phù hợp khi cần nhiều tụ lọc sát IC. [9]                        | **Kinh tế khi cần điện dung lớn** để lọc nguồn hoặc dự trữ điện tích. [9]                                                   | **Thường cao hơn tụ gốm và tụ hóa nhôm phổ thông**. Ưu điểm là điện dung tương đối lớn trong kích thước nhỏ. [9]                      |
| **Ứng dụng**                                 | Lọc nguồn sát chân IC, lọc nhiễu cao tần, ghép tín hiệu và làm tụ trong mạch cộng hưởng. [4], [6]                | San phẳng điện áp sau chỉnh lưu, lọc gợn ở đầu vào và đầu ra bộ nguồn, dự trữ điện tích cho tải. [2], [5]                   | Lọc và dự trữ điện tích trên nguồn DC ở nơi cần tụ SMD nhỏ gọn nhưng vẫn cần điện dung tương đối lớn. [3], [9]                        |

*Bảng PL.1. So sánh tụ gốm, tụ hóa nhôm và tụ tantalum dạng SMD.*

## Tài liệu tham khảo

[1] Vishay, [VJ Commercial Series](https://www.vishay.com/docs/45199/vjcommercialseries.pdf), trang 1–2.

[2] Vishay, [142 CVZ — Aluminum Electrolytic Capacitors SMD](https://www.vishay.com/docs/28577/142cvz.pdf), trang 1, 5–6.

[3] Vishay, [293D — Solid Tantalum Surface Mount Chip Capacitors](https://www.vishay.com/docs/40002/293d.pdf), trang 1, 3–11.

[4] Murata, [Đặc tính và ứng dụng của các nhóm điện môi gốm](https://www.murata.com/en-eu/support/faqs/capacitor/ceramiccapacitor/char/0017).

[5] Nichicon, [General Descriptions of Aluminum Electrolytic Capacitors](https://www.nichicon.co.jp/english/products/pdf/aluminum-e.pdf).

[6] Analog Devices, [MT-101: Decoupling Techniques](https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf#page=4).

[7] Murata, [Dòng gợn cho phép đối với tụ gốm](https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/char/0001).

[8] Murata, [Nứt tụ gốm đa lớp do uốn PCB](https://article.murata.com/en-eu/article/layout-helps-prevent-chip-mlcc-from-cracking).

[9] Texas Instruments, [So sánh tụ gốm, tụ hóa nhôm và tụ tantalum rắn — SLVA759](https://www.ti.com/lit/an/slva759/slva759.pdf#page=3), mục 2.1–2.4 và Bảng 1.

[10] Nichicon, [Danh mục tụ hóa nhôm SMD điện áp cao](https://www.nichicon.co.jp/english/_assets/images/products/catalog/corporate/digital/e-chip.pdf#page=49).
