import pandas as pd
import os

# Đường dẫn đến thư mục chứa 11 file bạn đã tải thủ công từ FRED
data_dir = r"D:\Đồ Án\Big_data\03_Dataset"

# Danh sách 11 mã file tương ứng
fred_files = ['DGS1MO', 'DGS3MO', 'DGS6MO', 'DGS1', 'DGS2', 'DGS3', 'DGS5', 'DGS7', 'DGS10', 'DGS20', 'DGS30']

df_list = []

print("Đang tiến hành gộp dữ liệu linh hoạt từ các file FRED đã tải thủ công...")

for ticker in fred_files:
    file_path = os.path.join(data_dir, f"{ticker}.csv")
    if os.path.exists(file_path):
        # Giải pháp: Sử dụng index_col=0 để lấy cột đầu tiên làm Index (bất kể tên là DATE hay date)
        # Ép kiểu dữ liệu chuỗi '.' (Missing values trên FRED) về dạng NaN để xử lý sạch sẽ
        df_temp = pd.read_csv(file_path, index_col=0, parse_dates=True, na_values='.')
        
        # Đồng bộ hóa tên index thành 'DATE' cho thống nhất chuẩn dữ liệu
        df_temp.index.name = 'DATE'
        
        # Đảm bảo tên cột dữ liệu khớp với mã ticker để không bị nhầm lẫn khi merge
        df_temp.columns = [ticker]
        
        df_list.append(df_temp)
    else:
        print(f"CẢNH BÁO: Thiếu file {ticker}.csv trong thư mục!")

if df_list:
    # Gộp các DataFrame theo trục dọc (axis=1) dựa trên index DATE chung
    df_yield = pd.concat(df_list, axis=1)

    # Đổi tên 11 cột sang định dạng kỳ hạn chuẩn của đồ án từ ngắn hạn đến dài hạn
    df_yield.columns = ['1M', '3M', '6M', '1Y', '2Y', '3Y', '5Y', '7Y', '10Y', '20Y', '30Y']

    # Loại bỏ các dòng trống (ngày nghỉ lễ, thứ Bảy, Chủ Nhật) mà thị trường không giao dịch
    df_yield.dropna(inplace=True)

    print("\n[THÀNH CÔNG] Đã gộp và dọn dẹp dữ liệu cấu trúc thành công!")
    print("Trích xuất 5 dòng dữ liệu đầu tiên của mô hình:")
    print(df_yield.head())
    
    # Xuất ra file kết quả cuối cùng cho cả nhóm sử dụng chung
    output_path = os.path.join(data_dir, 'dataset_yield_curve.csv')
    df_yield.to_csv(output_path)
    print(f"\nTuyệt vời! File dữ liệu tổng hợp đã lưu tại: {output_path}")
else:
    print("\n[LỖI] Không tìm thấy tệp dữ liệu đầu vào nào để thực hiện gộp.")