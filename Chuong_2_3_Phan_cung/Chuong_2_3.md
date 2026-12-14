# CHƯƠNG 2: CƠ SỞ LÝ THUYẾT

## 2.1. Tìm hiểu về hệ thống bảo vệ hồ quang công nghiệp

### 2.1.1. Cảm biến ánh sáng công nghiệp

#### 2.1.1.1. Giới thiệu mô-đun bảo vệ hồ quang 1S23

Nhằm xây dựng giải pháp phát hiện chớp hồ quang bằng quang học, đồ án tham khảo mô-đun công nghiệp 1S23 kết hợp cảm biến điểm 1S30 (hãng Mors Smitt). Khi sự cố hồ quang xuất hiện, cảm biến 1S30 thu bức xạ ánh sáng và chuyển đổi thành tín hiệu điện; mô-đun 1S23 tiếp nhận, xử lý tín hiệu và kích hoạt đầu ra tác động gửi tới rơ-le bảo vệ để cô lập sự cố. [37]

![Mô-đun 1S23 và cảm biến quang 1S30](hinh_chuong_2/2_01_module_1s23.png)

*Hình 2.1. Mô-đun 1S23 và cảm biến quang 1S30.*

#### 2.1.1.2. Nguyên lý hoạt động

Hệ thống phát hiện chớp hồ quang 1S23 vận hành theo trình tự cơ bản sau:

1. **Thu nhận ánh sáng:** Cảm biến quang 1S30 được đặt tại khoang cần giám sát trong tủ điện. Khi xảy ra sự cố hồ quang, cảm biến thu ánh sáng chớp bùng lên, chuyển thành tín hiệu điện và truyền về mô-đun 1S23.
2. **Xử lý và phát tín hiệu cảnh báo:** Mô-đun 1S23 so sánh tín hiệu nhận được với ngưỡng cài đặt. Nếu cường độ ánh sáng vượt ngưỡng cho phép, mô-đun lập tức phát tín hiệu tác động đến rơ-le bảo vệ.
3. **Cắt mạch bảo vệ:** Rơ-le nhận tín hiệu và điều khiển máy cắt mở mạch, nhanh chóng cô lập phần bị sự cố để giảm thiểu thiệt hại. [38]

Bên cạnh đó, 1S23 còn có cơ chế tự kiểm tra để hạn chế tác động sai. Nếu cảm biến bị ánh sáng chiếu liên tục quá 500 ms (như khi mở cửa tủ hoặc ánh sáng môi trường chiếu vào), thiết bị sẽ tạm thời vô hiệu hóa chức năng phát tín hiệu cắt và báo trạng thái bất thường, tránh trường hợp ngắt điện nhầm. [38]

#### 2.1.1.3. Thông số chính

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

*Bảng 2.1. Thông số 1S23 được mô tả trong tài liệu sản phẩm KMET đã lưu. [37]*

Các thông số vận hành của mô-đun 1S23 đóng vai trò là cơ sở thực tế để đồ án đặt ra các yêu cầu kỹ thuật cho hệ thống nhúng cần thiết kế. Trong đó, thời gian tác động dưới 2 ms là tiêu chí then chốt để xây dựng khối mạch cảm biến quang có tốc độ đáp ứng tức thời, kịp thời nhận biết chớp hồ quang bùng phát trong tủ điện hạ thế và trung thế. Ngoài ra, cơ chế duy trì xung đầu ra và kiểm soát phơi sáng liên tục (> 500 ms) của thiết bị thương mại cũng gợi mở định hướng xử lý tín hiệu cho vi điều khiển, nhằm đảm bảo nhận diện sự cố tin cậy và ngăn ngừa hiện tượng báo giả do ánh sáng môi trường. [37], [38]

### 2.1.2. Biến dòng công nghiệp

Trong các hệ thống bảo vệ tủ điện, bên cạnh tín hiệu quang từ cảm biến hồ quang, rơ-le bảo vệ luôn cần tín hiệu dòng điện từ các biến dòng (Current Transformer - CT) để thực hiện bảo vệ quá dòng hoặc phối hợp tín hiệu quang và dòng điện để bảo vệ hồ quang.

#### 2.1.2.1. Khái niệm

Biến dòng điện là thiết bị điện từ biến đổi dòng điện xoay chiều có cường độ lớn trong mạch động lực thành dòng điện thứ cấp có cường độ nhỏ hơn. Trong công nghiệp, dòng điện thứ cấp định mức thường là 5 A hoặc 1 A. Biến dòng cách ly điện giữa mạch động lực và mạch đo lường, bảo vệ, đồng thời cung cấp tín hiệu dòng điện thứ cấp cho rơ-le hoặc đồng hồ đo. [41]

#### 2.1.2.2. Phân loại biến dòng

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

#### 2.1.2.3. Thông số và an toàn sử dụng

- **Tỷ số biến dòng ($K_i$)**: là tỷ lệ giữa dòng sơ cấp và dòng thứ cấp định mức. Ví dụ, biến dòng 100/5 A có tỷ số 20:1. Khi dòng sơ cấp là 100 A, dòng thứ cấp danh định là 5 A.
- **Tải thứ cấp định mức**: được ghi bằng VA tại dòng thứ cấp định mức. Khi chọn tải, cần tính cả đồng hồ hoặc rơ-le và dây nối để đối chiếu với điều kiện bảo đảm cấp chính xác của biến dòng.
- **An toàn mạch thứ cấp**: với biến dòng đầu ra dòng điện, phải giữ kín mạch thứ cấp khi sơ cấp đang mang dòng. Hở mạch thứ cấp có thể tạo điện áp cao giữa hai đầu cực, gây nguy hiểm cho người thao tác và làm hỏng cách điện. [42]

### 2.1.3. Ứng dụng trong tủ điện

Khi kết hợp mô-đun phát hiện chớp quang 1S23 cùng biến dòng CT, hệ thống nâng cao độ tin cậy bảo vệ cho tủ điện vỏ kim loại cách điện không khí. Ba sơ đồ dưới đây minh họa cách bố trí cảm biến quang và biến dòng để bảo vệ chọn lọc theo từng vùng khoang tủ. [38], [39]

**Ký hiệu dùng chung trong các sơ đồ:**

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

*Bảng 2.2. Ký hiệu trên sơ đồ bảo vệ hồ quang trong tủ điện.*

#### 2.1.3.1. Khoang đầu cáp và biến dòng

![Bố trí 1S23 bảo vệ khoang đầu cáp và biến dòng](hinh_chuong_2/2_07_khoang_cap_va_ct.png)

*Hình 2.7. Bố trí cảm biến tại khoang đầu cáp và biến dòng.*

- **Bố trí thiết bị:** Hai cảm biến quang 1S30 được lắp tại hai vị trí dễ phát sinh sự cố của nhánh đầu ra là khoang CT và khoang đầu cáp, cùng nối về một mô-đun 1S23.
- **Luồng hoạt động khi có sự cố:**
  1. Khi xảy ra chớp hồ quang tại khoang CT hoặc khoang đầu cáp, cảm biến 1S30 tại vị trí đó thu ánh sáng và truyền tín hiệu về mô-đun 1S23.
  2. Mô-đun 1S23 xử lý tín hiệu và gửi xung tác động tới rơ-le bảo vệ (rơ-le này đồng thời nhận tín hiệu dòng từ CT để phối hợp bảo vệ).
  3. Rơ-le ra lệnh mở máy cắt (CB) đặt phía trên nhánh, ngắt nguồn điện từ thanh cái xuống khoang CT và đầu cáp để cô lập nhánh bị sự cố. [39]

#### 2.1.3.2. Khoang máy cắt và thanh cái

![Bố trí 1S23 bảo vệ khoang máy cắt và thanh cái](hinh_chuong_2/2_08_khoang_may_cat_va_thanh_cai.png)

*Hình 2.8. Bố trí cảm biến tại khoang máy cắt và thanh cái.*

- **Bố trí thiết bị:** Sơ đồ gồm một nhánh đầu vào cấp nguồn cho thanh cái và hai nhánh đầu ra. Vùng thanh cái – máy cắt được giám sát bởi 4 cảm biến 1S30, chia thành 2 cặp nối về 2 mô-đun 1S23; cả hai mô-đun này đều đưa tín hiệu về rơ-le đầu vào. Hai nhánh đầu ra có hai rơ-le riêng nhận tín hiệu từ CT để bảo vệ quá dòng.
- **Luồng hoạt động khi có sự cố:**
  - **Sự cố hồ quang tại vùng thanh cái – máy cắt:** Khi phát hiện chớp sáng bất thường tại vùng này, cảm biến 1S30 truyền tín hiệu về mô-đun 1S23 để xử lý và báo tới rơ-le đầu vào. Rơ-le đầu vào lập tức ra lệnh mở CB nguồn chung, cắt điện toàn bộ thanh cái và cả hai nhánh đầu ra.
  - **Sự cố quá dòng trên từng nhánh đầu ra:** Rơ-le của nhánh đó phát hiện qua CT và chỉ ra lệnh mở CB của riêng nhánh bị sự cố. [39]

#### 2.1.3.3. Phối hợp nhiều khoang

![Bố trí phối hợp 1S23 giám sát nhiều khoang tủ điện](hinh_chuong_2/2_09_phoi_hop_nhieu_khoang.png)

*Hình 2.9. Phối hợp giám sát khoang thanh cái, máy cắt, biến dòng và đầu cáp.*

- **Bố trí thiết bị:** Sơ đồ kết hợp cả hai cấu hình trên với tổng cộng 8 cảm biến 1S30 và 4 mô-đun 1S23, chia thành hai tầng bảo vệ độc lập:
  - **Tầng nguồn chung (thanh cái – máy cắt):** 4 cảm biến nối qua 2 mô-đun 1S23 về rơ-le đầu vào.
  - **Tầng nhánh đầu ra (khoang CT – đầu cáp):** mỗi nhánh được bổ sung 2 cảm biến nối qua 1 mô-đun 1S23 riêng về rơ-le của chính nhánh đó.
- **Luồng hoạt động (bảo vệ chọn lọc theo vùng):**
  - **Hồ quang ở vùng thanh cái – máy cắt:** Rơ-le đầu vào nhận tín hiệu từ 1S23 và mở CB nguồn chung để cô lập toàn tủ.
  - **Hồ quang ở khoang CT – đầu cáp của nhánh nào:** Mô-đun 1S23 của nhánh đó báo về rơ-le nhánh tương ứng để mở CB nhánh đó, giúp các nhánh còn lại vẫn duy trì cấp điện bình thường. [39]

## 2.2. Lựa chọn linh kiện

### 2.2.1. Cảm biến dòng DL-CT08CL6

#### 2.2.1.1. Cấu tạo

Trong hệ thống nhúng của đề tài, việc thu thập tín hiệu dòng điện là điều kiện phối hợp quan trọng nhằm xác định sự cố chớp hồ quang (kết hợp tiêu chí quang và quá dòng). Các biến dòng công nghiệp đầu ra 5 A/1 A ở trên có kích thước cồng kềnh và dòng thứ cấp quá lớn so với vi điều khiển. Do đó, đề tài lựa chọn cảm biến dòng điện **DL-CT08CL6-1000/1**, là loại biến dòng mini dạng xỏ dây chuyên dụng cho bo mạch điện tử với đầu ra mức miliampe. [20], [40]

Cấu tạo của cảm biến DL-CT08CL6-1000/1 gồm:
- **Lõi từ:** Dạng vòng xuyến (toroidal) vật liệu từ tính cao, dẫn từ thông móc vòng giữa hai cuộn dây.
- **Cuộn sơ cấp ($N_1 = 1$):** Là chính dây dẫn pha tải được luồn xuyên qua tâm cảm biến.
- **Cuộn thứ cấp ($N_2 = 1000$):** Quấn đều quanh lõi từ, đưa dòng cảm ứng ra hai dây dẫn mềm nối vào bo mạch.
- **Vỏ bảo vệ:** Vỏ nhựa đúc kín cách điện, bảo vệ cuộn dây và định hình lỗ luồn dây. [20], [40]

![Biến dòng DL-CT08CL6-1000/1](hinh_chuong_2/2_10_ct_thuc_te.png)

*Hình 2.10. Biến dòng DL-CT08CL6-1000/1.*

#### 2.2.1.2. Nguyên lý cảm ứng điện từ

![Nguyên lý hoạt động của biến dòng kiểu luồn dây](hinh_chuong_2/2_11_working_principle_of_current_transformer.png)

*Hình 2.11. Sơ đồ nguyên lý biến dòng kiểu luồn dây.*

Trong Hình 2.11, dòng điện xoay chiều sơ cấp $i_1(t)$, ký hiệu $I_P$ trên hình, chạy qua dây màu vàng luồn một lượt qua tâm lõi. Dòng điện này tạo ra từ thông biến thiên trong lõi từ. Đường đi của từ thông được thể hiện bằng các mũi tên xanh. Cuộn thứ cấp được thể hiện bằng các vòng dây màu cam quấn quanh lõi.

Từ thông biến thiên qua các vòng dây màu cam làm xuất hiện sức điện động cảm ứng trong cuộn thứ cấp:

$$
e_2(t)=-N_2\frac{d\Phi(t)}{dt}
$$

Trong đó:

- $e_2(t)$ là sức điện động cảm ứng xuất hiện ở cuộn thứ cấp (V).
- $N_2$ là số vòng dây thứ cấp.
- $\Phi(t)$ là từ thông trong lõi (Wb).
- $d\Phi(t)/dt$ là tốc độ biến thiên từ thông theo thời gian.

Dấu trừ thể hiện định luật Lenz: sức điện động cảm ứng luôn có chiều chống lại sự biến thiên từ thông gây ra nó. Công thức cho thấy từ thông thay đổi càng nhanh thì độ lớn của sức điện động cảm ứng $\lvert e_2(t)\rvert$ càng lớn. Khi cuộn thứ cấp nối kín qua ampe kế A (hình bên trái), sức điện động này tạo dòng cảm ứng $I_S$ chạy qua mạch. Đây chính là dòng thứ cấp chạy qua tải mắc vào cuộn thứ cấp.

Trong mô hình lý tưởng, độ lớn sức từ động của hai phía gần bằng nhau, $N_1I_1 \approx N_2I_2$. Với biến dòng DL-CT08CL6-1000/1 đã chọn, khi dây sơ cấp luồn qua lõi một lượt, tỷ số dòng điện danh định là 1000:1. Do đó, dòng thứ cấp danh định được tính theo:

$$
I_2=\frac{I_1}{1000}
$$

Ví dụ, dòng sơ cấp 10 A tương ứng với dòng thứ cấp danh định 10 mA.

 #### 2.2.1.3. Phương pháp chuyển đổi tín hiệu cho ADC vi điều khiển

ADC của vi điều khiển chỉ đo được điện áp dương, trong dải 0 V đến $V_{\mathrm{ref}} = 3{,}3\,\mathrm{V}$. Trong khi đó, tín hiệu ra từ biến dòng là dòng xoay chiều — nếu chuyển thành áp thì sẽ dao động cả phía dương lẫn phía âm quanh 0 V. Phần âm nằm ngoài dải đo nên ADC không đọc được. Để giải quyết, mạch thực hiện hai bước:

1. **Chuyển dòng thành áp bằng điện trở gánh ($R_L$):**
   Mắc $R_L$ ở hai đầu cuộn thứ cấp. Dòng $i_2(t)$ chạy qua tạo ra điện áp xoay chiều trên $R_L$ theo định luật Ohm:

   $$
   v_{R_L}(t) = i_2(t) \times R_L
   $$

   Lúc này tín hiệu vẫn dao động quanh 0 V (có cả phần âm), ADC chưa đọc được.

2. **Nâng toàn bộ tín hiệu lên vùng dương bằng DC Bias:**
   Mạch tạo mức điện áp nền $V_{\mathrm{BIAS}} = V_{\mathrm{ref}}/2 \approx 1{,}65\,\mathrm{V}$ rồi cộng vào tín hiệu xoay chiều. Điện áp mà ADC đọc được là:

   $$
   v_{\mathrm{ADC}}(t) = V_{\mathrm{BIAS}} + v_{R_L}(t)
   $$

Toàn bộ dạng sóng được đẩy lên cao thêm 1,65 V. Phần trước đây dao động quanh 0 V giờ dao động quanh 1,65 V — nằm giữa dải đo. Nửa chu kỳ âm (trước đây dưới 0 V) giờ thành điện áp dương, ADC đọc được cả hai nửa chu kỳ. Tín hiệu hợp lệ khi đỉnh trên ($1{,}65 + V_{\mathrm{peak}}$) không vượt 3,3 V và đỉnh dưới ($1{,}65 - V_{\mathrm{peak}}$) không xuống dưới 0 V.

Trong đó:

- $V_{\mathrm{peak}}$ là biên độ đỉnh của tín hiệu xoay chiều.

### 2.2.2. Cảm biến quang BPW 34 S

#### 2.2.2.1. Cấu tạo

Đề tài dùng photodiode silicon cấu trúc PIN **BPW 34 S-Z** của ams OSRAM để thu ánh sáng phát ra khi xảy ra hồ quang trong tủ điện. Chip được bọc trong vỏ nhựa epoxy trong suốt để ánh sáng đi tới vùng nhạy sáng. Hai chân anode (A) và cathode (K) nằm ở hai phía đối diện của vỏ và được hàn trực tiếp lên bề mặt PCB. Vùng nhạy sáng có diện tích hiệu dụng 7,02 mm². [6]

![Photodiode BPW 34 S](hinh_chuong_2/2_12_bpw34s_thuc_te.png)

*Hình 2.12. Photodiode BPW 34 S.*

Trong **photodiode silicon PIN**, chữ **PIN** chỉ ba vùng bán dẫn bên trong linh kiện:

- **P** là vùng silicon loại P, nối với anode (A).
- **I** là vùng silicon gần như không pha tạp (*intrinsic*), nằm giữa P và N.
- **N** là vùng silicon loại N, nối với cathode (K).

Trên Hình 2.13, dấu ⁺ trong **P⁺** và **N⁺** chỉ hai vùng pha tạp mạnh. Lớp **I** màu cam nằm giữa hai vùng này. Các mũi tên xanh chỉ hướng ánh sáng đi vào chip. Phần màu xanh lam có nhãn *Depletion layer* là **vùng nghèo**, nơi có rất ít electron và lỗ trống tự do.

Khi cathode (K) có điện thế cao hơn anode (A), photodiode được **phân cực ngược**. Lúc đó, vùng nghèo mở rộng vào lớp I. Khi một photon đủ năng lượng được hấp thụ trong vùng này, nó có thể giải phóng một electron khỏi liên kết và để lại một vị trí thiếu electron gọi là **lỗ trống**. Điện trường đưa electron về vùng N ở phía cathode và lỗ trống về vùng P ở phía anode.

Electron mang điện âm nên phần dòng điện quy ước do electron tạo ra ngược chiều chuyển động của nó. Lỗ trống mang điện tích dương hiệu dụng nên phần dòng điện quy ước do lỗ trống tạo ra cùng chiều chuyển động của nó. Vì vậy, cả hai đều góp vào **dòng quang điện theo chiều từ cathode (K) sang anode (A)** bên trong photodiode. Khi mạch kín, dòng quang điện là phần dòng ngược tăng thêm do ánh sáng, còn dòng nhỏ có thể tồn tại khi không có ánh sáng gọi là **dòng tối**. [5]

![Mặt cắt photodiode PIN với lớp I nằm giữa hai vùng P và N](hinh_chuong_2/2_13_photodiode_pin_hinh_4.png)

*Hình 2.13. Mặt cắt minh họa cấu tạo chung của photodiode PIN và ký hiệu mạch.*

#### 2.2.2.2. Nguyên lý quang – điện

Khi ánh sáng hồ quang chiếu vào vùng nhạy sáng của photodiode, linh kiện chuyển tín hiệu ánh sáng thành dòng quang điện $I_{\mathrm{ph}}$. Với ánh sáng có bước sóng $\lambda$ và photodiode làm việc trong vùng đáp ứng tuyến tính, độ lớn của dòng quang điện được tính theo [5]:

$$
I_{\mathrm{ph}} = S_\lambda P_{\mathrm{opt}}
$$

Trong đó:

- $P_{\mathrm{opt}}$ là công suất ánh sáng tới vùng nhạy sáng (W).
- $S_\lambda$ là độ đáp ứng quang tại bước sóng $\lambda$ (A/W), cho biết mỗi watt ánh sáng tới tạo ra bao nhiêu ampe dòng quang điện.

Ở cùng bước sóng, công suất ánh sáng tới càng lớn thì dòng quang điện càng lớn.

#### 2.2.2.3. Đặc tính kỹ thuật

Các thông số kỹ thuật cốt lõi của BPW 34 S-Z phục vụ bài toán phát hiện hồ quang được tổng hợp trong Bảng 2.3. [6]

| Đặc tính kỹ thuật                                          | Giá trị điển hình | Điều kiện thử nghiệm                                                    | Ý nghĩa                                                                                                                                                                                                        |
| ---------------------------------------------------------- | ----------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Diện tích nhạy sáng ($A$)                                  | 7,02 mm²          |                                                                         | Diện tích vùng nhạy sáng trên chip.                                                                                                                                                                            |
| Bước sóng có độ nhạy cực đại ($\lambda_{\mathrm{S\,max}}$) | 920 nm            |                                                                         | Bước sóng tại đó cảm biến có độ đáp ứng quang cao nhất.                                                                                                                                                        |
| Dải bước sóng ở mức 10% độ nhạy cực đại ($\lambda_{10\%}$) | 420–1120 nm       |                                                                         | Hai đầu dải là các bước sóng mà độ đáp ứng quang bằng khoảng 10% mức cực đại.                                                                                                                                  |
| Dòng quang ($I_P$)                                         | 80 µA             | $E_v = 1000\,\mathrm{lx}$, nguồn sáng chuẩn A, $V_R = 5\,\mathrm{V}$    | Dòng điện do ánh sáng tạo ra. Hãng chiếu nguồn sáng chuẩn A ở độ rọi 1000 lx và đặt điện áp phân cực ngược 5 V. Độ rọi cho biết lượng ánh sáng chiếu tới trên mỗi đơn vị diện tích bề mặt, tính bằng lux (lx). |
| Thời gian lên và thời gian xuống ($t_r$, $t_f$)            | 20 ns mỗi giá trị | $V_R = 5\,\mathrm{V}$, $R_L = 50\,\Omega$, $\lambda = 850\,\mathrm{nm}$ | Thời gian tín hiệu tăng và giảm khi nhận xung ánh sáng. Hãng dùng ánh sáng 850 nm, điện áp phân cực ngược 5 V và điện trở tải 50 Ω.                                                                            |
| Điện dung ($C_0$)                                          | 72 pF             | $V_R = 0\,\mathrm{V}$, $f = 1\,\mathrm{MHz}$, trong tối                 | Điện dung giữa hai chân photodiode. Hãng đo trong tối, với điện áp một chiều giữa hai chân bằng 0 V và tín hiệu đo có tần số 1 MHz.                                                                            |

*Bảng 2.3. Đặc tính kỹ thuật của photodiode BPW 34 S-Z tại nhiệt độ 25 °C. [6]*

BPW 34 S-Z được chọn làm cảm biến thu ánh sáng hồ quang dựa trên ba thông số sau:

- **Dải phổ nhạy sáng 420–1120 nm:** Hồ quang điện phát bức xạ ở cả vùng khả kiến lẫn cận hồng ngoại. [43] Dải 420–1120 nm của BPW 34 S-Z phủ được hai vùng này, đảm bảo thu được ánh sáng hồ quang và chuyển thành dòng quang điện. [6]
- **Độ đáp ứng quang 0,62 A/W tại 850 nm:** Giá trị này cho biết cứ mỗi watt công suất quang chiếu vào ở bước sóng 850 nm, photodiode tạo ra 0,62 A dòng quang. Đây là căn cứ để tính dòng tín hiệu đưa vào mạch khuếch đại phía sau. [6]
- **Thời gian đáp ứng 20 ns:** Khi nhận xung ánh sáng, photodiode có thời gian lên và xuống điển hình 20 ns trong điều kiện thử của hãng, giúp tạo tín hiệu điện nhanh ở đầu chuỗi đo. [6] Tốc độ phát hiện thực tế của toàn hệ thống còn phụ thuộc vào mạch khuếch đại, bộ lọc và khâu xử lý tín hiệu.

### 2.2.3. IC MCP6002

#### 2.2.3.1. Đặc tính kỹ thuật

**MCP6002** là IC khuếch đại thuật toán kép công suất thấp của Microchip, tích hợp hai op-amp trong cùng một vỏ 8 chân. Hai op-amp dùng chung nguồn cấp và có thể thực hiện hai chức năng riêng. IC làm việc với nguồn đơn từ 1,8 đến 6,0 V và có đầu vào, đầu ra kiểu rail-to-rail, tức là với nguồn đơn 3,3 V, đầu vào có thể nhận tín hiệu gần cả 0 V (GND) và 3,3 V. Điện áp đầu ra cũng có thể tiến gần hai mức này, với khoảng cách đến mỗi mức nguồn phụ thuộc vào tải. Trong đồ án, đặc tính này giúp MCP6002 tận dụng dải đo 0–3,3 V của ADC tốt hơn nhờ điện áp đầu ra có thể tiến gần 0 V và 3,3 V, qua đó giảm nguy cơ tín hiệu bị cắt đỉnh trước khi đến ADC. [7]

Trong mạch, MCP6002 được dùng để xử lý tín hiệu trước khi đưa vào ADC. Ở kênh quang, op-amp chuyển dòng quang điện từ BPW 34 S-Z thành điện áp. Ở kênh dòng, các op-amp đệm mức nền và điện áp đo từ biến dòng.

![MCP6002 dạng PDIP và sơ đồ chân](hinh_chuong_2/2_14_mcp6002_thuc_te.png)

*Hình 2.14. MCP6002 dạng PDIP và sơ đồ chân.*

| Đặc tính kỹ thuật                          | Giá trị hoặc đặc tính | Ý nghĩa                                                                                  |
| ------------------------------------------ | --------------------- | ---------------------------------------------------------------------------------------- |
| Số kênh khuếch đại                         | 2                     | Hai kênh có thể đảm nhiệm hai chức năng riêng trong cùng một IC.                         |
| Dải điện áp nguồn làm việc                 | 1,8–6,0 V             | Bao gồm nguồn đơn 3,3 V của mạch.                                                        |
| Dải điện áp đầu vào và đầu ra              | Rail-to-Rail          | Đầu vào và đầu ra làm việc gần hai mức nguồn. Biên độ đầu ra đạt được phụ thuộc vào tải. |
| Tích độ lợi – băng thông (GBWP)            | 1 MHz điển hình       | Thông số dùng để đánh giá băng thông khi mắc hồi tiếp.                                   |
| Tốc độ thay đổi điện áp đầu ra (Slew Rate) | 0,6 V/µs điển hình    | Cho biết tốc độ điện áp đầu ra có thể thay đổi khi tín hiệu biến thiên nhanh.            |
| Dòng tiêu thụ tĩnh                         | 100 µA/kênh điển hình | Dòng nguồn của mỗi kênh ở trạng thái tĩnh.                                               |

*Bảng 2.4. Các thông số làm việc chính của MCP6002. [7]*

MCP6002 được chọn vì có thể dùng trực tiếp nguồn 3,3 V của mạch, làm việc với mức nền 1,65 V và đưa tín hiệu điện áp quanh mức nền này đến ADC. Hai kênh trong IC của khối dòng lần lượt đệm mức nền và đệm tín hiệu đo. Băng thông và tốc độ thay đổi điện áp của toàn kênh quang còn phụ thuộc vào mạng hồi tiếp TIA và bộ lọc phía sau. [7], [9], [10]

Hai mục 2.2.3.2 và 2.2.3.3 trình bày lần lượt nguyên lý của mạch đệm điện áp và mạch TIA dùng MCP6002. Cách triển khai hai mạch này được trình bày trong phần thiết kế sơ đồ nguyên lý ở Chương 3.

#### 2.2.3.2. Mạch đệm điện áp

Mạch đệm điện áp là mạch lặp lại điện áp đầu vào ở đầu ra để giảm ảnh hưởng của tải lên nguồn tín hiệu. Đầu vào (+) của op-amp lấy rất ít dòng từ nguồn tín hiệu, còn đầu ra cấp dòng cho tải từ nguồn nuôi của op-amp. Do đó, khi tải lấy dòng, dòng này được cấp từ đầu ra op-amp, nên điện áp của nguồn tín hiệu ở đầu vào (+) ít bị sụt. 

![Sơ đồ mạch đệm điện áp dùng op-amp](hinh_chuong_2/2_15_mach_dem_dien_ap.png)

*Hình 2.15. Sơ đồ nguyên lý mạch đệm điện áp.*

Op-amp khuếch đại chênh lệch điện áp giữa đầu vào không đảo (+) và đầu vào đảo (−) để tạo ra điện áp đầu ra. Trong mô hình tuyến tính, quan hệ này được viết như sau:

$$
V_{\mathrm{out}} = A_{\mathrm{OL}}(V_+ - V_-)
$$

Trong đó:

- $V_{\mathrm{out}}$ là điện áp đầu ra (V).
- $V_+$ và $V_-$ lần lượt là điện áp ở đầu vào không đảo (+) và đầu vào đảo (−) (V).
- $A_{\mathrm{OL}}$ là hệ số khuếch đại vòng hở của op-amp (V/V). Hệ số này thường rất lớn. Ở DC, hệ số khuếch đại vòng hở của MCP6002 khoảng $4\times10^5$ V/V. [7]

Trong Hình 2.15, tín hiệu $V_{\mathrm{in}}$ được đưa vào chân (+), nên $V_+ = V_{\mathrm{in}}$. Do chân (−) nối trực tiếp với đầu ra để tạo hồi tiếp âm, hai điểm này cùng một nút mạch nên $V_- = V_{\mathrm{out}}$. [7], [8]

Thay $V_+ = V_{\mathrm{in}}$ và $V_- = V_{\mathrm{out}}$ vào mô hình tuyến tính của op-amp:

$$
V_{\mathrm{out}} = A_{\mathrm{OL}}(V_{\mathrm{in}} - V_{\mathrm{out}})
\quad\Rightarrow\quad
V_{\mathrm{out}} = \frac{A_{\mathrm{OL}}}{1 + A_{\mathrm{OL}}}V_{\mathrm{in}}
$$

Vì $A_{\mathrm{OL}}$ rất lớn nên hệ số $\frac{A_{\mathrm{OL}}}{1 + A_{\mathrm{OL}}}$ gần bằng 1. Do đó, $V_{\mathrm{out}} \approx V_{\mathrm{in}}$ trong vùng làm việc tuyến tính và $V_{\mathrm{out}} = V_{\mathrm{in}}$ trong mô hình op-amp lý tưởng.

#### 2.2.3.3. Mạng hồi tiếp TIA

![Mạch TIA với điện trở và tụ hồi tiếp mắc song song](hinh_chuong_2/2_16_tia_hoi_tiep_rc.png)

*Hình 2.16. Sơ đồ nguyên lý mạch TIA với mạng hồi tiếp điện trở–tụ điện.*

**Mạng hồi tiếp TIA** (thường là một điện trở hoặc mạng linh kiện hồi tiếp trong **Bộ khuếch đại chuyển đổi trở kháng** - *Transimpedance Amplifier - TIA*) là phần mạch nối từ đầu ra trở về đầu vào của bộ khuếch đại nhằm thực hiện chức năng chuyển đổi dòng điện đầu vào (thường từ cảm biến quang, photodiode) thành tín hiệu điện áp ở đầu ra.

Trong Hình 2.16, đầu vào (+) nối GND nên hồi tiếp âm giữ nút đảo (−) gần 0 V khi op-amp làm việc trong vùng tuyến tính. Do đầu vào op-amp có trở kháng cao, ở tần số thấp dòng $I_s$ chủ yếu đi từ nút đảo qua điện trở hồi tiếp $R_{\mathrm{f}}$ về đầu ra. Theo định luật Ohm, $V_- - V_{\mathrm{out}} \approx I_sR_{\mathrm{f}}$. Vì $V_- \approx 0$, ta có $V_{\mathrm{out}} \approx -I_sR_{\mathrm{f}}$. Với chiều dòng trên hình, $I_s$ càng tăng thì điện áp đầu ra càng giảm. [8], [9]

Dòng đi qua điện trở hay tụ phụ thuộc vào dung kháng của tụ hồi tiếp:

$$
X_{C_{\mathrm{f}}} = \frac{1}{2\pi f C_{\mathrm{f}}}
$$

Trong đó:

- $X_{C_{\mathrm{f}}}$ là dung kháng của tụ hồi tiếp (Ω).
- $f$ là tần số tín hiệu (Hz).
- $C_{\mathrm{f}}$ là điện dung của tụ hồi tiếp (F).

- **Ở tần số thấp:** Dung kháng của tụ lớn hơn nhiều so với $R_{\mathrm{f}}$, nên dòng chủ yếu đi qua điện trở. Điện trở quyết định mức điện áp đầu ra thay đổi khi dòng vào thay đổi.
- **Ở tần số cao:** Dung kháng của tụ giảm. Khi dung kháng nhỏ hơn nhiều so với $R_{\mathrm{f}}$, dòng chủ yếu đi qua tụ. Trở kháng của cả nhánh hồi tiếp giảm, nên với cùng biên độ dòng vào, op-amp chỉ cần thay đổi điện áp đầu ra ít hơn để tạo đủ dòng hồi tiếp.

Nhánh hồi tiếp RC tạo **đáp ứng thông thấp cho quá trình chuyển dòng thành điện áp của TIA**. Với cùng biên độ dòng vào, dòng biến thiên nhanh tạo ra biên độ điện áp đầu ra nhỏ hơn dòng biến thiên chậm. 
Tóm lại, điện trở hồi tiếp xác định mức chuyển đổi từ dòng vào thành điện áp đầu ra ở tần số thấp. Còn tụ hồi tiếp giúp ổn định mạch và hạn chế dao động ở tần số cao.

### 2.2.4. Vi điều khiển STM32F103C8T6

**STM32F103C8T6** là vi điều khiển của STMicroelectronics, dùng lõi xử lý Arm Cortex-M3 32 bit (vỏ LQFP-48), đảm nhiệm vai trò **node** trong đồ án. Vi điều khiển thu nhận đồng thời điện áp từ kênh đo dòng và kênh đo quang, xử lý các mẫu đo theo thời gian thực rồi gửi kết quả về teway quGaa giao tiếp nối tiếp. [11]

![Vi điều khiển STM32F103C8T6 dạng LQFP-48|700](hinh_chuong_2/2_17_stm32f103c8t6_thuc_te.png)

*Hình 2.17. STM32F103C8T6 dạng LQFP-48.*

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

*Bảng 2.5. Tóm tắt thông số kỹ thuật của vi điều khiển STM32F103C8T6. [11]*

**Cơ chế lấy mẫu Timer–ADC–DMA:** Trong node, ba ngoại vi này phối hợp thu nhận mẫu tự động để giảm tải CPU và giữ chu kỳ lấy mẫu đồng đều: [11], [12]

- **Timer:** Phát xung kích theo chu kỳ cố định để bắt đầu mỗi lần chuyển đổi ADC. [12]
- **ADC (12 bit):** Số hóa điện áp đo thành 4096 mức; bước lượng tử lý tưởng là $q = \frac{V_{\mathrm{ref}}}{2^{12}}$. Với điện áp tham chiếu $V_{\mathrm{DDA}} = 3{,}3\text{ V}$, độ phân giải đạt $q \approx 0{,}806\text{ mV/mức}$. [11], [12]
- **DMA:** Tự động chuyển kết quả từ thanh ghi ADC vào bộ đệm SRAM để CPU xử lý theo khối (tính RMS dòng điện và theo dõi xung quang). [12]

### 2.2.5. Truyền thông RS-485

RS-485 là chuẩn truyền thông nối tiếp dùng tín hiệu vi sai trên hai dây A và B, trong đó dữ liệu được biểu diễn bằng hiệu điện áp $V_A - V_B$. Nhờ truyền trên cặp dây, nhiễu điện từ tác động gần như như nhau lên cả hai dây nên bị triệt tiêu khi lấy hiệu, giúp truyền ổn định ở khoảng cách xa và trong môi trường nhiều nhiễu. [13], [14]

#### 2.2.5.1. IC MAX3485

MAX3485 là IC thu phát RS-485 bán song công (dùng chung cặp dây A/B, luân phiên phát và nhận) hoạt động ở nguồn 3,3 V. IC chuyển đổi hai chiều giữa tín hiệu UART của vi điều khiển và tín hiệu vi sai trên đường truyền A/B. [13]

![IC thu phát MAX3485ESA](hinh_chuong_2/2_18_max3485esa_sop8.png)

*Hình 2.18. IC MAX3485ESA dạng SOIC-8.*

**Ngưỡng phân biệt bit:** Khi /RE ở mức 0, bộ thu được bật. Bit đưa ra chân RO được xác định từ hiệu điện áp $V_{\mathrm{AB}} = V_{\mathrm{A}} - V_{\mathrm{B}}$. [13]

- **Bit 1:** $V_{\mathrm{AB}} \ge +0{,}2\,\mathrm{V}$ (dây A cao hơn dây B ít nhất 0,2 V).
- **Bit 0:** $V_{\mathrm{AB}} \le -0{,}2\,\mathrm{V}$ (dây B cao hơn dây A ít nhất 0,2 V).
- **Vùng bất định:** Khi $-0{,}2\,\mathrm{V} < V_{\mathrm{AB}} < +0{,}2\,\mathrm{V}$, mức logic đầu ra không được bảo đảm.

**Điều khiển thu phát:** Nối chung DE và /RE để vi điều khiển chỉ cần một chân điều khiển khi chuyển giữa hai chế độ phát và nhận trên cùng cặp dây A/B. [13]

- **Mức 0 – Nhận:** DE ở mức 0 nên bộ phát nhả đường dây A/B để thiết bị bên kia phát. /RE ở mức 0 nên bộ thu đọc tín hiệu A/B và đưa dữ liệu ra RO.
- **Mức 1 – Phát:** DE ở mức 1 nên bộ phát đưa dữ liệu từ DI lên A/B. /RE ở mức 1 nên bộ thu tắt, tránh nhận lại dữ liệu do chính IC đang phát.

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

*Bảng 2.6. Chức năng các chân của IC thu phát MAX3485. [13]*

#### 2.2.5.2. Module MAX3485

Module MAX3485 là bo chuyển đổi UART–RS-485 dùng để kết nối cổng UART của vi điều khiển với cặp dây A/B. Ký hiệu RXD/TXD trên bo đặt theo chiều dữ liệu của module và đã được đối chiếu thông mạch với các chân IC theo datasheet (Bảng 2.7). [13]

![Hai mặt của module MAX3485](hinh_chuong_2/2_19_module_max3485_rs485_v205_mat_ic_tren.png)

*Hình 2.19. Hai mặt của module MAX3485.*

| Chân module | Chân tương ứng trên IC MAX3485 | Chức năng                              |
| ----------- | ------------------------------ | -------------------------------------------------- |
| EN          | /RE (2) và DE (3) nối chung    | Mức 1 chọn phát, mức 0 chọn nhận.          |
| VCC         | VCC (8)                        | Nhận nguồn 3,3 V.                                  |
| RXD         | DI (4)                         | Nhận dữ liệu từ chân TX của vi điều khiển để phát lên A/B. |
| TXD         | RO (1)                         | Đưa dữ liệu nhận từ A/B về chân RX của vi điều khiển.      |
| GND         | GND (5)                        | Nối với GND của mạch.                              |
| A           | A (6)                          | Nối với dây A của đường truyền RS-485.             |
| B           | B (7)                          | Nối với dây B của đường truyền RS-485.             |

*Bảng 2.7. Đối chiếu chân module MAX3485 với chân IC và chức năng.*

### 2.2.6. ESP32 DevKit V1

ESP32 DevKit V1 là bo phát triển sử dụng vi điều khiển ESP32, đảm nhiệm vai trò **bên nhận (Gateway)** trong đồ án. Vi điều khiển ESP32 dùng lõi xử lý Xtensa LX6 32 bit. [15] Bo nhận bản tin từ node qua cổng UART nối với module MAX3485, xử lý và đẩy dữ liệu lên máy tính giám sát qua cổng USB–UART tích hợp. [15], [24]

![Bo ESP32 DevKit V1 dùng cổng USB Type-C](hinh_chuong_2/2_20_esp32_devkit_v1_thuc_te.png)

*Hình 2.20. ESP32 DevKit V1 với cổng USB Type-C.*

| Đặc tính kỹ thuật | Giá trị / Đặc tính | Vai trò tại bên nhận (Gateway) |
| --- | --- | --- |
| Vi điều khiển & xung nhịp | Xtensa 32-bit LX6, tối đa 240 MHz | Xử lý nhanh bản tin nhận về và điều khiển luồng truyền. |
| Bộ nhớ | 520 KB SRAM, 4 MB Flash | Đệm gói tin UART và lưu chương trình, cấu hình. |
| Điện áp logic GPIO | 3,3 V | Tương thích trực tiếp với module MAX3485, không cần mạch chuyển mức. |
| Giao tiếp nối tiếp | Nhiều bộ UART phần cứng | Tách riêng UART giao tiếp RS-485 với cổng USB–UART lên máy tính. |
| Cổng USB–UART tích hợp | USB Type-C | Cấp nguồn cho bo và truyền dữ liệu trực tiếp lên máy tính giám sát. |
| Kết nối không dây | Wi-Fi 802.11 b/g/n, Bluetooth | Sẵn sàng mở rộng gửi cảnh báo hoặc giám sát từ xa. |

*Bảng 2.8. Tóm tắt thông số kỹ thuật của ESP32 DevKit V1 và vai trò tại bên nhận. [15], [24]*

**Cơ chế xử lý tại Gateway:** ESP32 DevKit V1 dùng một bộ UART phần cứng để nhận gói tin từ module MAX3485 (đồng thời điều khiển chân chọn chiều thu/phát), kiểm tra tính toàn vẹn dữ liệu trong bộ đệm SRAM rồi chuyển tiếp qua cổng USB–UART lên máy tính giám sát. Nhờ tách riêng hai giao diện nối tiếp và có sẵn kết nối không dây, hệ thống vừa đảm bảo truyền nhận ổn định tại chỗ vừa sẵn sàng mở rộng giám sát từ xa. [15], [24]

### 2.2.7. IC ổn áp LD1117S33TR

![IC ổn áp LD1117S33TR dạng SOT-223](hinh_chuong_2/2_21_ld1117s33tr.png)
*Hình 2.21. IC ổn áp LD1117S33TR.*

LD1117S33TR là IC ổn áp tuyến tính sụt áp thấp (LDO) của STMicroelectronics. Với đầu vào 5 V, IC hạ điện áp xuống 3,3 V và giữ đầu ra ổn định khi dòng tải thay đổi.

| Thông số                                    | Giá trị                                         | Ý nghĩa áp dụng trong đồ án                                                                                                                                                    |
| ------------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Điện áp ra ($V_{\mathrm{OUT}}$)             | 3,3 V ($\pm 1\%$ ở $25^\circ\text{C}$)          | Cấp nguồn chuẩn 3,3 V cho vi điều khiển và cảm biến.                                                                                                                           |
| Điện áp sụt áp ($V_{\mathrm{DROP}}$)        | 1,1 V điển hình (tối đa 1,2 V @ 800 mA)         | Theo điều kiện trong bảng, IC cần điện áp đầu vào tối thiểu khoảng 4,5 V để giữ đầu ra ở 3,3 V. Nếu điện áp đầu vào thấp hơn mức này, IC có thể không giữ được đầu ra ở 3,3 V. |
| Điện áp vào tối đa ($V_{\mathrm{IN\_MAX}}$) | 15 V                                            | Giới hạn an toàn ngõ vào.                                                                                                                                                      |
| Dòng ra tối đa ($I_{\mathrm{OUT}}$)         | 800 mA                                          | Dòng điện tối đa IC có thể cấp cho tải. Dòng sử dụng thực tế phụ thuộc vào khả năng tản nhiệt.                                                                                 |
| Bảo vệ tích hợp                             | Quá dòng & quá nhiệt ($\sim 150^\circ\text{C}$) | Tự ngắt khi sự cố quá tải hoặc quá nhiệt.                                                                                                                                      |

*Bảng 2.9. Thông số kỹ thuật của IC ổn áp LD1117S33TR.*


Công suất tỏa nhiệt trên IC ổn áp được ước tính theo công thức:

$$P_{\mathrm{tỏa\ nhiệt}} \approx (V_{\mathrm{in}} - V_{\mathrm{out}})I_{\mathrm{tải}}$$

Trong đó:

- $P_{\mathrm{tỏa\ nhiệt}}$ là công suất tỏa nhiệt trên IC (W).
- $V_{\mathrm{in}}$ là điện áp đầu vào của IC (V).
- $V_{\mathrm{out}}$ là điện áp đầu ra của IC (V).
- $I_{\mathrm{tải}}$ là dòng điện IC cấp cho tải (A).

**Giới hạn công suất tỏa nhiệt.** Theo datasheet của STMicroelectronics, nhiệt độ mối nối bên trong chip LD1117S33TR khi hoạt động không được vượt quá 125 °C. Từ giới hạn nhiệt độ này, có thể ước tính công suất tỏa nhiệt tối đa theo công thức:

$$P_{\max} \approx \frac{T_{\mathrm{J,max}}-T_{\mathrm{A}}}{R_{\theta\mathrm{JA}}}$$

Trong đó:

- $P_{\max}$ là công suất tỏa nhiệt tối đa theo điều kiện tản nhiệt đang xét (W).
- $T_{\mathrm{J,max}}$ là nhiệt độ tối đa cho phép bên trong chip khi hoạt động (°C).
- $T_{\mathrm{A}}$ là nhiệt độ môi trường quanh IC (°C).
- $R_{\theta\mathrm{JA}}$ là điện trở nhiệt từ mối nối ra môi trường (°C/W).

Ví dụ, với môi trường 25 °C và điện trở nhiệt tham khảo 110 °C/W của vỏ SOT-223, IC có thể tỏa khoảng $(125-25)/110 \approx 0{,}91\,\mathrm{W}$ trước khi nhiệt độ bên trong đạt 125 °C. Môi trường càng nóng hoặc PCB tản nhiệt càng kém thì mức công suất cho phép càng thấp.

Theo datasheet của STMicroelectronics, cần mắc tụ tối thiểu 10 µF giữa chân $V_{\mathrm{OUT}}$ và GND. Tụ nạp hoặc xả khi dòng tải thay đổi đột ngột, giúp điện áp đầu ra ít dao động trong lúc IC điều chỉnh. 

![Mạch ứng dụng LD1117](hinh_chuong_2/2_22_mach_ung_dung_ld1117.png)

*Hình 2.22. Mạch ứng dụng LD1117 phiên bản điện áp đầu ra cố định.*

### 2.2.8. Linh kiện phụ trợ

#### 2.2.8.1. Điện trở

Điện trở là linh kiện thụ động tạo ra điện áp trên hai đầu khi có dòng điện chạy qua, theo định luật Ohm. Trong đồ án, điện trở đảm nhiệm các chức năng sau:

- **Chuyển dòng thành điện áp:** Điện trở gánh biến dòng thứ cấp của biến dòng thành điện áp đo. Điện trở hồi tiếp của mạch TIA xác định điện áp đầu ra thay đổi bao nhiêu khi dòng quang điện thay đổi.
- **Tạo mức điện áp nền:** Hai điện trở mắc thành cầu chia áp để dịch tín hiệu xoay chiều vào dải đo của ADC.
- **Lọc tín hiệu:** Điện trở kết hợp với tụ điện thành mạch lọc RC để giảm nhiễu cao tần trước khi tín hiệu đến ADC.
- **Đặt mức logic mặc định:** Điện trở kéo xuống giữ các chân cấu hình và điều khiển ở mức logic thấp khi chưa có tín hiệu điều khiển.
- **Ổn định đường truyền RS-485:** Các điện trở phân cực tạo mức chờ trên hai dây A/B khi không có bộ phát hoạt động. Điện trở kết thúc giúp giảm phản xạ tín hiệu. [17], [36]

![Điện trở](hinh_chuong_2/2_23_dien_tro.png)

*Hình 2.23. Điện trở SMD*

#### 2.2.8.2. Tụ điện

Tụ điện là linh kiện thụ động tích trữ năng lượng dưới dạng điện trường; dung kháng giảm khi tần số tăng nên tụ thường dùng để lọc nhiễu cao tần, ổn định nguồn và kết hợp với điện trở tạo mạch lọc RC. 

Trong đồ án, **tụ gốm nhiều lớp (MLCC)** dùng để lọc nhiễu nguồn, tạo mạch lọc RC cho tín hiệu đo và làm tụ tải cho thạch anh. **Tụ tantalum** giúp ổn định điện áp ở đầu vào và đầu ra của IC ổn áp LDO. [19], [20], [26]

![Các loại tụ điện SMD](hinh_chuong_2/2_24_tu_dien_smd.png)

*Hình 2.24. Một số dạng tụ điện dán (SMD) và ký hiệu trên sơ đồ.*

Từ trái sang phải trong Hình 2.24:

- **Tụ gốm MLCC:** Gồm nhiều lớp gốm cách điện xen kẽ các điện cực kim loại. Tụ nhỏ, không phân cực và lọc nhiễu cao tần tốt. Một số loại giảm điện dung khi đặt điện áp một chiều. Ký hiệu trong hình gồm hai bản thẳng song song.
- **Tụ điện phân nhôm:** Gồm lá nhôm, lớp oxit cách điện và chất điện phân. Tụ có điện dung lớn, thường dùng để lọc gợn nguồn. Tụ có phân cực và tuổi thọ giảm khi làm việc ở nhiệt độ cao. Trong hình, bản thẳng là cực dương và bản cong là cực âm.
- **Tụ tantalum:** Dùng tantalum làm cực dương và lớp oxit tantalum làm chất cách điện. Tụ có điện dung lớn so với kích thước, phù hợp để ổn định nguồn. Tụ nhạy với điện áp ngược nên cần lắp đúng cực. Trên linh kiện vỏ vàng, vạch màu đánh dấu cực dương.
- **Tụ phân cực vỏ xám:** Dấu $+$ trên ký hiệu chỉ cực dương. Cấu tạo, công dụng và ưu nhược điểm cụ thể cần xác định theo mã linh kiện.

#### 2.2.8.3. Thạch anh YXC YSX531SL 8MHz

Thạch anh YXC YSX531SL 8 MHz là linh kiện cộng hưởng thụ động. Tinh thể thạch anh cộng hưởng ở tần số xác định nhờ hiệu ứng áp điện. Khi kết hợp với mạch dao động trong vi điều khiển và hai tụ tải, linh kiện giúp duy trì xung nhịp ổn định. [11], [12]

Đồ án chọn thạch anh này vì:

- **Phù hợp với STM32F103C8T6:** Tần số 8 MHz nằm trong dải dao động thạch anh ngoài của STM32F103C8T6. Bộ nhân tần PLL có thể nhân 8 MHz lên 72 MHz để làm xung nhịp hệ thống. [11], [12]
- **Giúp giữ chu kỳ lấy mẫu ổn định:** Xung nhịp hệ thống là cơ sở để định thời bộ Timer. Xung nhịp ổn định giúp Timer kích ADC đều đặn theo chu kỳ đã đặt. [11], [12]
- **Phù hợp để gắn trên PCB:** Vỏ dán SMD 5,0 × 3,2 mm có kích thước gọn và hàn trực tiếp lên bề mặt bo.

![Thạch anh YXC YSX531SL](hinh_chuong_2/2_25_thach_anh_ysx531sl.png)

*Hình 2.25. Thạch anh thụ động YXC YSX531SL 8 MHz.*

#### 2.2.8.4. Nút nhấn 2 chân 3 × 6 × 2,5 mm

Nút nhấn là công tắc cơ khí thường hở, chỉ đóng tiếp điểm khi có lực nhấn. Trong đồ án, nút nhấn 2 chân kích thước nhỏ gọn **3 × 6 × 2,5 mm** được dùng cho mạch **Reset** của STM32F103C8T6 (kéo chân NRST xuống mức thấp để khởi động lại vi điều khiển khi cần), đồng thời có thể mở rộng làm nút thao tác người dùng hoặc kích hoạt chế độ kiểm thử. [2], [34]

![Nút nhấn hai chân](hinh_chuong_2/2_26_nut_nhan.png)

*Hình 2.26. Nút nhấn 2 chân 3 × 6 × 2,5 mm.*

#### 2.2.8.5. Adapter 5 V DC, 2 A

Adapter AC–DC là bộ nguồn chuyển điện xoay chiều thành điện một chiều. Đồ án dùng adapter 5 V DC, 2 A để cấp nguồn cho PCB Node qua jack DC 5,5 × 2,1 mm.

![Adapter 5 V DC, 2 A](hinh_chuong_2/2_27_adapter_5v_2a.png)

*Hình 2.27. Adapter 5 V DC, 2 A.*

#### 2.2.8.6. Jack DC cái 5,5 × 2,1 mm

Jack DC cái là đầu nối tiếp nhận phích nguồn DC. Kích thước 5,5 × 2,1 mm tương ứng với đường kính ngoài và đường kính lỗ tâm của phích tương thích.

- **PCB Node** dùng jack DC cái ba chân hàn trực tiếp lên bo để nhận nguồn 5 V DC từ adapter.
- **Bộ tải thử** dùng jack DC cái có cầu đấu Domino hai cực để nối đầu ra 12 V AC của biến áp với dây mạch tải.

![Jack DC cái ba chân gắn PCB](hinh_chuong_2/2_28_jack_dc_55x21.png)

*Hình 2.28. Jack DC cái ba chân dùng trên PCB Node.*

![Jack DC cái có đầu nối Domino hai cực](hinh_chuong_2/2_29_jack_dc_domino.png)

*Hình 2.29. Jack DC cái có cầu đấu Domino dùng cho bộ tải thử.*

#### 2.2.8.7. Header

Header là đầu nối dạng hàng chân tiêu chuẩn (2,54 mm) dùng để kết nối bo mạch với cáp hoặc thiết bị ngoại vi bên ngoài. Trong đồ án, header được dùng làm **cổng nạp và gỡ lỗi SWD** (đưa các chân SWDIO, SWCLK, GND, 3V3 ra ngoài để kết nối với mạch nạp ST-Link V2) và dự phòng mở rộng giao tiếp khi thử nghiệm. [35]

![Header SWD](hinh_chuong_2/2_30_header_swd.png)

*Hình 2.30. Đầu nối hàng chân header 2,54 mm.*

#### 2.2.8.8. Cầu đấu

Cầu đấu (terminal block) là đầu nối kẹp vít giúp cố định dây dẫn chắc chắn và dễ tháo lắp trên bo mạch. Đồ án sử dụng dòng **cầu đấu KF128**, gồm **loại 2 cực** để đấu hai dây thứ cấp của biến dòng CT và **loại 3 cực** để đấu các dây A, B, GND của đường truyền RS-485. [33]

![Cầu đấu KF128](hinh_chuong_2/2_31_cau_dau_kf128.png)

*Hình 2.31. Cầu đấu dây KF128 (terminal block).*

#### 2.2.8.9. ST-Link V2

ST-Link V2 (ST-LINK/V2) là thiết bị nạp chương trình và gỡ lỗi cho các vi điều khiển STM32. Thiết bị kết nối với máy tính qua USB và giao tiếp với STM32F103C8T6 qua SWD (Serial Wire Debug). SWD dùng hai đường tín hiệu chính là SWDIO để trao đổi dữ liệu hai chiều và SWCLK để đồng bộ quá trình truyền.

Khi nạp, ST-Link V2 chuyển chương trình từ máy tính vào bộ nhớ Flash của vi điều khiển. Khi gỡ lỗi, thiết bị cho phép dừng chương trình tại điểm đặt trước, chạy từng bước và kiểm tra giá trị thanh ghi hoặc bộ nhớ.
![Thiết bị nạp và gỡ lỗi ST-Link V2](hinh_chuong_2/2_32_st_link_v2.png)

*Hình 2.32. Thiết bị nạp và gỡ lỗi ST-Link V2.*

#### 2.2.8.10. Bộ chuyển đổi USB–RS-485 CH340

Bộ chuyển đổi USB–RS-485 cho phép máy tính gửi và nhận dữ liệu trên đường RS-485. CH340 chuyển đổi giữa USB và UART, còn mạch thu phát RS-485 chuyển đổi giữa UART và tín hiệu vi sai trên cặp dây A/B.

Đồ án dùng bộ chuyển đổi này để nối laptop trực tiếp với cổng RS-485 của Node khi kiểm tra truyền thông.

![Bộ chuyển đổi USB–RS-485 CH340](hinh_chuong_2/2_33_usb_rs485_ch340.png)

*Hình 2.33. Bộ chuyển đổi USB–RS-485 CH340.*

#### 2.2.8.11. Adapter AC–AC Jameco ReliaPro 12VAC15A

Adapter AC–AC là bộ nguồn dùng biến áp để hạ điện áp xoay chiều. Đồ án dùng adapter Jameco ReliaPro 12VAC15A để cấp nguồn cho bộ tải thử biến dòng CT. Đầu ra danh định ghi trên nhãn là 12 V AC, 1,5 A.

![Adapter AC–AC Jameco ReliaPro 12VAC15A](hinh_chuong_2/2_34_jameco_12vac.png)

*Hình 2.34. Adapter AC–AC Jameco ReliaPro 12VAC15A.*

#### 2.2.8.12. Điện trở sứ 50 Ω, 25 W

Điện trở sứ công suất chuyển điện năng thành nhiệt khi có dòng chạy qua. Đồ án dùng điện trở sứ 50 Ω, 25 W cho các nhánh tải để tạo các mức dòng AC khi kiểm thử biến dòng CT.

![Điện trở sứ 50 Ω, 25 W](hinh_chuong_2/2_35_dien_tro_su_50ohm.png)

*Hình 2.35. Điện trở sứ 50 Ω, 25 W.*

#### 2.2.8.13. Dây điện bọc silicone

Dây điện bọc silicone có lớp cách điện mềm, phù hợp khi cần đi dây gần nguồn nhiệt. AWG là thang cỡ dây dẫn. Số AWG càng nhỏ thì tiết diện lõi dẫn càng lớn.

Đồ án dùng dây silicone 20 AWG để nối các nhánh điện trở trong bộ tải thử 12 V AC.

![Dây điện bọc silicone](hinh_chuong_2/2_36_day_silicone_awg.png)

*Hình 2.36. Dây điện bọc silicone.*

### 2.2.9. Công cụ thiết kế phần cứng

Đồ án sử dụng **Altium Designer** để thiết kế sơ đồ nguyên lý (Schematic), bố trí linh kiện, đi dây mạch in hai lớp (PCB Layout), kiểm tra quy tắc thiết kế (DRC) và xuất bộ tệp gia công Gerber/NC Drill.

Altium Designer là phần mềm thiết kế mạch điện tử do Altium Limited phát triển. Công ty này do Nick Martin thành lập năm 1985 tại Hobart, Australia. Sản phẩm ban đầu của công ty là Protel PCB, một công cụ thiết kế mạch in và là tiền thân của Altium Designer. [45]

![Biểu trưng Altium Designer](hinh_chuong_2/2_37_altium-designer-21.png)

*Hình 2.37. Biểu trưng Altium Designer.*

Phần mềm tích hợp vẽ sơ đồ nguyên lý, quản lý thư viện linh kiện, bố trí và đi dây PCB, kiểm tra luật thiết kế và xuất dữ liệu gia công. Mục 3.4 trình bày quá trình thiết kế PCB Node hai lớp trên Altium Designer **21.3.2**, từ sơ đồ nguyên lý đến bộ tệp Gerber và NC Drill. [46]

Altium Designer được sử dụng rộng rãi trong thiết kế điện tử. Báo cáo của Altium cho kỳ kết thúc ngày 31/12/2023 ghi nhận hơn 100.000 người dùng Altium Designer. [47] Diễn đàn chính thức [Altium Forums](https://forum.live.altium.com/) là nơi người dùng trao đổi về thư viện linh kiện, đi dây và xử lý lỗi thiết kế. [48]

### 2.2.10. Kết luận chương 2

Qua quá trình tìm hiểu cơ sở lý thuyết, linh kiện phần cứng và công cụ thiết kế trong Chương 2, có thể kết luận các thiết bị và công cụ đã lựa chọn là **phù hợp** để triển khai đồ án:

- **Khối đo và xử lý tại Node:** Biến dòng DL-CT08CL6, photodiode BPW 34 S và op-amp MCP6002 đáp ứng việc chuyển đổi tín hiệu dòng–quang về dải 0–3,3 V cho ADC 12 bit của STM32F103C8T6 (72 MHz, hỗ trợ Timer–ADC–DMA).
- **Khối nguồn, truyền thông và Gateway:** IC ổn áp LD1117S33TR cấp nguồn 3,3 V đồng bộ cho toàn mạch; cặp MAX3485 và ESP32 DevKit V1 đáp ứng truyền thông RS-485 chống nhiễu và chuyển tiếp dữ liệu lên máy tính qua USB.
- **Công cụ thiết kế:** Altium Designer đáp ứng đầy đủ từ vẽ sơ đồ nguyên lý, thiết kế PCB 2 lớp đến xuất tệp gia công Gerber.

Đây là cơ sở trực tiếp để thực hiện tính toán chi tiết, thiết kế mạch nguyên lý và bố trí PCB trong Chương 3.


---

# CHƯƠNG 3: THIẾT KẾ PHẦN CỨNG

## 3.1. Yêu cầu và sơ đồ khối phần cứng

### 3.1.1. Yêu cầu thiết kế và kế hoạch đánh giá

Bảng 3.1 trình bày yêu cầu thiết kế của từng khối trên Node và phép đo tương ứng để kiểm tra các yêu cầu đó.

| Khối chức năng    | Đầu vào                                | Đầu ra                                               | Chức năng và yêu cầu thiết kế                                                                                 | Phương thức đo kiểm                                                                                                                                                                                   | Mục đích                                                                                                        |
| ----------------- | -------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Khối nguồn        | 5 V DC từ adapter                      | 3,3 V DC ±1%                                         | Hạ áp và lọc nguồn cho Node.                                                                                  | Dùng VOM đo điện áp đầu ra khối nguồn khi không tải và có tải; dùng máy hiện sóng đo độ gợn nguồn.                                                                                                    | Xác nhận nguồn 3,3 V ổn định và ít nhiễu để cấp cho vi điều khiển, cảm biến.                                    |
| Khối dòng         | Dòng sơ cấp qua CT                     | Điện áp kênh dòng dao động quanh 1,65 V, đưa vào ADC | CT có tỷ số 1000:1. Điện trở gánh chuyển dòng thứ cấp thành điện áp. Mạch dịch mức và lọc tín hiệu trước ADC. | Cấp dòng tải mẫu qua biến dòng; dùng máy hiện sóng đo điện áp trên điện trở gánh và tại đầu ra khối đo dòng.                                                                                          | Kiểm tra tỷ lệ chuyển dòng–áp, mức nền 1,65 V và dạng sóng không bị cắt đỉnh.                                   |
| Khối quang        | Xung ánh sáng chiếu vào cảm biến quang | Điện áp kênh quang sau lọc (1,65–3,3 V), đưa vào ADC | Chuyển dòng quang thành điện áp và lọc tín hiệu để phát hiện xung sáng hồ quang.                              | Chiếu xung sáng mẫu vào cảm biến quang; dùng máy hiện sóng đo điện áp trước và sau mạch lọc.                                                                                                          | Xác nhận mạch phản ứng nhanh với xung sáng và tự trở về mức nền khi tắt sáng.                                   |
| Khối MCU          | Điện áp kênh dòng và kênh quang        | Dữ liệu số qua USART                                 | Lấy mẫu ADC 12 bit, xử lý và đóng gói dữ liệu.                                                                | Dùng VOM đo điện áp tại hai chân đầu vào ADC rồi so sánh với mã số đọc được qua mạch nạp gỡ lỗi ST-Link (ví dụ 1,65 V tương ứng mã ADC khoảng 2048); kiểm tra giá trị dòng, quang trong bản tin UART. | Kiểm tra độ chính xác số hóa ADC và việc đóng gói đúng giá trị dòng, quang.                                     |
| Khối truyền thông | UART 3,3 V từ STM32F103C8T6                    | Tín hiệu vi sai A/B                                  | Truyền nhận bán song công qua RS-485 với Gateway ESP32 DevKit V1.                                                       | Đặt cả Node và Gateway ở chế độ nhận (ngừng phát), dùng VOM thang DC đo áp chờ giữa hai dây RS-485 ($\ge +0{,}2\text{ V}$); gửi gói tin mẫu từ Node qua Gateway lên máy tính.                         | Giữ đường truyền ở mức logic 1 ổn định khi rảnh (tránh nhiễu sinh dữ liệu rác) và xác nhận truyền đúng bản tin. |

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

  > Xem thêm ở [Phụ lục — Bộ lọc thông thấp](../Phu_luc/Bo_loc_thong_thap.md).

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

## Tài liệu tham khảo


### Tài liệu tham khảo Chương 2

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


### Tài liệu tham khảo Chương 3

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
