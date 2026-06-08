# TỪ ĐIỂN DỮ LIỆU ĐỒ ÁN 3 (DATA DICTIONARY)
## Đề tài: Mô hình hóa Đường cong Lợi suất và Tối ưu Định giá Phái sinh

---

### 1. Thông tin chung (General Information)
* **Tên file dữ liệu tổng hợp:** `dataset_yield_curve.csv`
* **Định dạng dữ liệu:** Giá trị phân tách bằng dấu phẩy (Comma-Separated Values).
* **Nguồn dữ liệu gốc (Source):** Cục Dự trữ Liên bang Mỹ (Federal Reserve Bank of St. Louis) thông qua hệ thống cơ sở dữ liệu kinh tế FRED (Federal Reserve Economic Data).
* **Loại dữ liệu:** Dữ liệu chuỗi thời gian (Time-series Data) lãi suất phi rủi ro của Chính phủ Hoa Kỳ.
* **Tần suất (Frequency):** Hàng ngày (Daily - Chỉ tính các ngày làm việc của thị trường tài chính / Business Days).
* **Phương pháp làm sạch sơ bộ:** Loại bỏ các ngày nghỉ lễ, ngày cuối tuần (dropna) và chuyển đổi các ký tự rỗng hoặc ký tự báo lỗi của FRED (`.`) về dạng số thực (Float64).

---

### 2. Cấu trúc bảng dữ liệu (Data Schema & Fields)
Bảng dữ liệu bao gồm **1 cột Index** về thời gian và **11 cột biến số** đại diện cho lãi suất của 11 kỳ hạn trái phiếu chính phủ khác nhau (Constant Maturity Treasury rates):

| Tên Cột (Cột Kỳ Hạn) | Mã Ticker Gốc trên FRED | Kiểu Dữ Liệu | Đơn Vị Tính | Ý Nghĩa / Mô Tả Chi Tiết | Phân Nhóm Kỳ Hạn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DATE** | `DATE` | Datetime (Index) | YYYY-MM-DD | Ngày giao dịch thực tế của thị trường trái phiếu. | - |
| **1M** | `DGS1MO` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 1 Tháng. | Ngắn hạn (Short-term) |
| **3M** | `DGS3MO` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 3 Tháng. | Ngắn hạn (Short-term) |
| **6M** | `DGS6MO` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 6 Tháng. | Ngắn hạn (Short-term) |
| **1Y** | `DGS1` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 1 Năm. | Trung hạn (Medium-term) |
| **2Y** | `DGS2` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 2 Năm. | Trung hạn (Medium-term) |
| **3Y** | `DGS3` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 3 Năm. | Trung hạn (Medium-term) |
| **5Y** | `DGS5` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 5 Năm. | Trung hạn (Medium-term) |
| **7Y** | `DGS7` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 7 Năm. | Trung hạn (Medium-term) |
| **10Y** | `DGS10` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 10 Năm. | Dài hạn (Long-term) |
| **20Y** | `DGS20` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 20 Năm. | Dài hạn (Long-term) |
| **30Y** | `DGS30` | Float64 | % / năm | Lợi suất trái phiếu Kho bạc kỳ hạn 30 Năm. | Dài hạn (Long-term) |

---

### 3. Hướng dẫn ứng dụng dữ liệu trong các Phân hệ tiếp theo
Tập dữ liệu Daily của 11 kỳ hạn này đóng vai trò là "gốc rễ" đầu vào cho toàn bộ luồng kỹ thuật (Technical Pipeline) của 3 sinh viên:

* [cite_start]**Phân hệ 1 (SV1 - PCA Yield Curve):** Sử dụng toàn bộ 11 cột kỳ hạn này để tiến hành chuẩn hóa ma trận dữ liệu ($StandardScaler$) [cite: 196, 222] [cite_start]và thực hiện thuật toán Phân tích thành phần chính ($PCA$) nhằm trích xuất ra 3 nhân tố ẩn: *Level*, *Slope*, và *Curvature*[cite: 197, 198, 199, 200, 223].
* [cite_start]**Phân hệ 2 (SV2 - Forecasting & Pricing):** Trích xuất cấu trúc dữ liệu của 3 cột đích: `1M`, `5Y`, và `30Y` để làm biến mục tiêu[cite: 206, 229]. [cite_start]Áp dụng kỹ thuật dịch chuyển thời gian để tạo bảng đặc trưng độ trễ 5 ngày ($lag\ 5$) phục vụ mô hình mạng nơ-ron ANN[cite: 205, 228].
* [cite_start]**Phân hệ 3 (SV3 - RL Hedging):** Lấy dữ liệu lợi suất Daily này làm nền tảng mô phỏng biến động giá tài sản cơ sở và tính toán chỉ số rủi ro hệ thống $CVaR$ phục vụ cho môi trường Học tăng cường[cite: 212, 213, 235, 236].