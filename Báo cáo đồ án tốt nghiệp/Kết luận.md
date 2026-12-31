# 1. Đánh giá hệ thống

**Đánh giá theo kết quả kiểm thử:**

- **Phần cứng và truyền thông:** Nguồn 3,3 V (đo 3,28 V), mức nền 1,64 V và chênh áp A–B khi bus RS-485 rảnh (0,37 V, ≥ +0,2 V) đều đạt yêu cầu. Hai kênh PA0, PA1 phản hồi đúng khi thử tải và chớp sáng; Gateway đã chuyển bản tin về laptop để ghi CSV.
- **Kênh dòng:** Với hệ số hiệu chỉnh chung $K_I = 0{,}963$, sai số dòng RMS so với dòng tham chiếu lần lượt là +8,0% (1 tải), −1,1% (2 tải) và −5,8% (3 tải); ngưỡng 0,576 A tách rõ nhóm 1–2 tải với nhóm 3 tải.
- **Kênh quang:** Với mức nền PA1 là 1661 mV và khoảng cách cố định 10 cm, độ tăng khi tắt chớp tối đa là 4 mV và khi có chớp đạt 454–1346 mV. Ngưỡng 229 mV phân biệt rõ hai trạng thái này.
- **Truyền dữ liệu IoT lên máy chủ (mục 5.1.6):** Chưa hoàn thiện trong đợt thử nghiệm này nên chưa có số liệu về tỷ lệ nhận, độ trễ và tỷ lệ lỗi trên máy chủ.

**Đánh giá theo yêu cầu kỹ thuật:**

- **Độ chính xác phân loại:** Node phân loại đúng cả 6/6 trường hợp thử và **105/105 bản tin được xét (100%)**, gồm 30/30 mức 0, 56/56 mức 1 và 19/19 mức 2; không ghi nhận báo giả (0/86) hay bỏ sót (0/19) ở mức 2.
- **Tốc độ đáp ứng:** Node lấy mẫu đồng thời hai kênh ở 10 kHz/kênh và xét dấu hiệu dòng cao trong cửa sổ ±5,0 ms quanh thời điểm phát hiện chớp. Độ trễ đầu cuối từ lúc kích chớp đến lúc laptop nhận cảnh báo chưa được đo.
- **Tính tin cậy và khả dụng:** Gateway thu được 117 bản tin hợp lệ trong các lượt thử phối hợp dòng–quang. Việc đối chiếu trực tiếp với log phát từ Node và thử nghiệm vận hành dài hạn sẽ được thực hiện ở bước tiếp theo.
- **Chi phí và tính khả thi:** Mô hình dùng các linh kiện phổ thông, dễ mua và dễ lắp ráp, phù hợp để tiếp tục hoàn thiện mạch in và mở rộng thử nghiệm.

# 2. Kết luận chung

Đồ án đã thiết kế, lắp ráp và thử nghiệm thành công mô hình Node–Gateway phục vụ đo dòng, phát hiện chớp sáng, phân loại ba mức cảnh báo (0, 1, 2) và truyền dữ liệu qua RS-485. Trong điều kiện phòng thí nghiệm, hệ thống hoạt động ổn định và đáp ứng đúng yêu cầu phân loại trên cả 6 trường hợp thử. Các bước tiếp theo cần hoàn thiện là thực hiện kiểm thử truyền dữ liệu IoT lên máy chủ (mục 5.1.6), đối chiếu log phát của Node và bổ sung mốc kích chớp độc lập với PA1 để đánh giá tỷ lệ bỏ sót theo từng lần chớp.

# 3. Hướng phát triển của đề tài

**Đối với phần cứng và thuật toán tại Node:**

- Bổ sung cảnh báo mức 1 khi nghi ngờ hồ quang gián đoạn bằng cách theo dõi thời gian duy trì và đếm số lần lặp lại của xung dòng kèm chớp sáng trong một cửa sổ thời gian nhất định.
- Khảo sát tiêu chí thời gian duy trì của tín hiệu quang với mốc thử 1,0 ms thông qua nguồn sáng phát xung có độ rộng điều khiển được, nhằm đánh giá chính xác khả năng lọc bỏ các chớp sáng ngắn.
- Bổ sung khả năng cảnh báo sớm quá nhiệt tại tiếp điểm (mức 1) bằng cảm biến nhiệt điện trở NTC hoặc cảm biến nhiệt độ hồng ngoại (IR).
- Tích hợp ngõ ra gửi lệnh mở máy cắt (Trip) khi xác nhận sự cố hồ quang mức 2, đi kèm mạch phản hồi để xác nhận trạng thái đã cắt của máy cắt.
- Rà soát lại bố trí PCB theo các tiêu chuẩn IPC và đánh giá thêm khả năng tương thích điện từ (EMC/EMI) để phù hợp hơn với môi trường tủ điện công nghiệp.

**Đối với truyền thông và hệ thống IoT:**

- Mở rộng kiểm thử với nhiều mức tải và điều kiện ánh sáng nền khác nhau để đánh giá độ ổn định lâu dài của hai ngưỡng đo.
- Khảo sát thêm các phương thức truyền không dây (như LoRa, Wi-Fi hoặc 4G) cho chặng Node đến Gateway ở những vị trí lắp đặt khó đi dây RS-485.
- Hoàn thiện giao diện giám sát trực quan, bổ sung tính năng lưu trữ lịch sử sự cố và gửi thông báo cảnh báo tức thời đến người vận hành trên ứng dụng web hoặc di động.
