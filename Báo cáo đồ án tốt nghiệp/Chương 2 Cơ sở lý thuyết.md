# 2.1. Tìm hiểu về hệ thống bảo vệ hồ quang công nghiệp

Trong tủ điện công nghiệp, hệ thống bảo vệ hồ quang có thể phối hợp hai tín hiệu để phát hiện sự cố. Cảm biến quang ghi nhận chớp sáng trong khoang giám sát, còn biến dòng cung cấp tín hiệu để kiểm tra dòng điện có vượt ngưỡng hay không. Hai mục dưới đây giới thiệu cách sử dụng các cảm biến này trong công nghiệp để làm cơ sở thiết kế khối thu tín hiệu của đồ án.

## 2.1.1. Cảm biến ánh sáng công nghiệp

### 2.1.1.1. Giới thiệu mô-đun bảo vệ hồ quang 1S23

Nhằm xây dựng giải pháp phát hiện chớp hồ quang bằng quang học, đồ án tham khảo mô-đun công nghiệp 1S23 kết hợp cảm biến điểm 1S30 (hãng Mors Smitt). Khi sự cố hồ quang xuất hiện, cảm biến 1S30 thu bức xạ ánh sáng và chuyển đổi thành tín hiệu điện; mô-đun 1S23 tiếp nhận, xử lý tín hiệu và kích hoạt đầu ra tác động gửi tới rơ-le bảo vệ để cô lập sự cố. [37]

![Mô-đun 1S23 và cảm biến quang 1S30](hinh_chuong_2/2_01_module_1s23.png)

*Hình 2.1. Mô-đun 1S23 và cảm biến quang 1S30.*

### 2.1.1.2. Nguyên lý hoạt động

Hệ thống phát hiện chớp hồ quang 1S23 vận hành theo trình tự cơ bản sau:

1. **Thu nhận ánh sáng:** Cảm biến quang 1S30 được đặt tại khoang cần giám sát trong tủ điện. Khi xảy ra sự cố hồ quang, cảm biến thu ánh sáng chớp bùng lên, chuyển thành tín hiệu điện và truyền về mô-đun 1S23.
2. **Xử lý và phát tín hiệu cảnh báo:** Mô-đun 1S23 so sánh tín hiệu nhận được với ngưỡng cài đặt. Nếu cường độ ánh sáng vượt ngưỡng cho phép, mô-đun lập tức phát tín hiệu tác động đến rơ-le bảo vệ.
3. **Cắt mạch bảo vệ:** Rơ-le nhận tín hiệu và điều khiển máy cắt mở mạch, nhanh chóng cô lập phần bị sự cố để giảm thiểu thiệt hại. [38]

Bên cạnh đó, 1S23 còn có cơ chế tự kiểm tra để hạn chế tác động sai. Nếu cảm biến bị ánh sáng chiếu liên tục quá 500 ms (như khi mở cửa tủ hoặc ánh sáng môi trường chiếu vào), thiết bị sẽ tạm thời vô hiệu hóa chức năng phát tín hiệu cắt và báo trạng thái bất thường, tránh trường hợp ngắt điện nhầm. [38]

### 2.1.1.3. Thông số chính

*Bảng 2.1. Thông số 1S23 được mô tả trong tài liệu sản phẩm KMET đã lưu. [37]*

| Đặc tính             | Giá trị mô tả                                                              |
| -------------------- | -------------------------------------------------------------------------- |
| Cảm biến kết nối     | Một hoặc hai cảm biến quang điểm 1S30                                      |
| Vùng giám sát        | Một vùng                                                                   |
| Thời gian tác động   | Dưới 2 ms                                                                  |
| Xung đầu ra tác động | 110 ms ± 10 ms                                                             |
| Đầu ra               | Đầu ra tác động và đầu ra giám sát riêng, dạng bán dẫn                     |
| Chỉ thị              | LED xanh báo trạng thái hoạt động, LED đỏ báo sự cố hồ quang               |
| Nguồn phụ trợ        | Các mức danh định 24, 32, 48, 110, 125, 220, 240 và 250 VDC, tùy phiên bản |
| Lắp đặt              | Thanh DIN 35 mm                                                            |
| Nhiệt độ hoạt động   | −10 đến +55 °C                                                             |

Các thông số vận hành của mô-đun 1S23 đóng vai trò là cơ sở thực tế để đồ án đặt ra các yêu cầu kỹ thuật cho hệ thống nhúng cần thiết kế. Trong đó, thời gian tác động dưới 2 ms là tiêu chí then chốt để xây dựng khối mạch cảm biến quang có tốc độ đáp ứng tức thời, kịp thời nhận biết chớp hồ quang bùng phát trong tủ điện hạ thế và trung thế. Ngoài ra, cơ chế duy trì xung đầu ra và kiểm soát phơi sáng liên tục (> 500 ms) của thiết bị thương mại cũng gợi mở định hướng xử lý tín hiệu cho vi điều khiển, nhằm đảm bảo nhận diện sự cố tin cậy và ngăn ngừa hiện tượng báo giả do ánh sáng môi trường. [37], [38]

## 2.1.2. Biến dòng công nghiệp

Trong các hệ thống bảo vệ tủ điện, bên cạnh tín hiệu quang từ cảm biến hồ quang, rơ-le bảo vệ luôn cần tín hiệu dòng điện từ các biến dòng (Current Transformer - CT) để thực hiện bảo vệ quá dòng hoặc phối hợp tín hiệu quang và dòng điện để bảo vệ hồ quang.

### 2.1.2.1. Khái niệm

Biến dòng điện là thiết bị điện từ biến đổi dòng điện xoay chiều có cường độ lớn trong mạch động lực thành dòng điện thứ cấp có cường độ nhỏ hơn. Trong công nghiệp, dòng điện thứ cấp định mức thường là 5 A hoặc 1 A. Biến dòng cách ly điện giữa mạch động lực và mạch đo lường, bảo vệ, đồng thời cung cấp tín hiệu dòng điện thứ cấp cho rơ-le hoặc đồng hồ đo. [41]

### 2.1.2.2. Phân loại biến dòng

Biến dòng được phân loại theo chức năng và cấu tạo, giúp chọn thiết bị phù hợp với nhiệm vụ đo hoặc bảo vệ và điều kiện lắp đặt trong tủ điện. [41]

- **Theo chức năng:**
  - *Biến dòng đo lường*: giúp ampe kế, công tơ hoặc bộ điều khiển tụ bù xác định dòng điện trong mạch khi thiết bị vận hành bình thường. Vì phục vụ đo lường, loại này ưu tiên độ chính xác trong dải dòng làm việc, với các cấp thường gặp như 0,2 và 0,5.

    ![Biến dòng đo lường AcuCT S125](hinh_chuong_2/2_02_ct_do_luong_s125.png)

    *Hình 2.2. Biến dòng đo lường AcuCT S125, cấp chính xác 0,2.*

    [Accuenergy](https://www.accuenergy.com/products/acuct-s125-solid-core-current-transformer/)

  - *Biến dòng bảo vệ*: cấp tín hiệu dòng điện cho rơ-le bảo vệ. Khi xảy ra sự cố như ngắn mạch, dòng điện có thể tăng cao hơn nhiều so với lúc vận hành bình thường. Biến dòng bảo vệ được thiết kế để duy trì sai số trong giới hạn quy định ở dải dòng sự cố, giúp rơ-le phát hiện quá dòng và phát lệnh cắt khi đủ điều kiện tác động.

    ![Biến dòng bảo vệ Circutor TRP80](hinh_chuong_2/2_03_ct_bao_ve_trp80.png)

    *Hình 2.3. Biến dòng bảo vệ TRP80, tỷ số 1200/5 A, cấp 5P20.*

    [Circutor](https://circutor.com/en/products/protection-and-control/product/P50238/)

  - *Biến dòng thứ tự không*: phát hiện dòng chạm đất bằng cách đo tổng tức thời của dòng điện qua các dây dẫn luồn chung trong lõi. Với hệ ba pha ba dây, cả ba dây pha cùng đi qua lõi và tổng dòng qua lõi gần bằng không khi hệ thống làm việc bình thường. Khi một phần dòng điện trở về qua đất, tổng dòng qua lõi khác không. Biến dòng gửi tín hiệu này đến rơ-le bảo vệ chạm đất.

    ![Biến dòng thứ tự không Schneider Electric dòng CSH](hinh_chuong_2/2_04_ct_thu_tu_khong_csh.png)

    *Hình 2.4. Hai kích cỡ biến dòng thứ tự không dòng CSH.*

    [Schneider Electric, Hình 23-1](https://download.se.com/files?p_Doc_Ref=PowerLogic_P1F_EN_M&p_File_Name=PowerLogic_P1F_EN_M_2_3.pdf&p_enDocType=User+guide#page=57)

- **Theo cấu tạo:**
  - *Biến dòng lõi kín*: có lõi liền. Dây dẫn hoặc thanh cái được luồn qua cửa sổ của biến dòng khi lắp đặt.

    ![Biến dòng lõi kín Schneider Electric PowerLogic kiểu C](hinh_chuong_2/2_05_ct_loi_kin_metsect.png)

    *Hình 2.5. Biến dòng lõi kín PowerLogic kiểu C với cửa sổ luồn cáp.*

    [Schneider Electric](https://www.se.com/nl/en/product/METSECT5CC010/current-transformer-tropicalised-din-mount-100-5-for-cables-d-21/)

  - *Biến dòng lõi tách*: có lõi mở được để lắp quanh dây dẫn có sẵn. Cấu tạo này thuận tiện khi cải tạo tủ điện vì không cần tháo đầu dây để luồn qua lõi. [41]

    ![Biến dòng lõi tách có bản lề](hinh_chuong_2/2_06_ct_loi_tach.png)

    *Hình 2.6. Biến dòng lõi tách với bản lề mở ở cạnh bên.*

### 2.1.2.3. Thông số và an toàn sử dụng

- **Tỷ số biến dòng ($K_i$)**: là tỷ lệ giữa dòng sơ cấp và dòng thứ cấp định mức. Ví dụ, biến dòng 100/5 A có tỷ số 20:1. Khi dòng sơ cấp là 100 A, dòng thứ cấp danh định là 5 A.
- **Tải thứ cấp định mức**: được ghi bằng VA tại dòng thứ cấp định mức. Khi chọn tải, cần tính cả đồng hồ hoặc rơ-le và dây nối để đối chiếu với điều kiện bảo đảm cấp chính xác của biến dòng.
- **An toàn mạch thứ cấp**: với biến dòng đầu ra dòng điện, phải giữ kín mạch thứ cấp khi sơ cấp đang mang dòng. Hở mạch thứ cấp có thể tạo điện áp cao giữa hai đầu cực, gây nguy hiểm cho người thao tác và làm hỏng cách điện. [42]

## 2.1.3. Ứng dụng trong tủ điện

Khi kết hợp mô-đun phát hiện chớp quang 1S23 cùng biến dòng CT, hệ thống nâng cao độ tin cậy bảo vệ cho tủ điện vỏ kim loại cách điện không khí. Ba sơ đồ dưới đây minh họa cách bố trí cảm biến quang và biến dòng để bảo vệ chọn lọc theo từng vùng khoang tủ. [38], [39]

**Ký hiệu dùng chung trong các sơ đồ:**

*Bảng 2.2. Ký hiệu trên sơ đồ bảo vệ hồ quang trong tủ điện.*

| Ký hiệu                            | Ý nghĩa                                                    |
| ---------------------------------- | ---------------------------------------------------------- |
| Đường đen ngang và dọc             | Thanh cái và đường điện chính các ngăn lộ                  |
| Hình vuông trên đường điện chính   | Máy cắt (CB), ngắt mạch theo lệnh rơ-le                    |
| Nét cong ôm đường điện chính       | Biến dòng (CT), đo dòng đưa về rơ-le                       |
| Tam giác đen trên đường điện chính | Đầu cáp lực, điểm nối giữa mạch chính của tủ và cáp đi ra. |
| Vòng tròn đỏ (1S30)                | Cảm biến quang đặt tại khoang giám sát                     |
| Khối 1S23                          | Mô-đun xử lý tín hiệu quang và phát lệnh tác động          |
| Overcurrent Relay                  | Rơ-le bảo vệ quá dòng, nhận tín hiệu và ra lệnh cắt CB     |
| Đường xanh                         | Kết nối từ cảm biến 1S30 về mô-đun 1S23                    |
| Đường đỏ                           | Đường tín hiệu từ 1S23 đến rơ-le và lệnh cắt (Trip) đến CB |

### 2.1.3.1. Khoang đầu cáp và biến dòng

![Bố trí 1S23 bảo vệ khoang đầu cáp và biến dòng](hinh_chuong_2/2_07_khoang_cap_va_ct.png)

*Hình 2.7. Bố trí cảm biến tại khoang đầu cáp và biến dòng.*

- **Bố trí thiết bị:** Hai cảm biến quang 1S30 được lắp tại hai vị trí dễ phát sinh sự cố của nhánh đầu ra là khoang CT và khoang đầu cáp, cùng nối về một mô-đun 1S23.
- **Luồng hoạt động khi có sự cố:**
  1. Khi xảy ra chớp hồ quang tại khoang CT hoặc khoang đầu cáp, cảm biến 1S30 tại vị trí đó thu ánh sáng và truyền tín hiệu về mô-đun 1S23.
  2. Mô-đun 1S23 xử lý tín hiệu và gửi xung tác động tới rơ-le bảo vệ (rơ-le này đồng thời nhận tín hiệu dòng từ CT để phối hợp bảo vệ).
  3. Rơ-le ra lệnh mở máy cắt (CB) đặt phía trên nhánh, ngắt nguồn điện từ thanh cái xuống khoang CT và đầu cáp để cô lập nhánh bị sự cố. [39]

### 2.1.3.2. Khoang máy cắt và thanh cái

![Bố trí 1S23 bảo vệ khoang máy cắt và thanh cái](hinh_chuong_2/2_08_khoang_may_cat_va_thanh_cai.png)

*Hình 2.8. Bố trí cảm biến tại khoang máy cắt và thanh cái.*

- **Bố trí thiết bị:** Sơ đồ gồm một nhánh đầu vào cấp nguồn cho thanh cái và hai nhánh đầu ra. Vùng thanh cái – máy cắt được giám sát bởi 4 cảm biến 1S30, chia thành 2 cặp nối về 2 mô-đun 1S23; cả hai mô-đun này đều đưa tín hiệu về rơ-le đầu vào. Hai nhánh đầu ra có hai rơ-le riêng nhận tín hiệu từ CT để bảo vệ quá dòng.
- **Luồng hoạt động khi có sự cố:**
  - **Sự cố hồ quang tại vùng thanh cái – máy cắt:** Khi phát hiện chớp sáng bất thường tại vùng này, cảm biến 1S30 truyền tín hiệu về mô-đun 1S23 để xử lý và báo tới rơ-le đầu vào. Rơ-le đầu vào lập tức ra lệnh mở CB nguồn chung, cắt điện toàn bộ thanh cái và cả hai nhánh đầu ra.
  - **Sự cố quá dòng trên từng nhánh đầu ra:** Rơ-le của nhánh đó phát hiện qua CT và chỉ ra lệnh mở CB của riêng nhánh bị sự cố. [39]

### 2.1.3.3. Phối hợp nhiều khoang

![Bố trí phối hợp 1S23 giám sát nhiều khoang tủ điện](hinh_chuong_2/2_09_phoi_hop_nhieu_khoang.png)

*Hình 2.9. Phối hợp giám sát khoang thanh cái, máy cắt, biến dòng và đầu cáp.*

- **Bố trí thiết bị:** Sơ đồ kết hợp cả hai cấu hình trên với tổng cộng 8 cảm biến 1S30 và 4 mô-đun 1S23, chia thành hai tầng bảo vệ độc lập:
  - **Tầng nguồn chung (thanh cái – máy cắt):** 4 cảm biến nối qua 2 mô-đun 1S23 về rơ-le đầu vào.
  - **Tầng nhánh đầu ra (khoang CT – đầu cáp):** mỗi nhánh được bổ sung 2 cảm biến nối qua 1 mô-đun 1S23 riêng về rơ-le của chính nhánh đó.
- **Luồng hoạt động (bảo vệ chọn lọc theo vùng):**
  - **Hồ quang ở vùng thanh cái – máy cắt:** Rơ-le đầu vào nhận tín hiệu từ 1S23 và mở CB nguồn chung để cô lập toàn tủ.
  - **Hồ quang ở khoang CT – đầu cáp của nhánh nào:** Mô-đun 1S23 của nhánh đó báo về rơ-le nhánh tương ứng để mở CB nhánh đó, giúp các nhánh còn lại vẫn duy trì cấp điện bình thường. [39]

# 2.2. Mô hình hệ thống và truyền thông

## 2.2.1. Lựa chọn mô hình truyền tin

Trong tủ điện công nghiệp, sự cố hồ quang có thể xảy ra ở khoang đầu cáp, máy cắt hoặc thanh cái. Hồ quang phát ra chớp sáng tại khoang xảy ra sự cố và có thể làm dòng điện tăng. Vì vậy, đồ án dùng thiết bị đo để thu tín hiệu dòng điện và ánh sáng tại khoang tủ cần theo dõi, sau đó gửi số liệu đo và bản tin cảnh báo đến bộ thu tại nơi giám sát. [38], [39]

![Mô hình truyền trực tiếp từ Node đến Gateway](hinh_chuong_2/2_10_truyen_truc_tiep.png)

*Hình 2.10. Truyền tin trực tiếp theo cấu trúc hình sao.*

![Mô hình truyền gián tiếp qua nút trung gian](hinh_chuong_2/2_11_truyen_gian_tiep.png)

*Hình 2.11. Truyền tin gián tiếp theo cấu trúc hình cây.*

Xét theo đường đi của bản tin từ thiết bị đo đến bộ thu, có hai phương án truyền tin trực tiếp và truyền tin gián tiếp. [65]

Với mô hình truyền tin trực tiếp, dữ liệu từ Node được gửi thẳng đến Gateway. Khi nhiều Node có đường nối riêng về cùng một Gateway, các đường nối tạo thành mạng hình sao như Hình 2.10. Sau khi nhận bản tin, Gateway chuyển dữ liệu đến máy tính hoặc giao diện giám sát. Cách bố trí này có hai ưu điểm. [65]

- Mỗi Node có đường nối riêng đến Gateway. Khi một nhánh bị gián đoạn, các nhánh còn lại vẫn có thể gửi dữ liệu nếu Gateway hoạt động.
- Bản tin đi qua một chặng từ Node đến Gateway, nên tránh được thời gian chờ nhận và phát lại tại nút trung gian.

Hạn chế của mô hình trực tiếp là từng Node phải có đường nối tới Gateway. Khi tăng số Node trên mạng hình sao có dây, số nhánh nối về Gateway cũng tăng.

Với mô hình truyền tin gián tiếp, bản tin từ Node đi qua một hoặc nhiều nút trung gian trước khi đến Gateway. Trong cấu trúc hình cây ở Hình 2.11, Gateway nằm ở gốc. Mỗi nút trung gian nhận bản tin từ các Node ở nhánh dưới rồi chuyển tiếp lên nút ở nhánh trên hoặc đến Gateway. Cách bố trí này có hai ưu điểm. [65]

- Có thể thu dữ liệu từ các vị trí khó kết nối trực tiếp với Gateway nếu các Node tại đó kết nối được với một nút trung gian.
- Một nút trung gian có thể chuyển tiếp bản tin cho nhiều Node, qua đó giảm số kết nối trực tiếp về Gateway.

Hạn chế của mô hình gián tiếp là mỗi chặng chuyển tiếp làm tăng thời gian truyền bản tin. Khi một nút trung gian mất kết nối hoặc ngừng hoạt động, các Node trong nhánh phụ thuộc vào nút đó có thể mất đường truyền về Gateway. [65]

Với cấu hình thử nghiệm gồm một Node và một Gateway, đồ án chọn mô hình truyền tin trực tiếp qua kết nối RS-485 điểm–điểm (*point-to-point*). Đường truyền này giúp bản tin đi thẳng về Gateway không qua nút trung gian, đồng thời chống nhiễu tốt nhờ dùng cặp dây xoắn đôi A–B và truyền vi sai: do hai dây được đi sát và xoắn đều nhau, nhiễu điện từ từ môi trường tác động gần như cùng một lượng lên cả hai dây, nên khi bộ thu lấy hiệu điện áp $V_A - V_B$ thì phần nhiễu đồng pha bị triệt tiêu đáng kể [14]. Trong mô hình này, Node chủ động xử lý và phát hiện chớp hồ quang ngay tại chỗ kể cả khi mạng giám sát bị gián đoạn; Gateway làm nhiệm vụ tiếp nhận, chuyển dữ liệu qua USB để ghi lại trên máy tính và gửi qua MQTT lên giao diện giám sát [60].

Khi mở rộng đến nhiều vị trí đo, các Node trong cùng khu vực có thể dùng chung một tuyến bus RS-485 về Gateway phụ trách khu vực đó [14]. Nếu phát triển kết nối không dây, mỗi Gateway có thể thu bản tin trực tiếp từ các Node trong vùng phủ sóng theo cấu trúc hình sao. Tại các vị trí khó kết nối trực tiếp, có thể bố trí nút chuyển tiếp theo cấu trúc hình cây. [65]

## 2.2.2. Truyền thông RS-485

### 2.2.2.1. Giới thiệu về chuẩn truyền thông RS-485

RS-485 (tên đầy đủ là *Recommended Standard 485*) là tiêu chuẩn truyền thông nối tiếp do tổ chức EIA (*Electronic Industries Alliance*) ban hành, quy định cách thức trao đổi tín hiệu điện giữa nhiều thiết bị trên cùng một mạng đa điểm (*multi-point*) [13], [14]. Một số đặc trưng cơ bản của chuẩn này gồm:

- **Khả năng giao tiếp đa điểm:** Cho phép đấu nối đồng thời nhiều thiết bị (lên đến 32 bộ phát và 32 bộ thu trên một nhánh chuẩn, hoặc nhiều hơn khi dùng bộ lặp mở rộng) trên chung một đường cáp.
- **Phương thức truyền vi sai (*differential signaling*):** Dữ liệu được biểu diễn thông qua độ chênh lệch điện áp giữa hai dây dẫn (thường ký hiệu là A và B), giúp tăng mạnh khả năng kháng nhiễu trong môi trường công nghiệp.
- **Cự ly truyền xa:** Khoảng cách truyền có thể đạt tới 1200 m (hoặc xa hơn) tùy thuộc vào tốc độ baud và chất lượng dây dẫn.
- **Phạm vi tầng vật lý:** RS-485 chỉ quy định đặc tính điện và cách truyền tín hiệu ở tầng vật lý (*Physical Layer*); các giao thức ở tầng ứng dụng (*Application Layer*) như Modbus RTU hoặc khung bản tin tự định nghĩa của đồ án sẽ chạy phía trên RS-485 để định dạng và trao đổi dữ liệu.

![Các thiết bị kết nối vào một tuyến bus chung](hinh_chuong_2/2_12_mang_bus.png)

*Hình 2.12. Mạng bus đa điểm với một tuyến cáp dùng chung.*

Đồ án lựa chọn RS-485 cho chặng nối giữa Node và Gateway vì đây là chuẩn công nghiệp phổ biến trong tủ điện: truyền vi sai giúp chống nhiễu điện từ tốt, khoảng cách truyền xa, dễ ghép nối trực tiếp với UART của vi điều khiển thông qua IC thu phát MAX3485 và thuận tiện mở rộng thêm nhiều Node trên cùng một tuyến cáp mà không cần đi lại dây riêng [13], [14].

### 2.2.2.2. Cấu tạo phần cứng của RS-485

Đường cáp tín hiệu RS-485 được thiết kế chuyên dụng để hoạt động ổn định trong môi trường công nghiệp nhiều nhiễu. Nhờ sử dụng cấu trúc cặp dây xoắn đôi (*twisted pair*), cáp RS-485 vừa có độ bền cơ học cao vừa hạn chế tốt nhiễu điện từ bên ngoài. Các điểm đấu nối ở hai đầu đường truyền cũng được tối ưu hóa nhằm đảm bảo quá trình phát và thu tín hiệu chính xác, giữ cho kết nối luôn ổn định.

Về mặt kỹ thuật, chuẩn RS-485 cho phép ghép nối nhiều thiết bị trên cùng một tuyến cáp duy nhất, đáp ứng tốt nhu cầu truyền dữ liệu tốc độ cao và độ tin cậy lớn. Nhờ hỗ trợ truyền thông đa điểm, đây là giải pháp phù hợp cho các hệ thống cần truyền tin qua khoảng cách dài mà vẫn ít chịu tác động của nhiễu điện từ.

![Cấu tạo cáp RS-485 Belden 9841](hinh_chuong_2/2_13_cap_rs485_belden_9841.png)

*Hình 2.13. Cặp dây xoắn, lớp chắn nhiễu và vỏ cáp RS-485 Belden 9841.*

### 2.2.2.3. Nguyên lý hoạt động

RS-485 làm việc dựa trên nguyên lý truyền tín hiệu vi sai, cho phép trao đổi dữ liệu ở tốc độ cao trên cự ly dài. Khác với RS-232 vốn lấy mức điện áp so với mass (GND), RS-485 sử dụng hiệu điện áp giữa hai dây A và B để mã hóa bit dữ liệu: khi điện áp dây A lớn hơn dây B (chênh lệch dương) tương ứng mức logic 1, còn khi dây A nhỏ hơn dây B (chênh lệch âm) tương ứng mức logic 0. Cách truyền đối xứng này giúp RS-485 chống nhiễu rất tốt vì nhiễu điện từ từ môi trường sẽ tác động gần như đồng đều lên cả hai dây (nhiễu đồng pha), do đó hầu như không làm thay đổi hiệu điện áp $V_A - V_B$ mà bộ thu đọc được [13], [14].

RS-485 hỗ trợ hai chế độ truyền thông là bán song công (*Half-Duplex*) và toàn song công (*Full-Duplex*).

- **Bán song công (*Half-Duplex*, 1 cặp dây):** Tại mỗi thời điểm, thiết bị chỉ thực hiện truyền hoặc nhận trên cùng cặp dây A/B. Đây là cấu hình phổ biến nhất trong thực tế vì giúp tiết kiệm dây dẫn.
- **Toàn song công (*Full-Duplex*, 2 cặp dây):** Cho phép truyền và nhận dữ liệu đồng thời nhưng cần dùng thêm dây nên ít gặp hơn so với cấu hình chuẩn.

![Cấu trúc bus RS-485 bán song công và toàn song công](hinh_chuong_2/2_14_rs485_ti.png)

*Hình 2.14. Cấu hình đường truyền RS-485 bán song công và toàn song công.*

Trong mạng đa điểm, nhiều thiết bị cùng đấu chung trên một cặp dây RS-485, nhưng tại một thời điểm chỉ có một thiết bị được phép phát dữ liệu theo cơ chế phân quyền đường truyền (*bus arbitration*), trong khi các thiết bị còn lại ở trạng thái lắng nghe. Vì vậy, RS-485 rất phù hợp với các mô hình truyền thông kiểu chủ–tớ (*Master–Slave*). Trong đồ án, đường truyền sử dụng cấu hình bán song công với Node đảm nhiệm vai trò phát bản tin và Gateway đóng vai trò nhận [13], [14].

### 2.2.2.4. Ưu và nhược điểm của RS-485

**Ưu điểm:**

- **Khả năng chống nhiễu cao:** Sự kết hợp giữa cáp đôi xoắn và cơ chế truyền vi sai giúp nâng cao rõ rệt khả năng kháng nhiễu. Ngay cả trong môi trường công nghiệp giàu nhiễu điện từ, RS-485 vẫn duy trì đường truyền ổn định và hạn chế tối đa nguy cơ sai lệch hay mất dữ liệu.
- **Khoảng cách truyền xa:** Đường truyền RS-485 hỗ trợ cự ly lên tới 1,2 km, vượt trội hơn nhiều chuẩn nối tiếp thông thường. Đặc điểm này tạo sự linh hoạt khi triển khai và mở rộng hệ thống trong các nhà xưởng rộng hoặc hệ thống quản lý tòa nhà.
- **Tốc độ truyền dữ liệu cao:** Tùy thuộc vào chiều dài dây và cấu hình mạng, RS-485 có thể đạt tốc độ truyền tối đa lên tới 10 Mbps, đáp ứng tốt phần lớn yêu cầu trao đổi dữ liệu trong công nghiệp và tự động hóa.

**Nhược điểm:**

- **Giới hạn số lượng thiết bị:** Tuy hỗ trợ giao tiếp đa điểm, số lượng nút tối đa trên một nhánh RS-485 vẫn bị giới hạn nhất định, phần nào gây cản trở khi cần mở rộng hệ thống quy mô lớn mà không dùng thêm bộ lặp.
- **Độ phức tạp khi lắp đặt và cấu hình:** So với các giao tiếp đơn giản, việc triển khai mạng RS-485 đòi hỏi người thiết kế nắm rõ cấu trúc đường truyền, cách gán địa chỉ cho từng thiết bị cũng như thiết lập đồng bộ các tham số truyền thông.

### 2.2.2.5. Ứng dụng của RS-485

- **Trong công nghiệp:**
  - *Hệ thống điều khiển tự động:* RS-485 thường được dùng làm chuẩn giao tiếp chính nhờ độ ổn định và khả năng kháng nhiễu tốt.
  - *Quản lý nhà máy:* Kết nối mạng lưới cảm biến với các bộ điều khiển trung tâm, bảo đảm dữ liệu được thu thập liên tục và tin cậy.
- **Trong viễn thông:** Được ứng dụng rộng rãi trong các mạng truyền số liệu, đặc biệt ở những tuyến truyền xa có nhiều nguồn nhiễu điện từ.
- **Trong y tế và an ninh:**
  - *Thiết bị y tế:* Hỗ trợ kết nối và trao đổi thông tin giữa các thiết bị chẩn đoán và giám sát.
  - *Hệ thống an ninh:* Thường dùng cho camera giám sát hoặc hệ thống kiểm soát ra vào nhờ tính năng đa điểm và đường truyền ổn định.

### 2.2.2.6. Cấu trúc bản tin truyền qua RS-485

Hầu hết các vi điều khiển hiện nay đều tích hợp sẵn bộ truyền thông nối tiếp **UART** (*Universal Asynchronous Receiver/Transmitter*) hoặc **USART** (*Universal Synchronous/Asynchronous Receiver/Transmitter*). Trong đó, UART là bộ truyền/nhận nối tiếp không đồng bộ (truyền theo tốc độ baud đã thống nhất mà không cần dây xung nhịp riêng), còn USART là phiên bản mở rộng hỗ trợ cả hai chế độ đồng bộ và không đồng bộ. Do **RS-485** chỉ quy định mức điện áp vi sai trên hai dây A và B, nên trong thực tế người ta thường kết hợp RS-485 với bộ UART/USART sẵn có này của vi điều khiển để gửi dữ liệu. Khi truyền, hai phần này phối hợp theo hai cấp độ:

1. **Khung ký tự ở mức bit (do UART/USART đảm nhiệm):** Bộ UART/USART gói từng byte dữ liệu thành một khung nối tiếp rồi đưa sang bộ thu phát RS-485 để chuyển thành tín hiệu vi sai truyền đi trên cặp dây A–B [14], [67]. Với cấu hình chuẩn **8N1** minh họa trên Hình 2.15, mỗi ký tự gồm:
   - **1 bit bắt đầu (Start bit):** Báo hiệu bắt đầu truyền một ký tự mới.
   - **8 bit dữ liệu (Data bits):** Mang nội dung của một byte dữ liệu (thường là mã ký tự ASCII).
   - **Không có bit chẵn lẻ (No parity):** Không chèn thêm bit kiểm tra parity trong từng ký tự.
   - **1 bit dừng (Stop bit):** Đánh dấu kết thúc một ký tự trước khi chuyển sang ký tự tiếp theo.

![Định dạng khung ký tự truyền nối tiếp qua USART](hinh_chuong_2/2_15_khung_ky_tu_microchip.png)

*Hình 2.15. Cấu trúc khung ký tự UART/USART 8N1 ở mức bit.*

2. **Khung bản tin ở mức dữ liệu (do giao thức đảm nhiệm):** Một bản tin hoàn chỉnh gồm nhiều ký tự UART/USART ghép liên tiếp nhau. Để bên nhận đọc đúng và phát hiện lỗi đường truyền, giao thức sẽ quy định rõ hai yếu tố:
   - **Ranh giới bản tin:** Dùng một ký tự kết thúc cố định (ví dụ ký tự xuống dòng LF) để bên nhận biết bản tin đã kết thúc ở đâu.
   - **Mã kiểm tra lỗi (CRC):** Cuối bản tin gắn kèm giá trị kiểm tra vòng dư CRC được tính trên phần dữ liệu trước đó. Khi nhận xong, bên nhận tự tính lại CRC rồi đối chiếu với mã nhận được để loại bỏ các bản tin bị nhiễu [63].

## 2.2.3. Cơ sở lý thuyết về hệ thống IoT

Internet vạn vật (*Internet of Things*, IoT) là hạ tầng mạng kết nối các thiết bị vật lý (như cảm biến, bộ điều khiển, thiết bị đo) với hệ thống phần mềm qua Internet hoặc mạng nội bộ, cho phép thu thập, trao đổi và khai thác dữ liệu một cách tự động [59]. Nhờ vậy, trạng thái vận hành của thiết bị tại hiện trường có thể được theo dõi liên tục từ xa mà không cần người trực tiếp đến kiểm tra từng điểm đo. Trong các hệ thống giám sát công nghiệp như đề tài này, IoT đóng vai trò đưa thông số đo định kỳ và cảnh báo sự cố từ khoang tủ điện lên giao diện giám sát trung tâm, hỗ trợ người vận hành phát hiện sớm bất thường và xử lý kịp thời.

### 2.2.3.1. Kiến trúc hệ thống IoT

Trong tài liệu học thuật, kiến trúc IoT thường được mô tả theo mô hình tham khảo phổ biến gồm ba lớp chức năng như minh họa trên Hình 2.16 [77], [78]:

- **Lớp cảm nhận (*Perception Layer*):** Gồm cảm biến và cơ cấu chấp hành làm việc trực tiếp với môi trường. Trong đồ án, Node đo dòng điện và ánh sáng, xử lý tại chỗ và tạo bản tin cảnh báo.
- **Lớp kết nối (*Network Layer*):** Đảm nhiệm việc truyền dữ liệu từ thiết bị đo về nơi tiếp nhận. Node gửi bản tin qua RS-485 tới Gateway, sau đó Gateway kiểm tra khung và chuyển dữ liệu lên mạng qua Wi-Fi.
- **Lớp ứng dụng (*Application Layer*):** Tiếp nhận, lưu trữ và hiển thị số liệu đo cũng như sự kiện cảnh báo trên giao diện giám sát.

![Kiến trúc ba lớp của hệ thống IoT](hinh_chuong_2/2_16_kien_truc_iot_moi.png)

*Hình 2.16. Kiến trúc ba lớp của hệ thống IoT.*

### 2.2.3.2. Mô hình TCP/IP

Mô hình TCP/IP là bộ quy tắc chuẩn mô tả cách dữ liệu được đóng gói và truyền qua mạng Internet hoặc mạng nội bộ [60], [62], [66]. Mô hình gồm bốn tầng xếp chồng từ trên xuống dưới, mỗi tầng đảm nhận một nhiệm vụ riêng biệt:

- **Tầng ứng dụng (*Application Layer*):** Giao tiếp trực tiếp với phần mềm người dùng, định nghĩa nội dung và cách trao đổi bản tin. Các giao thức phổ biến gồm HTTP, MQTT và CoAP; trong đó HTTP và CoAP dùng mô hình yêu cầu–phản hồi, còn MQTT dùng mô hình phát–đăng ký nhận qua *broker*.
- **Tầng vận chuyển (*Transport Layer*):** Chịu trách nhiệm truyền dữ liệu giữa hai ứng dụng đầu cuối. Tầng này gồm hai giao thức phổ biến là TCP và UDP; trong đó TCP chia nhỏ dữ liệu, kiểm tra thứ tự và truyền lại khi mất gói để đảm bảo độ tin cậy, còn UDP bỏ qua bước xác nhận nên truyền nhanh hơn nhưng không đảm bảo gói tin luôn đến đích.
- **Tầng Internet (*Internet Layer*):** Định địa chỉ và chọn đường đi cho gói tin qua nhiều mạng khác nhau. Tầng này dùng hai phiên bản giao thức phổ biến là IPv4 và IPv6; trong đó IPv4 dùng địa chỉ 32 bit phổ biến trong mạng nội bộ hiện nay, còn IPv6 dùng địa chỉ 128 bit để mở rộng không gian địa chỉ.
- **Tầng truy nhập mạng (*Link Layer*):** Truyền các bit dữ liệu thực tế trên đường truyền vật lý giữa thiết bị và bộ định tuyến gần nhất. Các công nghệ phổ biến gồm Ethernet (cáp mạng có dây, ổn định) và Wi-Fi IEEE 802.11 (kết nối không dây, thuận tiện khi lắp đặt).

Trong đồ án này, mô hình TCP/IP được áp dụng trên chặng truyền dữ liệu từ Gateway lên máy chủ MQTT (Hình 2.17 và Bảng 2.3):

*Bảng 2.3. Các tầng TCP/IP trên chặng Gateway–máy chủ MQTT.*

| Tầng                   | Vai trò trên chặng Gateway–máy chủ                                                                         |
| ---------------------- | ---------------------------------------------------------------------------------------------------------- |
| Ứng dụng (Application) | MQTT đóng gói số liệu đo hoặc cảnh báo vào bản tin phát và chỉ rõ chủ đề để máy chủ chuyển tiếp.           |
| Vận chuyển (Transport) | TCP đưa luồng byte từ Gateway đến máy chủ theo đúng thứ tự và truyền lại phần dữ liệu bị mất trên kết nối. |
| Internet               | IPv4 xác định địa chỉ nguồn và đích để các bộ định tuyến chuyển gói tin qua mạng.                          |
| Truy nhập mạng (Link)  | Gateway gửi khung Wi-Fi IEEE 802.11 đến điểm truy cập ở chặng đầu tiên.                                    |

![Bốn tầng của mô hình TCP/IP](hinh_chuong_2/2_17_tcpip_giao_thuc.png)

*Hình 2.17. Bốn tầng của mô hình TCP/IP.*

Cụ thể, khi Node gửi bản tin qua RS-485, Gateway nhận và kiểm tra lỗi trước khi đưa dữ liệu vào bản tin MQTT. Từ đây, TCP chuyển bản tin đến máy chủ qua mạng IP, trong đó Wi-Fi đảm nhiệm chặng kết nối không dây đầu tiên từ Gateway tới điểm truy cập [60], [62].

### 2.2.3.3. Các giao thức truyền thông trong hệ thống IoT

#### a. HTTP (HyperText Transfer Protocol)

HTTP (*HyperText Transfer Protocol*) là giao thức tầng ứng dụng dùng để trao đổi dữ liệu trên nền Web theo mô hình khách–chủ (*client–server*) và hoạt động trên nền kết nối **TCP** để bảo đảm dữ liệu truyền đến đúng thứ tự, không bị mất gói [71]. Phía máy khách (*client*, như trình duyệt hoặc thiết bị IoT) gửi yêu cầu đến máy chủ (*server*), sau đó máy chủ phản hồi bằng dữ liệu tương ứng (thường là HTML, JSON hoặc các định dạng văn bản khác).

Một số phương thức yêu cầu chính trong HTTP gồm:

- **GET:** Lấy thông tin từ máy chủ qua chuỗi truy vấn trên URL. Phương thức này chỉ đọc, không làm thay đổi dữ liệu trên máy chủ nên đảm bảo an toàn và cho cùng kết quả khi lặp lại cùng một yêu cầu (*idempotent*).
- **POST:** Gửi dữ liệu nằm trong phần thân (*body*) của yêu cầu lên máy chủ để xử lý.
- **HEAD:** Tương tự `GET` nhưng chỉ nhận lại phần tiêu đề (*header*) của phản hồi, không tải nội dung.
- **TRACE:** Phản hồi lại nguyên vẹn nội dung yêu cầu mà máy chủ nhận được, thường phục vụ kiểm tra và gỡ lỗi.

![Mô hình kết nối HTTP](hinh_chuong_2/2_18_http_connection.png)

*Hình 2.18. Mô hình yêu cầu–phản hồi trong kết nối HTTP.*

Bản tin HTTP gồm hai loại chính là **HTTP Request** (yêu cầu từ máy khách) và **HTTP Response** (phản hồi từ máy chủ):

- **HTTP Request:**
  - *Request Line:* Chứa phương thức, đường dẫn tài nguyên (URL) và phiên bản giao thức.
  - *Headers:* Cung cấp thông tin bổ sung (định dạng mong muốn, xác thực, thông số kết nối) theo từng cặp khóa–giá trị (*key–value*).
  - *Blank Line:* Dòng trống dùng để ngăn cách phần *header* và phần *body*.
  - *Body:* Mang dữ liệu cần gửi lên máy chủ (thường có trong `POST` hoặc `PUT`).
- **HTTP Response:**
  - *Status Line:* Gồm phiên bản HTTP, mã trạng thái (*status code*) và mô tả ngắn kết quả xử lý.
  - *Headers:* Bổ sung thông tin phản hồi như loại nội dung, kích thước dữ liệu hoặc bộ nhớ đệm (*cache*).
  - *Blank Line:* Ngăn cách phần *header* và phần *body*.
  - *Body:* Chứa dữ liệu thực tế mà máy chủ trả về (như trang HTML, tệp JSON hoặc hình ảnh).

#### b. MQTT (Message Queuing Telemetry Transport)

MQTT là giao thức truyền thông nhẹ (*lightweight*) chạy trên nền **TCP** để bảo đảm truyền nhận tin cậy, hoạt động theo cơ chế phát và đăng ký nhận (*publish–subscribe*) theo tiêu chuẩn ISO/IEC 20922 và OASIS [60]. Giao thức này xoay quanh hai thành phần chính:

- **MQTT Client:** Là thiết bị hoặc ứng dụng kết nối tới *broker* để gửi (*publish*) hoặc nhận (*subscribe*) bản tin theo các chủ đề (*topic*), ví dụ như cảm biến IoT gửi số liệu hoặc ứng dụng giám sát nhận cảnh báo.
- **MQTT Broker:** Là máy chủ trung tâm điều phối toàn bộ giao tiếp giữa các *client*. *Broker* nhận bản tin gửi lên, lọc theo *topic* và chuyển tiếp đến đúng các *client* đã đăng ký nhận chủ đề đó.

![Mô hình phát và đăng ký nhận MQTT](hinh_chuong_2/2_19_mqtt_pubsub.png)

*Hình 2.19. Mô hình phát và đăng ký nhận trong MQTT.*

Một phiên làm việc MQTT thường đi qua bốn giai đoạn: **kết nối, xác thực, giao tiếp và kết thúc**. Trước tiên, *client* mở kết nối TCP/IP tới *broker* qua cổng chuẩn (`1883` cho kết nối không mã hóa hoặc `8883` cho kết nối bảo mật SSL/TLS). Nếu dùng SSL/TLS, *client* thực hiện xác thực máy chủ. Khi kết nối sẵn sàng, *client* gửi hoặc nhận bản tin tùy theo vai trò *Publisher* hay *Subscriber*, và lặp lại cho tới khi chủ động đóng phiên.

#### c. CoAP (Constrained Application Protocol)

CoAP là giao thức truyền thông nhẹ tuân theo kiến trúc RESTful, được thiết kế chuyên biệt cho các thiết bị công suất thấp, bộ nhớ hạn chế và mạng IoT băng thông hẹp [72]. Tương tự HTTP, CoAP vận hành theo mô hình *client–server* nhưng được tối ưu hóa cho điều kiện tài nguyên giới hạn và thường chạy trên giao thức UDP.

Các phương thức chính trong CoAP gồm:

- **GET:** Đọc thông tin tài nguyên từ máy chủ mà không làm thay đổi trạng thái của tài nguyên đó.
- **POST:** Gửi dữ liệu lên máy chủ để xử lý (tương tự `POST` trong HTTP).
- **PUT:** Cập nhật hoặc thay thế nội dung một tài nguyên trên máy chủ.
- **DELETE:** Xóa tài nguyên được chỉ định trên máy chủ.

![Mô hình giao thức CoAP](hinh_chuong_2/2_20_coap_protocol.png)

*Hình 2.20. Mô hình giao tiếp trong giao thức CoAP.*

Bản tin CoAP được tổ chức gọn nhẹ với phần đầu cố định tối thiểu 4 byte:

- **Header:** Chứa các trường cơ bản như phiên bản, loại bản tin, độ dài *token*, mã yêu cầu/trạng thái và mã định danh bản tin (*Msg ID*).
- **Token và Options (tùy chọn):** *Token* dùng để ghép đúng phản hồi với yêu cầu tương ứng, còn *Options* mang thông tin bổ sung về tài nguyên.
- **Payload:** Chứa dữ liệu thực tế trao đổi giữa máy khách và máy chủ (nếu có).

### 2.2.3.4. Lựa chọn giao thức MQTT

Đồ án lựa chọn giao thức **MQTT** cho chặng truyền dữ liệu từ Gateway lên máy chủ giám sát dựa trên các lý do sau [60]:

- **Phù hợp với cả dữ liệu định kỳ và cảnh báo theo sự kiện:** Hệ thống vừa gửi số liệu đo theo chu kỳ, vừa cần đẩy cảnh báo ngay lập tức khi Node phát hiện chớp hồ quang. Với mô hình *publish–subscribe*, giao diện chỉ cần đăng ký nhận một lần; ngay khi có bản tin mới, *broker* sẽ tự động chuyển tiếp mà không phải liên tục gửi yêu cầu hỏi lại (*polling*) như HTTP.
- **Đảm bảo độ tin cậy trên nền TCP:** Khác với CoAP thường chạy trên UDP, MQTT hoạt động trên nền TCP nên bảo đảm bản tin đo và đặc biệt là bản tin cảnh báo được chuyển đến đúng thứ tự và không bị mất gói trên đường truyền Wi-Fi.
- **Gọn nhẹ và tiết kiệm băng thông:** Phần tiêu đề bản tin của MQTT ngắn hơn nhiều so với HTTP, giúp giảm tải xử lý cho ESP32 DevKit V1 và duy trì kết nối ổn định trong thời gian dài.
- **Tách biệt bên gửi và bên nhận:** Gateway không cần biết địa chỉ IP hay số lượng giao diện đang giám sát; việc định tuyến và phân phối bản tin do *broker* đảm nhiệm, thuận tiện nếu sau này mở rộng thêm nhiều Node hoặc nhiều màn hình theo dõi.

Trong hệ thống của đồ án, Node gửi bản tin về Gateway qua RS-485. Gateway chuyển khung hợp lệ qua USB để ghi số liệu tại chỗ, đồng thời phát qua Wi-Fi lên chủ đề `datn/node` khi kết nối MQTT sẵn sàng. Chi tiết cách đóng gói và gửi MQTT được trình bày ở mục 4.5.4.

# 2.3. Lựa chọn linh kiện

## 2.3.1. Cảm biến dòng DL-CT08CL6

### 2.3.1.1. Cấu tạo

Trong hệ thống nhúng của đề tài, việc thu thập tín hiệu dòng điện là điều kiện phối hợp quan trọng nhằm xác định sự cố chớp hồ quang (kết hợp tiêu chí quang và quá dòng). Các biến dòng công nghiệp đầu ra 5 A/1 A ở trên có kích thước cồng kềnh và dòng thứ cấp quá lớn so với vi điều khiển. Do đó, đề tài lựa chọn cảm biến dòng điện **DL-CT08CL6-1000/1**, là loại biến dòng mini dạng xỏ dây chuyên dụng cho bo mạch điện tử với đầu ra mức miliampe. [20], [40]

Cấu tạo của cảm biến DL-CT08CL6-1000/1 gồm:
- **Lõi từ:** Dạng vòng xuyến (toroidal) vật liệu từ tính cao, dẫn từ thông móc vòng giữa hai cuộn dây.
- **Cuộn sơ cấp ($N_1 = 1$):** Là chính dây dẫn pha tải được luồn xuyên qua tâm cảm biến.
- **Cuộn thứ cấp ($N_2 = 1000$):** Quấn đều quanh lõi từ, đưa dòng cảm ứng ra hai dây dẫn mềm nối vào bo mạch.
- **Vỏ bảo vệ:** Vỏ nhựa đúc kín cách điện, bảo vệ cuộn dây và định hình lỗ luồn dây. [20], [40]

![Biến dòng DL-CT08CL6-1000/1](hinh_chuong_2/2_21_ct_thuc_te.png)

*Hình 2.21. Biến dòng DL-CT08CL6-1000/1.*

### 2.3.1.2. Nguyên lý cảm ứng điện từ

![Nguyên lý hoạt động của biến dòng kiểu luồn dây](hinh_chuong_2/2_22_working_principle_of_current_transformer.png)

*Hình 2.22. Sơ đồ nguyên lý biến dòng kiểu luồn dây.*

Trong Hình 2.22, dòng điện xoay chiều sơ cấp $i_1(t)$, ký hiệu $I_P$ trên hình, chạy qua dây màu vàng luồn một lượt qua tâm lõi. Dòng điện này tạo ra từ thông biến thiên trong lõi từ. Đường đi của từ thông được thể hiện bằng các mũi tên xanh. Cuộn thứ cấp được thể hiện bằng các vòng dây màu cam quấn quanh lõi.

Từ thông biến thiên qua các vòng dây màu cam làm xuất hiện sức điện động cảm ứng trong cuộn thứ cấp:

$$
e_2(t)=-N_2\frac{d\Phi(t)}{dt}\tag{2-1}
$$

Trong đó:

- $e_2(t)$ là sức điện động cảm ứng xuất hiện ở cuộn thứ cấp (V).
- $N_2$ là số vòng dây thứ cấp.
- $\Phi(t)$ là từ thông trong lõi (Wb).
- $d\Phi(t)/dt$ là tốc độ biến thiên từ thông theo thời gian.

Dấu trừ thể hiện định luật Lenz: sức điện động cảm ứng luôn có chiều chống lại sự biến thiên từ thông gây ra nó. Công thức cho thấy từ thông thay đổi càng nhanh thì độ lớn của sức điện động cảm ứng $\lvert e_2(t)\rvert$ càng lớn. Khi cuộn thứ cấp nối kín qua ampe kế A (hình bên trái), sức điện động này tạo dòng cảm ứng $I_S$ chạy qua mạch. Đây chính là dòng thứ cấp chạy qua tải mắc vào cuộn thứ cấp.

Trong mô hình lý tưởng, độ lớn sức từ động của hai phía gần bằng nhau, $N_1I_1 \approx N_2I_2$. Với biến dòng DL-CT08CL6-1000/1 đã chọn, khi dây sơ cấp luồn qua lõi một lượt, tỷ số dòng điện danh định là 1000:1. Do đó, dòng thứ cấp danh định được tính theo:

$$
I_2=\frac{I_1}{1000}\tag{2-2}
$$

Ví dụ, dòng sơ cấp 10 A tương ứng với dòng thứ cấp danh định 10 mA.

 #### 2.3.1.3. Phương pháp chuyển đổi tín hiệu cho ADC vi điều khiển

ADC của vi điều khiển chỉ đo được điện áp dương, trong dải 0 V đến $V_{\mathrm{ref}} = 3{,}3\,\mathrm{V}$. Trong khi đó, tín hiệu ra từ biến dòng là dòng xoay chiều — nếu chuyển thành áp thì sẽ dao động cả phía dương lẫn phía âm quanh 0 V. Phần âm nằm ngoài dải đo nên ADC không đọc được. Để giải quyết, mạch thực hiện hai bước:

1. **Chuyển dòng thành áp bằng điện trở gánh ($R_L$):**
   Mắc $R_L$ ở hai đầu cuộn thứ cấp. Dòng $i_2(t)$ chạy qua tạo ra điện áp xoay chiều trên $R_L$ theo định luật Ohm:

   $$
   v_{R_L}(t) = i_2(t) \times R_L\tag{2-3}
   $$

   Lúc này tín hiệu vẫn dao động quanh 0 V (có cả phần âm), ADC chưa đọc được.

2. **Nâng toàn bộ tín hiệu lên vùng dương bằng DC Bias:**
   Mạch tạo mức điện áp nền $V_{\mathrm{BIAS}} = V_{\mathrm{ref}}/2 \approx 1{,}65\,\mathrm{V}$ rồi cộng vào tín hiệu xoay chiều. Điện áp mà ADC đọc được là:

   $$
   v_{\mathrm{ADC}}(t) = V_{\mathrm{BIAS}} + v_{R_L}(t)\tag{2-4}
   $$

Toàn bộ dạng sóng được đẩy lên cao thêm 1,65 V. Phần trước đây dao động quanh 0 V giờ dao động quanh 1,65 V — nằm giữa dải đo. Nửa chu kỳ âm (trước đây dưới 0 V) giờ thành điện áp dương, ADC đọc được cả hai nửa chu kỳ. Tín hiệu hợp lệ khi đỉnh trên ($1{,}65 + V_{\mathrm{peak}}$) không vượt 3,3 V và đỉnh dưới ($1{,}65 - V_{\mathrm{peak}}$) không xuống dưới 0 V.

Trong đó:

- $V_{\mathrm{peak}}$ là biên độ đỉnh của tín hiệu xoay chiều.

## 2.3.2. Cảm biến quang BPW 34 S-Z

### 2.3.2.1. Cấu tạo

Đề tài dùng photodiode silicon cấu trúc PIN **BPW 34 S-Z** của ams OSRAM để thu ánh sáng phát ra khi xảy ra hồ quang trong tủ điện. Chip được bọc trong vỏ nhựa epoxy trong suốt để ánh sáng đi tới vùng nhạy sáng. Hai chân anode (A) và cathode (K) nằm ở hai phía đối diện của vỏ và được hàn trực tiếp lên bề mặt PCB. Vùng nhạy sáng có diện tích hiệu dụng 7,02 mm². [6]

![Photodiode BPW 34 S-Z](hinh_chuong_2/2_23_bpw34s_thuc_te.png)

*Hình 2.23. Photodiode BPW 34 S-Z.*

Trong **photodiode silicon PIN**, chữ **PIN** chỉ ba vùng bán dẫn bên trong linh kiện:

- **P** là vùng silicon loại P, nối với anode (A).
- **I** là vùng silicon gần như không pha tạp (*intrinsic*), nằm giữa P và N.
- **N** là vùng silicon loại N, nối với cathode (K).

Trên Hình 2.24, dấu ⁺ trong **P⁺** và **N⁺** chỉ hai vùng pha tạp mạnh. Lớp **I** màu cam nằm giữa hai vùng này. Các mũi tên xanh chỉ hướng ánh sáng đi vào chip. Phần màu xanh lam có nhãn *Depletion layer* là **vùng nghèo**, nơi có rất ít electron và lỗ trống tự do.

Khi cathode (K) có điện thế cao hơn anode (A), photodiode được **phân cực ngược**. Lúc đó, vùng nghèo mở rộng vào lớp I. Khi một photon đủ năng lượng được hấp thụ trong vùng này, nó có thể giải phóng một electron khỏi liên kết và để lại một vị trí thiếu electron gọi là **lỗ trống**. Điện trường đưa electron về vùng N ở phía cathode và lỗ trống về vùng P ở phía anode.

Electron mang điện âm nên phần dòng điện quy ước do electron tạo ra ngược chiều chuyển động của nó. Lỗ trống mang điện tích dương hiệu dụng nên phần dòng điện quy ước do lỗ trống tạo ra cùng chiều chuyển động của nó. Vì vậy, cả hai đều góp vào **dòng quang điện theo chiều từ cathode (K) sang anode (A)** bên trong photodiode. Khi mạch kín, dòng quang điện là phần dòng ngược tăng thêm do ánh sáng, còn dòng nhỏ có thể tồn tại khi không có ánh sáng gọi là **dòng tối**. [5]

![Mặt cắt photodiode PIN với lớp I nằm giữa hai vùng P và N](hinh_chuong_2/2_24_photodiode_pin_hinh_4.png)

*Hình 2.24. Mặt cắt minh họa cấu tạo chung của photodiode PIN và ký hiệu mạch.*

### 2.3.2.2. Nguyên lý quang – điện

Khi ánh sáng hồ quang chiếu vào vùng nhạy sáng của photodiode, linh kiện chuyển tín hiệu ánh sáng thành dòng quang điện $I_{\mathrm{ph}}$. Với ánh sáng có bước sóng $\lambda$ và photodiode làm việc trong vùng đáp ứng tuyến tính, độ lớn của dòng quang điện được tính theo [5]:

$$
I_{\mathrm{ph}} = S_\lambda P_{\mathrm{opt}}\tag{2-5}
$$

Trong đó:

- $P_{\mathrm{opt}}$ là công suất ánh sáng tới vùng nhạy sáng (W).
- $S_\lambda$ là độ đáp ứng quang tại bước sóng $\lambda$ (A/W), cho biết mỗi watt ánh sáng tới tạo ra bao nhiêu ampe dòng quang điện.

Ở cùng bước sóng, công suất ánh sáng tới càng lớn thì dòng quang điện càng lớn.

### 2.3.2.3. Đặc tính kỹ thuật

Các thông số kỹ thuật cốt lõi của BPW 34 S-Z phục vụ bài toán phát hiện hồ quang được tổng hợp trong Bảng 2.4. [6]

*Bảng 2.4. Đặc tính kỹ thuật của photodiode BPW 34 S-Z tại nhiệt độ 25 °C. [6]*

| Đặc tính kỹ thuật                                          | Giá trị điển hình | Điều kiện thử nghiệm                                                    | Ý nghĩa                                                                                                                                                                                                        |
| ---------------------------------------------------------- | ----------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Diện tích nhạy sáng ($A$)                                  | 7,02 mm²          |                                                                         | Diện tích vùng nhạy sáng trên chip.                                                                                                                                                                            |
| Bước sóng có độ nhạy cực đại ($\lambda_{\mathrm{S\,max}}$) | 920 nm            |                                                                         | Bước sóng tại đó cảm biến có độ đáp ứng quang cao nhất.                                                                                                                                                        |
| Dải bước sóng ở mức 10% độ nhạy cực đại ($\lambda_{10\%}$) | 420–1120 nm       |                                                                         | Hai đầu dải là các bước sóng mà độ đáp ứng quang bằng khoảng 10% mức cực đại.                                                                                                                                  |
| Dòng quang ($I_P$)                                         | 80 µA             | $E_v = 1000\,\mathrm{lx}$, nguồn sáng chuẩn A, $V_R = 5\,\mathrm{V}$    | Dòng điện do ánh sáng tạo ra. Hãng chiếu nguồn sáng chuẩn A ở độ rọi 1000 lx và đặt điện áp phân cực ngược 5 V. Độ rọi cho biết lượng ánh sáng chiếu tới trên mỗi đơn vị diện tích bề mặt, tính bằng lux (lx). |
| Thời gian lên và thời gian xuống ($t_r$, $t_f$)            | 20 ns mỗi giá trị | $V_R = 5\,\mathrm{V}$, $R_L = 50\,\Omega$, $\lambda = 850\,\mathrm{nm}$ | Thời gian tín hiệu tăng và giảm khi nhận xung ánh sáng. Hãng dùng ánh sáng 850 nm, điện áp phân cực ngược 5 V và điện trở tải 50 Ω.                                                                            |
| Điện dung ($C_0$)                                          | 72 pF             | $V_R = 0\,\mathrm{V}$, $f = 1\,\mathrm{MHz}$, trong tối                 | Điện dung giữa hai chân photodiode. Hãng đo trong tối, với điện áp một chiều giữa hai chân bằng 0 V và tín hiệu đo có tần số 1 MHz.                                                                            |

BPW 34 S-Z được chọn làm cảm biến thu ánh sáng hồ quang dựa trên ba thông số sau:

- **Dải phổ nhạy sáng 420–1120 nm:** Hồ quang điện phát bức xạ ở cả vùng khả kiến lẫn cận hồng ngoại. [43] Dải 420–1120 nm của BPW 34 S-Z phủ được hai vùng này, đảm bảo thu được ánh sáng hồ quang và chuyển thành dòng quang điện. [6]
- **Độ đáp ứng quang 0,62 A/W tại 850 nm:** Giá trị này cho biết cứ mỗi watt công suất quang chiếu vào ở bước sóng 850 nm, photodiode tạo ra 0,62 A dòng quang. Đây là căn cứ để tính dòng tín hiệu đưa vào mạch khuếch đại phía sau. [6]
- **Thời gian đáp ứng 20 ns:** Khi nhận xung ánh sáng, photodiode có thời gian lên và xuống điển hình 20 ns trong điều kiện thử của hãng, giúp tạo tín hiệu điện nhanh ở đầu chuỗi đo. [6] Tốc độ phát hiện thực tế của toàn hệ thống còn phụ thuộc vào mạch khuếch đại, bộ lọc và khâu xử lý tín hiệu.

## 2.3.3. IC MCP6002

### 2.3.3.1. Đặc tính kỹ thuật

**MCP6002** là IC khuếch đại thuật toán kép công suất thấp của Microchip, tích hợp hai op-amp trong cùng một vỏ 8 chân. Hai op-amp dùng chung nguồn cấp và có thể thực hiện hai chức năng riêng. IC làm việc với nguồn đơn từ 1,8 đến 6,0 V và có đầu vào, đầu ra kiểu rail-to-rail, tức là với nguồn đơn 3,3 V, đầu vào có thể nhận tín hiệu gần cả 0 V (GND) và 3,3 V. Điện áp đầu ra cũng có thể tiến gần hai mức này, với khoảng cách đến mỗi mức nguồn phụ thuộc vào tải. Trong đồ án, đặc tính này giúp MCP6002 tận dụng dải đo 0–3,3 V của ADC tốt hơn nhờ điện áp đầu ra có thể tiến gần 0 V và 3,3 V, qua đó giảm nguy cơ tín hiệu bị cắt đỉnh trước khi đến ADC. [7]

Trong mạch, MCP6002 được dùng để xử lý tín hiệu trước khi đưa vào ADC. Ở kênh quang, op-amp chuyển dòng quang điện từ BPW 34 S-Z thành điện áp. Ở kênh dòng, các op-amp đệm mức nền và điện áp đo từ biến dòng.

![MCP6002 dạng PDIP và sơ đồ chân](hinh_chuong_2/2_25_mcp6002_thuc_te.png)

*Hình 2.25. MCP6002 dạng PDIP và sơ đồ chân.*

*Bảng 2.5. Các thông số làm việc chính của MCP6002. [7]*

| Đặc tính kỹ thuật                          | Giá trị hoặc đặc tính | Ý nghĩa                                                                                  |
| ------------------------------------------ | --------------------- | ---------------------------------------------------------------------------------------- |
| Số kênh khuếch đại                         | 2                     | Hai kênh có thể đảm nhiệm hai chức năng riêng trong cùng một IC.                         |
| Dải điện áp nguồn làm việc                 | 1,8–6,0 V             | Bao gồm nguồn đơn 3,3 V của mạch.                                                        |
| Dải điện áp đầu vào và đầu ra              | Rail-to-Rail          | Đầu vào và đầu ra làm việc gần hai mức nguồn. Biên độ đầu ra đạt được phụ thuộc vào tải. |
| Tích độ lợi – băng thông (GBWP)            | 1 MHz điển hình       | Thông số dùng để đánh giá băng thông khi mắc hồi tiếp.                                   |
| Tốc độ thay đổi điện áp đầu ra (Slew Rate) | 0,6 V/µs điển hình    | Cho biết tốc độ điện áp đầu ra có thể thay đổi khi tín hiệu biến thiên nhanh.            |
| Dòng tiêu thụ tĩnh                         | 100 µA/kênh điển hình | Dòng nguồn của mỗi kênh ở trạng thái tĩnh.                                               |

*Bảng 2.6. Chức năng các chân MCP6002. [7]*

| Số chân | Ký hiệu | Loại chân | Chức năng |
| ------- | ------- | --------- | --------- |
| 1 | VOUTA | Đầu ra | Đầu ra của bộ khuếch đại kênh A. |
| 2 | VINA− | Đầu vào | Đầu vào đảo của kênh A. |
| 3 | VINA+ | Đầu vào | Đầu vào không đảo của kênh A. |
| 4 | VSS | Nguồn | Chân nguồn âm, nối GND khi dùng nguồn đơn. |
| 5 | VINB+ | Đầu vào | Đầu vào không đảo của kênh B. |
| 6 | VINB− | Đầu vào | Đầu vào đảo của kênh B. |
| 7 | VOUTB | Đầu ra | Đầu ra của bộ khuếch đại kênh B. |
| 8 | VDD | Nguồn | Chân nguồn dương, cao hơn VSS từ 1,8 đến 6,0 V. |

MCP6002 được chọn vì có thể dùng trực tiếp nguồn 3,3 V của mạch, làm việc với mức nền 1,65 V và đưa tín hiệu điện áp quanh mức nền này đến ADC. Hai kênh trong IC của khối dòng lần lượt đệm mức nền và đệm tín hiệu đo. Băng thông và tốc độ thay đổi điện áp của toàn kênh quang còn phụ thuộc vào mạng hồi tiếp TIA và bộ lọc phía sau. [7], [9], [10]

Hai mục 2.3.3.2 và 2.3.3.3 trình bày lần lượt nguyên lý của mạch đệm điện áp và mạch TIA dùng MCP6002. Cách triển khai hai mạch này được trình bày trong phần thiết kế sơ đồ nguyên lý ở Chương 3.

### 2.3.3.2. Mạch đệm điện áp

Mạch đệm điện áp là mạch lặp lại điện áp đầu vào ở đầu ra để giảm ảnh hưởng của tải lên nguồn tín hiệu. Đầu vào (+) của op-amp lấy rất ít dòng từ nguồn tín hiệu, còn đầu ra cấp dòng cho tải từ nguồn nuôi của op-amp. Do đó, khi tải lấy dòng, dòng này được cấp từ đầu ra op-amp, nên điện áp của nguồn tín hiệu ở đầu vào (+) ít bị sụt. 

![Sơ đồ mạch đệm điện áp dùng op-amp](hinh_chuong_2/2_26_mach_dem_dien_ap.png)

*Hình 2.26. Sơ đồ nguyên lý mạch đệm điện áp.*

Op-amp khuếch đại chênh lệch điện áp giữa đầu vào không đảo (+) và đầu vào đảo (−) để tạo ra điện áp đầu ra. Trong mô hình tuyến tính, quan hệ này được viết như sau:

$$
V_{\mathrm{out}} = A_{\mathrm{OL}}(V_+ - V_-)\tag{2-6}
$$

Trong đó:

- $V_{\mathrm{out}}$ là điện áp đầu ra (V).
- $V_+$ và $V_-$ lần lượt là điện áp ở đầu vào không đảo (+) và đầu vào đảo (−) (V).
- $A_{\mathrm{OL}}$ là hệ số khuếch đại vòng hở của op-amp (V/V). Hệ số này thường rất lớn. Ở DC, hệ số khuếch đại vòng hở của MCP6002 khoảng $4\times10^5$ V/V. [7]

Trong Hình 2.26, tín hiệu $V_{\mathrm{in}}$ được đưa vào chân (+), nên $V_+ = V_{\mathrm{in}}$. Do chân (−) nối trực tiếp với đầu ra để tạo hồi tiếp âm, hai điểm này cùng một nút mạch nên $V_- = V_{\mathrm{out}}$. [7], [8]

Thay $V_+ = V_{\mathrm{in}}$ và $V_- = V_{\mathrm{out}}$ vào mô hình tuyến tính của op-amp:

$$
V_{\mathrm{out}} = A_{\mathrm{OL}}(V_{\mathrm{in}} - V_{\mathrm{out}})
\quad\Rightarrow\quad
V_{\mathrm{out}} = \frac{A_{\mathrm{OL}}}{1 + A_{\mathrm{OL}}}V_{\mathrm{in}}\tag{2-7}
$$

Vì $A_{\mathrm{OL}}$ rất lớn nên hệ số $\frac{A_{\mathrm{OL}}}{1 + A_{\mathrm{OL}}}$ gần bằng 1. Do đó, $V_{\mathrm{out}} \approx V_{\mathrm{in}}$ trong vùng làm việc tuyến tính và $V_{\mathrm{out}} = V_{\mathrm{in}}$ trong mô hình op-amp lý tưởng.

### 2.3.3.3. Mạng hồi tiếp TIA

![Mạch TIA với điện trở và tụ hồi tiếp mắc song song](hinh_chuong_2/2_27_tia_hoi_tiep_rc.png)

*Hình 2.27. Sơ đồ nguyên lý mạch TIA với mạng hồi tiếp điện trở–tụ điện.*

**Mạng hồi tiếp TIA** (thường là một điện trở hoặc mạng linh kiện hồi tiếp trong **Bộ khuếch đại chuyển đổi trở kháng** - *Transimpedance Amplifier - TIA*) là phần mạch nối từ đầu ra trở về đầu vào của bộ khuếch đại nhằm thực hiện chức năng chuyển đổi dòng điện đầu vào (thường từ cảm biến quang, photodiode) thành tín hiệu điện áp ở đầu ra.

Trong Hình 2.27, đầu vào (+) nối GND nên hồi tiếp âm giữ nút đảo (−) gần 0 V khi op-amp làm việc trong vùng tuyến tính. Do đầu vào op-amp có trở kháng cao, ở tần số thấp dòng $I_s$ chủ yếu đi từ nút đảo qua điện trở hồi tiếp $R_{\mathrm{f}}$ về đầu ra. Theo định luật Ohm, $V_- - V_{\mathrm{out}} \approx I_sR_{\mathrm{f}}$. Vì $V_- \approx 0$, ta có $V_{\mathrm{out}} \approx -I_sR_{\mathrm{f}}$. Với chiều dòng trên hình, $I_s$ càng tăng thì điện áp đầu ra càng giảm. [8], [9]

Dòng đi qua điện trở hay tụ phụ thuộc vào dung kháng của tụ hồi tiếp:

$$
X_{C_{\mathrm{f}}} = \frac{1}{2\pi f C_{\mathrm{f}}}\tag{2-8}
$$

Trong đó:

- $X_{C_{\mathrm{f}}}$ là dung kháng của tụ hồi tiếp (Ω).
- $f$ là tần số tín hiệu (Hz).
- $C_{\mathrm{f}}$ là điện dung của tụ hồi tiếp (F).

- **Ở tần số thấp:** Dung kháng của tụ lớn hơn nhiều so với $R_{\mathrm{f}}$, nên dòng chủ yếu đi qua điện trở. Điện trở quyết định mức điện áp đầu ra thay đổi khi dòng vào thay đổi.
- **Ở tần số cao:** Dung kháng của tụ giảm. Khi dung kháng nhỏ hơn nhiều so với $R_{\mathrm{f}}$, dòng chủ yếu đi qua tụ. Trở kháng của cả nhánh hồi tiếp giảm, nên với cùng biên độ dòng vào, op-amp chỉ cần thay đổi điện áp đầu ra ít hơn để tạo đủ dòng hồi tiếp.

Nhánh hồi tiếp RC tạo **đáp ứng thông thấp cho quá trình chuyển dòng thành điện áp của TIA**. Với cùng biên độ dòng vào, dòng biến thiên nhanh tạo ra biên độ điện áp đầu ra nhỏ hơn dòng biến thiên chậm. 
Tóm lại, điện trở hồi tiếp xác định mức chuyển đổi từ dòng vào thành điện áp đầu ra ở tần số thấp. Còn tụ hồi tiếp giúp ổn định mạch và hạn chế dao động ở tần số cao.

## 2.3.4. Vi điều khiển STM32F103C8T6

**STM32F103C8T6** là vi điều khiển của STMicroelectronics, dùng lõi xử lý Arm Cortex-M3 32 bit (vỏ LQFP-48), đảm nhiệm vai trò **node** trong đồ án. Vi điều khiển thu nhận đồng thời điện áp từ kênh đo dòng và kênh đo quang, xử lý các mẫu đo theo thời gian thực rồi gửi kết quả về Gateway qua giao tiếp nối tiếp. [11]

![Vi điều khiển STM32F103C8T6 dạng LQFP-48|700](hinh_chuong_2/2_28_stm32f103c8t6_thuc_te.png)

*Hình 2.28. STM32F103C8T6 dạng LQFP-48.*

*Bảng 2.7. Tóm tắt thông số kỹ thuật của vi điều khiển STM32F103C8T6. [11]*

| Đặc tính kỹ thuật               | Giá trị hoặc đặc tính               | Vai trò tại node                                                            |
| ------------------------------- | ----------------------------------- | --------------------------------------------------------------------------- |
| Lõi xử lý                       | Arm Cortex-M3, 32 bit               | Thực thi chương trình, tính toán RMS dòng điện và phát hiện xung quang.     |
| Điện áp hoạt động               | 2,0 V – 3,6 V (hệ thống dùng 3,3 V) | Tương thích trực tiếp với mức logic 3,3 V của mạch đo và IC MAX3485.        |
| Tần số xung nhịp tối đa         | 72 MHz                              | Đáp ứng tốc độ lấy mẫu, xử lý tín hiệu và truyền tin thời gian thực.        |
| Bộ nhớ Flash                    | 64 KB                               | Lưu chương trình điều khiển của node.                                       |
| Bộ nhớ SRAM                     | 20 KB                               | Lưu biến làm việc và bộ đệm mẫu ADC trong quá trình xử lý.                  |
| Bộ chuyển đổi tương tự–số (ADC) | 2 bộ ADC, độ phân giải 12 bit       | Số hóa đồng thời tín hiệu từ kênh đo dòng và kênh đo quang.                 |
| Bộ điều khiển DMA               | 7 kênh                              | Tự động chuyển mẫu từ ADC vào SRAM, giảm tải cho CPU.                       |
| Giao tiếp nối tiếp              | USART, SPI, I²C, CAN, USB           | Dùng USART giao tiếp với IC MAX3485 để truyền dữ liệu qua RS-485.           |
| Giao diện nạp và gỡ lỗi         | SWD (Serial Wire Debug)             | Nạp chương trình và gỡ lỗi trực tiếp cho node.                              |

**Cơ chế lấy mẫu Timer–ADC–DMA:** Trong node, ba ngoại vi này phối hợp thu nhận mẫu tự động để giảm tải CPU và giữ chu kỳ lấy mẫu đồng đều: [11], [12]

- **Timer:** Phát xung kích theo chu kỳ cố định để bắt đầu mỗi lần chuyển đổi ADC. [12]
- **ADC (12 bit):** Số hóa điện áp đo thành 4096 mức; bước lượng tử lý tưởng là $q = \frac{V_{\mathrm{ref}}}{2^{12}}$. Với điện áp tham chiếu $V_{\mathrm{DDA}} = 3{,}3\text{ V}$, độ phân giải đạt $q \approx 0{,}806\text{ mV/mức}$. [11], [12]
- **DMA:** Tự động chuyển kết quả từ thanh ghi ADC vào bộ đệm SRAM để CPU xử lý theo khối (tính RMS dòng điện và theo dõi xung quang). [12]

## 2.3.5. Bộ thu phát RS-485 (MAX3485)

Để chuyển đổi giữa mức tín hiệu UART 3,3 V của vi điều khiển và tín hiệu vi sai trên đường truyền RS-485 (trình bày ở mục 2.2.2), đồ án sử dụng IC MAX3485 và module MAX3485. [13], [14]

### 2.3.5.1. IC MAX3485

MAX3485 là IC thu phát RS-485 bán song công (dùng chung cặp dây A/B, luân phiên phát và nhận) hoạt động ở nguồn 3,3 V. IC chuyển đổi hai chiều giữa tín hiệu UART của vi điều khiển và tín hiệu vi sai trên đường truyền A/B. [13]

![IC thu phát MAX3485ESA](hinh_chuong_2/2_29_max3485esa_sop8.png)

*Hình 2.29. IC MAX3485ESA dạng SOIC-8.*

**Ngưỡng phân biệt bit:** Khi /RE ở mức 0, bộ thu được bật. Bit đưa ra chân RO được xác định từ hiệu điện áp $V_{\mathrm{AB}} = V_{\mathrm{A}} - V_{\mathrm{B}}$. [13]

- **Bit 1:** $V_{\mathrm{AB}} \ge +0{,}2\,\mathrm{V}$ (dây A cao hơn dây B ít nhất 0,2 V).
- **Bit 0:** $V_{\mathrm{AB}} \le -0{,}2\,\mathrm{V}$ (dây B cao hơn dây A ít nhất 0,2 V).
- **Vùng bất định:** Khi $-0{,}2\,\mathrm{V} < V_{\mathrm{AB}} < +0{,}2\,\mathrm{V}$, mức logic đầu ra không được bảo đảm.

**Điều khiển thu phát:** Nối chung DE và /RE để vi điều khiển chỉ cần một chân điều khiển khi chuyển giữa hai chế độ phát và nhận trên cùng cặp dây A/B. [13]

- **Mức 0 – Nhận:** DE ở mức 0 nên bộ phát nhả đường dây A/B để thiết bị bên kia phát. /RE ở mức 0 nên bộ thu đọc tín hiệu A/B và đưa dữ liệu ra RO.
- **Mức 1 – Phát:** DE ở mức 1 nên bộ phát đưa dữ liệu từ DI lên A/B. /RE ở mức 1 nên bộ thu tắt, tránh nhận lại dữ liệu do chính IC đang phát.

*Bảng 2.8. Chức năng các chân của IC thu phát MAX3485. [13]*

| Chân IC | Tên tín hiệu | Tên đầy đủ tiếng Anh         | Chức năng                                                   |
| ------- | ------------ | ---------------------------- | ----------------------------------------------------------- |
| 1       | RO           | Receiver Output              | Đầu ra dữ liệu của bộ thu, đưa về chân RX của UART.         |
| 2       | /RE          | Receiver Enable (active low) | Bật bộ thu khi ở mức 0.                                     |
| 3       | DE           | Driver Enable                | Bật bộ phát khi ở mức 1.                                    |
| 4       | DI           | Driver Input                 | Đầu vào dữ liệu của bộ phát, nhận từ chân TX của UART.      |
| 5       | GND          | Ground                       | Điểm tham chiếu chung của mạch.                             |
| 6       | A            | Noninverting Bus Terminal    | Đầu tín hiệu vi sai không đảo, dùng chung khi phát và nhận. |
| 7       | B            | Inverting Bus Terminal       | Đầu tín hiệu vi sai đảo, dùng chung khi phát và nhận.       |
| 8       | VCC          | Positive Supply Voltage      | Chân cấp nguồn 3,3 V.                                       |

### 2.3.5.2. Module MAX3485

Module MAX3485 là bo chuyển đổi UART–RS-485 dùng để kết nối cổng UART của vi điều khiển với cặp dây A/B. Ký hiệu RXD/TXD trên bo đặt theo chiều dữ liệu của module và đã được đối chiếu thông mạch với các chân IC theo datasheet (Bảng 2.9). [13]

![Hai mặt của module MAX3485](hinh_chuong_2/2_30_module_max3485_rs485_v205_mat_ic_tren.png)

*Hình 2.30. Hai mặt của module MAX3485.*

*Bảng 2.9. Đối chiếu chân module MAX3485 với chân IC và chức năng.*

| Chân module | Chân tương ứng trên IC MAX3485 | Chức năng                              |
| ----------- | ------------------------------ | -------------------------------------------------- |
| EN          | /RE (2) và DE (3) nối chung    | Mức 1 chọn phát, mức 0 chọn nhận.          |
| VCC         | VCC (8)                        | Nhận nguồn 3,3 V.                                  |
| RXD         | DI (4)                         | Nhận dữ liệu từ chân TX của vi điều khiển để phát lên A/B. |
| TXD         | RO (1)                         | Đưa dữ liệu nhận từ A/B về chân RX của vi điều khiển.      |
| GND         | GND (5)                        | Nối với GND của mạch.                              |
| A           | A (6)                          | Nối với dây A của đường truyền RS-485.             |
| B           | B (7)                          | Nối với dây B của đường truyền RS-485.             |

## 2.3.6. ESP32 DevKit V1

ESP32 DevKit V1 là bo phát triển sử dụng vi điều khiển ESP32, đảm nhiệm vai trò **bên nhận (Gateway)** trong đồ án. Vi điều khiển ESP32 dùng lõi xử lý Xtensa LX6 32 bit. [15] Bo nhận bản tin từ node qua cổng UART nối với module MAX3485, xử lý và đẩy dữ liệu lên máy tính giám sát qua cổng USB–UART tích hợp. [15], [24]

![Bo ESP32 DevKit V1 dùng cổng USB Type-C](hinh_chuong_2/2_31_esp32_devkit_v1_thuc_te.png)

*Hình 2.31. ESP32 DevKit V1 với cổng USB Type-C.*

*Bảng 2.10. Tóm tắt thông số kỹ thuật của ESP32 DevKit V1 và vai trò tại bên nhận. [15], [24]*

| Đặc tính kỹ thuật | Giá trị / Đặc tính | Vai trò tại bên nhận (Gateway) |
| --- | --- | --- |
| Vi điều khiển & xung nhịp | Xtensa 32-bit LX6, tối đa 240 MHz | Xử lý nhanh bản tin nhận về và điều khiển luồng truyền. |
| Bộ nhớ | 520 KB SRAM, 4 MB Flash | Đệm gói tin UART và lưu chương trình, cấu hình. |
| Điện áp logic GPIO | 3,3 V | Tương thích trực tiếp với module MAX3485, không cần mạch chuyển mức. |
| Giao tiếp nối tiếp | Nhiều bộ UART phần cứng | Tách riêng UART giao tiếp RS-485 với cổng USB–UART lên máy tính. |
| Cổng USB–UART tích hợp | USB Type-C | Cấp nguồn cho bo và truyền dữ liệu trực tiếp lên máy tính giám sát. |
| Kết nối không dây | Wi-Fi 802.11 b/g/n, Bluetooth | Sẵn sàng mở rộng gửi cảnh báo hoặc giám sát từ xa. |

**Cơ chế xử lý tại Gateway:** ESP32 DevKit V1 dùng một bộ UART phần cứng để nhận gói tin từ module MAX3485 (đồng thời điều khiển chân chọn chiều thu/phát), kiểm tra tính toàn vẹn dữ liệu trong bộ đệm SRAM rồi chuyển tiếp qua cổng USB–UART lên máy tính giám sát. Nhờ tách riêng hai giao diện nối tiếp và có sẵn kết nối không dây, hệ thống vừa đảm bảo truyền nhận ổn định tại chỗ vừa sẵn sàng mở rộng giám sát từ xa. [15], [24]

## 2.3.7. IC ổn áp LD1117S33TR

![IC ổn áp LD1117S33TR dạng SOT-223](hinh_chuong_2/2_32_ld1117s33tr.png)
*Hình 2.32. IC ổn áp LD1117S33TR.*

LD1117S33TR là IC ổn áp tuyến tính sụt áp thấp (LDO) của STMicroelectronics. Với đầu vào 5 V, IC hạ điện áp xuống 3,3 V và giữ đầu ra ổn định khi dòng tải thay đổi.

*Bảng 2.11. Thông số kỹ thuật của IC ổn áp LD1117S33TR.*

| Thông số                                    | Giá trị                                         | Ý nghĩa áp dụng trong đồ án                                                                                                                                                    |
| ------------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Điện áp ra ($V_{\mathrm{OUT}}$)             | 3,3 V ($\pm 1\%$ ở $25^\circ\text{C}$)          | Cấp nguồn chuẩn 3,3 V cho vi điều khiển và cảm biến.                                                                                                                           |
| Điện áp sụt áp ($V_{\mathrm{DROP}}$)        | 1,1 V điển hình (tối đa 1,2 V @ 800 mA)         | Theo điều kiện trong bảng, IC cần điện áp đầu vào tối thiểu khoảng 4,5 V để giữ đầu ra ở 3,3 V. Nếu điện áp đầu vào thấp hơn mức này, IC có thể không giữ được đầu ra ở 3,3 V. |
| Điện áp vào tối đa ($V_{\mathrm{IN\_MAX}}$) | 15 V                                            | Giới hạn an toàn ngõ vào.                                                                                                                                                      |
| Dòng ra tối đa ($I_{\mathrm{OUT}}$)         | 800 mA                                          | Dòng điện tối đa IC có thể cấp cho tải. Dòng sử dụng thực tế phụ thuộc vào khả năng tản nhiệt.                                                                                 |
| Bảo vệ tích hợp                             | Quá dòng & quá nhiệt ($\sim 150^\circ\text{C}$) | Tự ngắt khi sự cố quá tải hoặc quá nhiệt.                                                                                                                                      |


Công suất tỏa nhiệt trên IC ổn áp được ước tính theo công thức:

$$
P_{\mathrm{tỏa\ nhiệt}} \approx (V_{\mathrm{in}} - V_{\mathrm{out}})I_{\mathrm{tải}}\tag{2-9}
$$

Trong đó:

- $P_{\mathrm{tỏa\ nhiệt}}$ là công suất tỏa nhiệt trên IC (W).
- $V_{\mathrm{in}}$ là điện áp đầu vào của IC (V).
- $V_{\mathrm{out}}$ là điện áp đầu ra của IC (V).
- $I_{\mathrm{tải}}$ là dòng điện IC cấp cho tải (A).

**Giới hạn công suất tỏa nhiệt.** Theo datasheet của STMicroelectronics, nhiệt độ mối nối bên trong chip LD1117S33TR khi hoạt động không được vượt quá 125 °C. Từ giới hạn nhiệt độ này, có thể ước tính công suất tỏa nhiệt tối đa theo công thức:

$$
P_{\max} \approx \frac{T_{\mathrm{J,max}}-T_{\mathrm{A}}}{R_{\theta\mathrm{JA}}}\tag{2-10}
$$

Trong đó:

- $P_{\max}$ là công suất tỏa nhiệt tối đa theo điều kiện tản nhiệt đang xét (W).
- $T_{\mathrm{J,max}}$ là nhiệt độ tối đa cho phép bên trong chip khi hoạt động (°C).
- $T_{\mathrm{A}}$ là nhiệt độ môi trường quanh IC (°C).
- $R_{\theta\mathrm{JA}}$ là điện trở nhiệt từ mối nối ra môi trường (°C/W).

Ví dụ, với môi trường 25 °C và điện trở nhiệt tham khảo 110 °C/W của vỏ SOT-223, IC có thể tỏa khoảng $(125-25)/110 \approx 0{,}91\,\mathrm{W}$ trước khi nhiệt độ bên trong đạt 125 °C. Môi trường càng nóng hoặc PCB tản nhiệt càng kém thì mức công suất cho phép càng thấp.

Theo datasheet của STMicroelectronics, cần mắc tụ tối thiểu 10 µF giữa chân $V_{\mathrm{OUT}}$ và GND. Tụ nạp hoặc xả khi dòng tải thay đổi đột ngột, giúp điện áp đầu ra ít dao động trong lúc IC điều chỉnh. 

![Mạch ứng dụng LD1117](hinh_chuong_2/2_33_mach_ung_dung_ld1117.png)

*Hình 2.33. Mạch ứng dụng LD1117 phiên bản điện áp đầu ra cố định.*

## 2.3.8. Linh kiện phụ trợ

### 2.3.8.1. Điện trở

Điện trở là linh kiện thụ động tạo ra điện áp trên hai đầu khi có dòng điện chạy qua, theo định luật Ohm. Trong đồ án, điện trở đảm nhiệm các chức năng sau:

- **Chuyển dòng thành điện áp:** Điện trở gánh biến dòng thứ cấp của biến dòng thành điện áp đo. Điện trở hồi tiếp của mạch TIA xác định điện áp đầu ra thay đổi bao nhiêu khi dòng quang điện thay đổi.
- **Tạo mức điện áp nền:** Hai điện trở mắc thành cầu chia áp để dịch tín hiệu xoay chiều vào dải đo của ADC.
- **Lọc tín hiệu:** Điện trở kết hợp với tụ điện thành mạch lọc RC để giảm nhiễu cao tần trước khi tín hiệu đến ADC.
- **Đặt mức logic mặc định:** Điện trở kéo xuống giữ các chân cấu hình và điều khiển ở mức logic thấp khi chưa có tín hiệu điều khiển.
- **Ổn định đường truyền RS-485:** Các điện trở phân cực tạo mức chờ trên hai dây A/B khi không có bộ phát hoạt động. Điện trở kết thúc giúp giảm phản xạ tín hiệu. [17], [36]

![Điện trở](hinh_chuong_2/2_34_dien_tro.png)

*Hình 2.34. Điện trở SMD*

### 2.3.8.2. Tụ điện

Tụ điện là linh kiện thụ động tích trữ năng lượng dưới dạng điện trường; dung kháng giảm khi tần số tăng nên tụ thường dùng để lọc nhiễu cao tần, ổn định nguồn và kết hợp với điện trở tạo mạch lọc RC. 

Trong đồ án, **tụ gốm nhiều lớp (MLCC)** dùng để lọc nhiễu nguồn, tạo mạch lọc RC cho tín hiệu đo và làm tụ tải cho thạch anh. **Tụ tantalum** giúp ổn định điện áp ở đầu vào và đầu ra của IC ổn áp LDO. [19], [20], [26]

![Các loại tụ điện SMD](hinh_chuong_2/2_35_tu_dien_smd.png)

*Hình 2.35. Một số dạng tụ điện dán (SMD) và ký hiệu trên sơ đồ.*

Từ trái sang phải trong Hình 2.35:

- **Tụ gốm MLCC:** Gồm nhiều lớp gốm cách điện xen kẽ các điện cực kim loại. Tụ nhỏ, không phân cực và lọc nhiễu cao tần tốt. Một số loại giảm điện dung khi đặt điện áp một chiều. Ký hiệu trong hình gồm hai bản thẳng song song.
- **Tụ điện phân nhôm:** Gồm lá nhôm, lớp oxit cách điện và chất điện phân. Tụ có điện dung lớn, thường dùng để lọc gợn nguồn. Tụ có phân cực và tuổi thọ giảm khi làm việc ở nhiệt độ cao. Trong hình, bản thẳng là cực dương và bản cong là cực âm.
- **Tụ tantalum:** Dùng tantalum làm cực dương và lớp oxit tantalum làm chất cách điện. Tụ có điện dung lớn so với kích thước, phù hợp để ổn định nguồn. Tụ nhạy với điện áp ngược nên cần lắp đúng cực. Trên linh kiện vỏ vàng, vạch màu đánh dấu cực dương.
- **Tụ phân cực vỏ xám:** Dấu $+$ trên ký hiệu chỉ cực dương. Cấu tạo, công dụng và ưu nhược điểm cụ thể cần xác định theo mã linh kiện.

### 2.3.8.3. Thạch anh YXC YSX531SL 8MHz

Thạch anh YXC YSX531SL 8 MHz là linh kiện cộng hưởng thụ động. Tinh thể thạch anh cộng hưởng ở tần số xác định nhờ hiệu ứng áp điện. Khi kết hợp với mạch dao động trong vi điều khiển và hai tụ tải, linh kiện giúp duy trì xung nhịp ổn định. [11], [12]

Đồ án chọn thạch anh này vì:

- **Phù hợp với STM32F103C8T6:** Tần số 8 MHz nằm trong dải dao động thạch anh ngoài của STM32F103C8T6. Bộ nhân tần PLL có thể nhân 8 MHz lên 72 MHz để làm xung nhịp hệ thống. [11], [12]
- **Giúp giữ chu kỳ lấy mẫu ổn định:** Xung nhịp hệ thống là cơ sở để định thời bộ Timer. Xung nhịp ổn định giúp Timer kích ADC đều đặn theo chu kỳ đã đặt. [11], [12]
- **Phù hợp để gắn trên PCB:** Vỏ dán SMD 5,0 × 3,2 mm có kích thước gọn và hàn trực tiếp lên bề mặt bo.

![Thạch anh YXC YSX531SL](hinh_chuong_2/2_36_thach_anh_ysx531sl.png)

*Hình 2.36. Thạch anh thụ động YXC YSX531SL 8 MHz.*

### 2.3.8.4. Nút nhấn 2 chân 3 × 6 × 2,5 mm

Nút nhấn là công tắc cơ khí thường hở, chỉ đóng tiếp điểm khi có lực nhấn. Trong đồ án, nút nhấn 2 chân kích thước nhỏ gọn **3 × 6 × 2,5 mm** được dùng cho mạch **Reset** của STM32F103C8T6 (kéo chân NRST xuống mức thấp để khởi động lại vi điều khiển khi cần), đồng thời có thể mở rộng làm nút thao tác người dùng hoặc kích hoạt chế độ kiểm thử. [2], [34]

![Nút nhấn hai chân](hinh_chuong_2/2_37_nut_nhan.png)

*Hình 2.37. Nút nhấn 2 chân 3 × 6 × 2,5 mm.*

### 2.3.8.5. Adapter 5 V DC, 2 A

Adapter AC–DC là bộ nguồn chuyển điện xoay chiều thành điện một chiều. Đồ án dùng adapter 5 V DC, 2 A để cấp nguồn cho PCB Node qua jack DC 5,5 × 2,1 mm.

![Adapter 5 V DC, 2 A](hinh_chuong_2/2_38_adapter_5v_2a.png)

*Hình 2.38. Adapter 5 V DC, 2 A.*

### 2.3.8.6. Jack DC cái 5,5 × 2,1 mm

Jack DC cái là đầu nối tiếp nhận phích nguồn DC. Kích thước 5,5 × 2,1 mm tương ứng với đường kính ngoài và đường kính lỗ tâm của phích tương thích.

- **PCB Node** dùng jack DC cái ba chân hàn trực tiếp lên bo để nhận nguồn 5 V DC từ adapter.
- **Bộ tải thử** dùng jack DC cái có cầu đấu Domino hai cực để nối đầu ra 12 V AC của biến áp với dây mạch tải.

![Jack DC cái ba chân gắn PCB](hinh_chuong_2/2_39_jack_dc_55x21.png)

*Hình 2.39. Jack DC cái ba chân dùng trên PCB Node.*

![Jack DC cái có đầu nối Domino hai cực](hinh_chuong_2/2_40_jack_dc_domino.png)

*Hình 2.40. Jack DC cái có cầu đấu Domino dùng cho bộ tải thử.*

### 2.3.8.7. Header

Header là đầu nối dạng hàng chân tiêu chuẩn (2,54 mm) dùng để kết nối bo mạch với cáp hoặc thiết bị ngoại vi bên ngoài. Trong đồ án, header được dùng làm **cổng nạp và gỡ lỗi SWD** (đưa các chân SWDIO, SWCLK, GND, 3V3 ra ngoài để kết nối với mạch nạp ST-Link V2) và dự phòng mở rộng giao tiếp khi thử nghiệm. [35]

![Header SWD](hinh_chuong_2/2_41_header_swd.png)

*Hình 2.41. Đầu nối hàng chân header 2,54 mm.*

### 2.3.8.8. ST-Link V2

ST-Link V2 (ST-LINK/V2) là thiết bị nạp chương trình và gỡ lỗi cho các vi điều khiển STM32. Thiết bị kết nối với máy tính qua USB và giao tiếp với STM32F103C8T6 qua SWD (Serial Wire Debug). SWD dùng hai đường tín hiệu chính là SWDIO để trao đổi dữ liệu hai chiều và SWCLK để đồng bộ quá trình truyền.

Khi nạp, ST-Link V2 chuyển chương trình từ máy tính vào bộ nhớ Flash của vi điều khiển. Khi gỡ lỗi, thiết bị cho phép dừng chương trình tại điểm đặt trước, chạy từng bước và kiểm tra giá trị thanh ghi hoặc bộ nhớ.
![Thiết bị nạp và gỡ lỗi ST-Link V2](hinh_chuong_2/2_42_st_link_v2.png)

*Hình 2.42. Thiết bị nạp và gỡ lỗi ST-Link V2.*

### 2.3.8.9. Cầu đấu

Cầu đấu (terminal block) là đầu nối kẹp vít giúp cố định dây dẫn chắc chắn và dễ tháo lắp trên bo mạch. Đồ án sử dụng dòng **cầu đấu KF128**, gồm **loại 2 cực** để đấu hai dây thứ cấp của biến dòng CT và **loại 3 cực** để đấu các dây A, B, GND của đường truyền RS-485. [33]

![Cầu đấu KF128](hinh_chuong_2/2_43_cau_dau_kf128.png)

*Hình 2.43. Cầu đấu dây KF128 (terminal block).*

### 2.3.8.10. Cáp tín hiệu xoắn cặp RS-485

Cáp tín hiệu RS-485 dùng cấu trúc cặp dây xoắn giúp giảm nhiễu điện từ trên hai đường tín hiệu vi sai A/B, kết hợp lớp chống nhiễu bên ngoài để hạn chế nhiễu xuyên từ môi trường. Trong đồ án, cáp RS-485 mã RBTF-2P22L2 (2 cặp xoắn / 4 lõi, cỡ dây 22 AWG, tiết diện 0,32 mm², hai lớp chống nhiễu gồm màng nhôm và lưới bện, đường kính ngoài 7,6 mm, trở kháng đặc trưng 120 Ω) được dùng để truyền cặp tín hiệu vi sai A/B và nối dây GND tham chiếu giữa Node và Gateway.

![Cáp tín hiệu xoắn cặp RS-485 RBTF-2P22L2](hinh_chuong_2/2_44_cap_tin_hieu_rs485_rbtf_2p22l2.png)

*Hình 2.44. Cáp tín hiệu xoắn cặp RS-485 RBTF-2P22L2.*

### 2.3.8.11. Bộ chuyển đổi USB–RS-485 CH340

Bộ chuyển đổi USB–RS-485 cho phép máy tính gửi và nhận dữ liệu trên đường RS-485. CH340 chuyển đổi giữa USB và UART, còn mạch thu phát RS-485 chuyển đổi giữa UART và tín hiệu vi sai trên cặp dây A/B.

Đồ án dùng bộ chuyển đổi này để nối laptop trực tiếp với cổng RS-485 của Node khi kiểm tra truyền thông.

![Bộ chuyển đổi USB–RS-485 CH340](hinh_chuong_2/2_45_usb_rs485_ch340.png)

*Hình 2.45. Bộ chuyển đổi USB–RS-485 CH340.*

### 2.3.8.12. Adapter AC–AC Jameco ReliaPro 12VAC15A

Adapter AC–AC là bộ nguồn dùng biến áp để hạ điện áp xoay chiều. Đồ án dùng adapter Jameco ReliaPro 12VAC15A để cấp nguồn cho bộ tải thử biến dòng CT. Đầu ra danh định ghi trên nhãn là 12 V AC, 1,5 A.

![Adapter AC–AC Jameco ReliaPro 12VAC15A](hinh_chuong_2/2_46_jameco_12vac.png)

*Hình 2.46. Adapter AC–AC Jameco ReliaPro 12VAC15A.*

### 2.3.8.13. Điện trở sứ 50 Ω, 25 W

Điện trở sứ công suất chuyển điện năng thành nhiệt khi có dòng chạy qua. Đồ án dùng điện trở sứ 50 Ω, 25 W cho các nhánh tải để tạo các mức dòng AC khi kiểm thử biến dòng CT.

![Điện trở sứ 50 Ω, 25 W](hinh_chuong_2/2_47_dien_tro_su_50ohm.png)

*Hình 2.47. Điện trở sứ 50 Ω, 25 W.*

### 2.3.8.14. Dây điện bọc silicone

Dây điện bọc silicone có lớp cách điện mềm, phù hợp khi cần đi dây gần nguồn nhiệt. AWG là thang cỡ dây dẫn. Số AWG càng nhỏ thì tiết diện lõi dẫn càng lớn.

Đồ án dùng dây silicone 20 AWG để nối các nhánh điện trở trong bộ tải thử 12 V AC.

![Dây điện bọc silicone](hinh_chuong_2/2_48_day_silicone_awg.png)

*Hình 2.48. Dây điện bọc silicone.*

# 2.4. Giới thiệu phần mềm thiết kế mạch Altium Designer

Đồ án sử dụng **Altium Designer** để thiết kế sơ đồ nguyên lý (Schematic), bố trí linh kiện, đi dây mạch in hai lớp (PCB Layout), kiểm tra quy tắc thiết kế (DRC) và xuất bộ tệp gia công Gerber/NC Drill.

Altium Designer là phần mềm thiết kế mạch điện tử do Altium Limited phát triển. Công ty này do Nick Martin thành lập năm 1985 tại Hobart, Australia. Sản phẩm ban đầu của công ty là Protel PCB, một công cụ thiết kế mạch in và là tiền thân của Altium Designer. [45]

![Biểu trưng Altium Designer](hinh_chuong_2/2_49_altium-designer-21.png)

*Hình 2.49. Biểu trưng Altium Designer.*

Phần mềm tích hợp vẽ sơ đồ nguyên lý, quản lý thư viện linh kiện, bố trí và đi dây PCB, kiểm tra luật thiết kế và xuất dữ liệu gia công. Chương 3 trình bày quá trình thiết kế PCB Node hai lớp trên Altium Designer **21.3.2**, từ sơ đồ nguyên lý đến bộ tệp Gerber và NC Drill. [46]

Altium Designer được sử dụng rộng rãi trong thiết kế điện tử. Báo cáo của Altium cho kỳ kết thúc ngày 31/12/2023 ghi nhận hơn 100.000 người dùng Altium Designer. [47] Diễn đàn chính thức [Altium Forums](https://forum.live.altium.com/) là nơi người dùng trao đổi về thư viện linh kiện, đi dây và xử lý lỗi thiết kế. [48]

# 2.5. Kết luận chương

Chương 2 đã trình bày cơ sở lý thuyết làm nền tảng cho thiết kế hệ thống phát hiện và giám sát chớp hồ quang. Đồ án kết hợp biến dòng và photodiode để thu đồng thời hai tín hiệu dòng điện và ánh sáng, sử dụng kiến trúc Node–Gateway nối trực tiếp qua đường truyền RS-485 chống nhiễu. Tại đầu nhận, Gateway kiểm tra khung bản tin, chuyển dữ liệu qua USB để ghi số liệu tại chỗ và gửi qua giao thức MQTT trên nền TCP/IP để giám sát từ xa. Đồng thời, các linh kiện chính, linh kiện phụ trợ và công cụ thiết kế phần cứng Altium Designer cũng đã được lựa chọn phù hợp với yêu cầu đề tài.

Những nội dung này là cơ sở trực tiếp để triển khai thiết kế sơ đồ nguyên lý, mạch in PCB ở Chương 3 và tổ chức phần mềm nhúng Node–Gateway theo kiến trúc phân lớp ở Chương 4.

# Tài liệu tham khảo Chương 2

[1] OpenStax, [Faraday’s Law](https://openstax.org/books/university-physics-volume-2/pages/13-1-faradays-law), *University Physics Volume 2*, mục 13.1.

[2] OpenStax, [Lenz’s Law](https://openstax.org/books/university-physics-volume-2/pages/13-2-lenzs-law), mục 13.2.

[3] OpenStax, [Transformers](https://openstax.org/books/university-physics-volume-2/pages/15-6-transformers), mục 15.6.

[4] Texas Instruments, [TIDUBK3A](https://www.ti.com/lit/ug/tidubk3a/tidubk3a.pdf), mục 4.1: mô hình CT và burden. Tỷ số danh định 1000:1 của DL-CT08CL6-1000/1 được chủ đề tài xác nhận; thông tin này không phải kết quả đo hay số liệu của tài liệu TI.

[5] Hamamatsu Photonics, [Si photodiodes](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/si_pd_kspd9001e.pdf), mục 1–3.

[6] ams OSRAM, [BPW 34 S](https://look.ams-osram.com/m/1f206a499ac1f0b2/original/BPW-34-S.pdf), Version 1.7, trang 1–4.

[7] Microchip, [MCP6001/1R/1U/2/4](https://ww1.microchip.com/downloads/aemDocuments/documents/MSLD/ProductDocuments/DataSheets/MCP6001-1R-1U-2-4-1-MHz-Low-Power-Op-Amp-DS20001733L.pdf), DS20001733L, trang 1–4 và mục 4.7.1.

[8] Analog Devices, [MT-032: Ideal Voltage Feedback Op Amp](https://www.analog.com/media/en/training-seminars/tutorials/MT-032.pdf).

[9] Analog Devices, [AN-581: Biasing and Decoupling Op Amps in Single Supply Applications](https://www.analog.com/en/resources/app-notes/an-581.html).

[10] Analog Devices, [Optimizing Precision Photodiode Sensor Circuit Design](https://www.analog.com/en/resources/technical-articles/optimizing-precision-photodiode-sensor-circuit-design.html).

[11] STMicroelectronics, [STM32F103x8/xB](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf), DS5319.

[12] STMicroelectronics, [RM0008](https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-advanced-arm-based-32-bit-mcus-stmicroelectronics.pdf), các phần ADC, DMA, timer và USART.

[13] Analog Devices, [MAX3483–MAX3491](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX3483-MAX3491.pdf), datasheet MAX3485.

[14] Texas Instruments, [The RS-485 Design Guide](https://www.ti.com/lit/an/slla272d/slla272d.pdf), SLLA272D.

[15] Espressif Systems, [ESP32 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf).

[16] Espressif Systems, [UART — ESP32](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/uart.html).

[17] Vishay, [D/CRCW e3](https://www.vishay.com/docs/20035/dcrcwe3.pdf).

[18] Murata, [The voltage characteristics of electrostatic capacitance](https://article.murata.com/en-eu/article/voltage-characteristics-of-electrostatic-capacitance).

[19] KYOCERA AVX, [C0G (NP0) Dielectric](https://datasheets.kyocera-avx.com/C0GNP0-Dielectric.pdf).

[20] Ảnh biến dòng DL-CT08CL6-1000/1 do người dùng cung cấp.

[21] Ashlea Components, [BPW34S](https://www.ebay.co.uk/itm/152329016265), nguồn ảnh sản phẩm.

[22] Udelchips, [STM32F103C8T6](https://www.udelchips.com/sale-50535839-stm32f103c8t6-lqfp-48-arm-cortex-m3-32-bit-microcontroller-mcu.html), nguồn ảnh sản phẩm.

[23] IC Đây Rồi, [MAX3485ESA](https://icdayroi.com/max3485esa), nguồn ảnh sản phẩm.

[24] RobuKits, [ESP32 DevKit V1](https://robukits.in/product/301/esp32-development-board-esp32-devkit-v1), nguồn ảnh bo USB Type-C.

[25] MakerBazar, [TTL to RS485 Converter](https://makerbazar.in/products/ttl-to-rs485-power-supply-converter-board-hardware-auto-control-module), nguồn ảnh module MAX3485. Các thông số IC được dẫn theo [13].

[26] Vishay, [VJ Commercial Series](https://www.vishay.com/en/product/45199/), nguồn ảnh tụ gốm SMD.

[27] KYOCERA AVX, [TAJ Series](https://datasheets.kyocera-avx.com/TAJ.pdf).

[28] Vishay, [293D](https://www.vishay.com/en/product/40002/), nguồn ảnh hình dáng tụ tantalum SMD.

[29] STMicroelectronics, [LD1117](https://www.st.com/resource/en/datasheet/ld1117.pdf).

[30] RS, [LD1117S33TR](https://no.rs-online.com/web/p/voltage-regulators/7140697), nguồn ảnh sản phẩm.

[31] Abracon, [ABM3B-8.000MHZ-B2-T](https://abracon.com/parametric/crystals/ABM3B-8.000MHZ-B2-T), đặc tính và ảnh dòng ABM3B.

[32] Ozzie Brand Electronics, [Jack DC 5,5 × 2,1 mm](https://www.ebay.co.uk/itm/314965119880), nguồn ảnh đầu nối.

[33] TE Connectivity, [282837-2](https://www.te.com/en/product-282837-2.html), [282836-3](https://www.te.com/en/product-282836-3.html); [bản thông tin sản phẩm có ảnh](https://atta.szlcsc.com/upload/public/pdf/source/20250108/DF0C0F8ED50C403021AE517BE46E65FE.pdf).

[34] Điện tử Nguyễn Hiền, [Nút nhấn hai chân SMD 3×6×2,5 mm](https://dientunguyenhien.vn/show/913), nguồn ảnh sản phẩm.

[35] Adam Tech, [PH1-05-UA qua DigiKey](https://www.digikey.com/en/products/detail/adam-tech/PH1-05-UA/9830343), nguồn ảnh header 1×5.

[36] [0805 SMD Chip Resistors](https://www.ebay.com/itm/225462667779), nguồn ảnh điện trở trên băng linh kiện.

[37] KMET, [1S23 Arc Flash Module – 2 point sensors / 1 zone](https://kmet.com.vn/1s23-arc-flash-monitor-2-point-sensors-1-zone), bản lưu trong thư mục Tai_lieu_tham_khao; nguồn mô tả sản phẩm và ảnh 1S23.

[38] Mors Smitt, [1S23 — ARC Fault Interface Module](https://www.morssmitt.com/uploads/files/catalog/products/1s23-k.pdf), Issue K, 13/06/2024, trang 2–4: nguyên lý đầu ra tác động, giám sát cảm biến và sơ đồ ứng dụng.

[39] RMS, [1S23 — Technical Bulletin](https://www.ri-tech.cz/wp-content/uploads/2020/02/1s23-technical-bulletin.pdf), trang 4, mục “Application”; tài liệu của hãng được lưu trên website nhà phân phối RI-TECH, nguồn hình bố trí thiết bị.

[40] [Wire Type Current Transformer](https://ae01.alicdn.com/kf/S8ee21b9fff4b4583b455c04371da38dej.pdf), bản catalog lưu trên AliCDN, bản vẽ và bảng thông số DL-CT08CL6-1000/1.

[41] Schneider Electric, [MV Technical Guide](https://download.se.com/doc/SE11879/MV%20technical%20guide.pdf), mục “Current transformer”; [Difference among Rogowski coils, LVCTs and conventional CTs](https://www.se.com/be/nl/faqs/FAQ000239163/), các mức dòng thứ cấp phổ biến.

[42] Schneider Electric, [Current transformer shorting blocks and open-secondary hazards](https://www.se.com/us/en/faqs/FA125574/).

[43] [Comparative Analysis of Optical Radiation Emitted by Electric Arc Generated at AC and DC Voltage](https://doi.org/10.3390/en13195137), *Energies*, 2020.

[44] [Multi-spectral Characteristics of Arc Discharge in Switch Cabinet](https://doi.org/10.1088/1742-6596/2359/1/012005), *Journal of Physics: Conference Series*.

[45] Altium Limited, [Investor Presentation, August 2014](https://cdn.files.altium.com/sites/default/files/2016-10/altium-limited-investor-presentation-aug-2014.pdf#page=5) và [Annual Report 2003](https://cdn.files.altium.com/sites/default/files/2016-10/annualreport2003.pdf#page=12), lịch sử thành lập và sản phẩm Protel PCB.

[46] Altium, [Historical Public Release Notes](https://www.altium.com/documentation/altium-designer/public-historical-release-notes), mục Altium Designer 21, bản 21.3.2.

[47] Altium Limited, [Half-Year Report to 31 December 2023](https://cdn.files.altium.com/sites/default/files/2024-02/ALU%204D%20and%20HY_24.pdf#page=7), số người dùng Altium Designer.

[48] Altium, [Getting Connected: Altium’s User Community Forums](https://resources.altium.com/p/getting-connected-altiums-user-community-forums), giới thiệu diễn đàn người dùng.

[49] F. Buschmann, R. Meunier, H. Rohnert, P. Sommerlad và M. Stal, [*Pattern-Oriented Software Architecture, Volume 1: A System of Patterns*](https://www.wiley.com/en-us/pattern-oriented-software-architecture-volume-1-a-system-of-patterns-p-9780471958697), Wiley, 1996, mục “Layers”, tr. 31–51.

[59] ITU-T, [*Overview of the Internet of things*](https://www.itu.int/rec/T-REC-Y.4000/en), Khuyến nghị Y.4000/Y.2060, 2012, mục 3.2.2 và mục 6.2, [Hình 2](https://www.itu.int/en/publications/Documents/tsb/2016-InternetOfThings/files/basic-html/page23.html).

[60] A. Banks và R. Gupta (biên tập), [*MQTT Version 3.1.1*](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html), OASIS Standard, 2014, các mục 3.1–3.3, 3.8, 3.14, 4.2 và 4.7.

[62] R. Braden (biên tập), [*RFC 1122. Requirements for Internet Hosts — Communication Layers*](https://www.rfc-editor.org/rfc/rfc1122.html#section-1.1.3), 1989, mục 1.1.3, 3 và 4.

[63] W. Simpson (biên tập), [*RFC 1662. PPP in HDLC-like Framing*](https://www.rfc-editor.org/rfc/rfc1662), 1994, phụ lục C.2, thuật toán FCS 16 bit.

[65] *Phân tích phương án và lựa chọn công nghệ truyền tin*, mục 2.5.1 của báo cáo mẫu về giám sát sạt lở, Hình 2.7 và Hình 2.8, ảnh trích do người dùng cung cấp.

[66] *TCP/IP Layers – Protocols (Examples)*, ảnh đính kèm do người dùng cung cấp cho Hình 2.17.

[67] Microchip Technology, [*Getting Started – USART*](https://ww1.microchip.com/downloads/en/DeviceDoc/USART.pdf#page=5), 2001, tr. 5, hình dạng sóng truyền nối tiếp 8 bit.

[69] R. N. Taylor, N. Medvidovic và E. M. Dashofy, [*Software Architecture: Foundations, Theory, and Practice – Designing Architectures*](https://courses.ece.ubc.ca/417/public/Designing_Architectures.pdf#page=28), Wiley, 2008, slide 28 “Layered Systems/Virtual Machines”, bản lưu tại University of British Columbia.

[70] Dương Xuân Tuấn, *Thiết kế hệ thống IoT giám sát và điều khiển tòa nhà*, đồ án tốt nghiệp, Đại học Bách khoa Hà Nội, 2026, mục 2.6, Hình 2.10–2.13, tr. 18–21.

[71] R. Fielding, M. Nottingham và J. Reschke (biên tập), [*HTTP Semantics*](https://www.rfc-editor.org/rfc/rfc9110.html), RFC 9110, 2022, mục 3.4 và 9.3.

[72] Z. Shelby, K. Hartke và C. Bormann, [*The Constrained Application Protocol (CoAP)*](https://www.rfc-editor.org/rfc/rfc7252.html), RFC 7252, 2014, mục 2–4.

[73] R. Fielding, M. Nottingham và J. Reschke (biên tập), [*HTTP/1.1*](https://www.rfc-editor.org/rfc/rfc9112.html), RFC 9112, 2022, mục 2.1 và 3.

[74] Arm, [*An Open Approach to IoT for Cortex-M*](https://www.arm.com/-/media/arm%20developer%20community/pdf/iot/arm-open-iot-platform-approach.pdf#page=2), 2020, Hình 1.

[75] NDLA, [*Bussnettverk*](https://ndla.no/r/energi--og-styresystemer-el-ele-vg1/bussnettverk/c5741cff73), nguồn Hình 2.12.

[76] Belden, [*9841 – Industrial Protocol / Data Bus Cable*](https://catalog.belden.com/index.cfm?event=pd&p=PF_9841&tab=downloads), nguồn Hình 2.13.

[77] P. Sethi và S. R. Sarangi, [*Internet of Things: Architectures, Protocols, and Applications*](https://doi.org/10.1155/2017/9324035), *Journal of Electrical and Computer Engineering*, 2017, mục 2.1, mô hình IoT ba lớp.

[78] mPython, [*Tài liệu mPython 2.0.1*](https://mpython.readthedocs.io/zh-cn/v2.0.1/tutorials/advance/iot/index.html), mục 8.1.3 về kiến trúc IoT, nguồn Hình 2.16.
