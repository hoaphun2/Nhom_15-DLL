# Phần Tích Nhân Sự (HR Analytics Data Mining Project)

## 1. Bối cảnh và Đặt vấn đề
Dự án tập trung vào phân tích hiệu suất làm việc của nhân viên (Performance Rating) dựa trên tập dữ liệu HR Analytics. Mục tiêu của khai phá dữ liệu là tìm ra các yếu tố cốt lõi ảnh hưởng đến hiệu suất, phân cụm nhân viên thành các nhóm có đặc trưng riêng biệt, và xây dựng mô hình phân loại dự đoán hiệu suất.

## 2. Nguồn dữ liệu & Data Dictionary
* **Nguồn dữ liệu**: Bộ dữ liệu `HR_Analytics.csv` được sử dụng cho dự án.
* **Target (Biến mục tiêu)**: `PerformanceRating` - Đánh giá hiệu suất nhân viên.
* **Data Dictionary (Các đặc trưng chính)**:
  * `Age`: Tuổi của nhân viên.
  * `YearsAtCompany`: Thâm niên, số năm làm việc tại công ty.
  * `EnvironmentSatisfaction`: Mức độ hài lòng với môi trường làm việc.
  * `TrainingTimesLastYear`: Số lần tham gia đào tạo trong năm trước.
  * `OverTime`: Có làm thêm giờ hay không.

## 3. Rủi ro dữ liệu (Risks)
* **Khuyết thiếu dữ liệu**: Một số đặc trưng có giá trị null, đòi hỏi phải tiến hành Imputation bằng Mean/Mode.
* **Mất cân bằng lớp (Imbalance)**: Các lớp của `PerformanceRating` thường không được phân bố đều. Lớp hạng trung bình (ví dụ: 3) chiếm đa số, trong khi lớp xuất sắc (4) hoặc kém (1,2) chiếm thiểu số. Điều này cần sử dụng các metric đánh giá như F1-Score hoặc dùng kĩ thuật lấy mẫu (resampling) nếu cần.

## 4. Cách tái lập dự án (Reproducibility)
1. Cài đặt các thư viện cần thiết: `pip install -r requirements.txt`.
2. Đảm bảo dữ liệu `HR_Analytics.csv` được để trong mục `data/raw/` (hoặc cùng thư mục chứa notebook hiện tại).
3. Các tham số chạy (nếu có tách config) nằm trong `configs/params.yaml`.
4. Chạy toàn bộ file `notebooks/Main_Analytics.ipynb` để xem các báo cáo về EDA, Phân cụm (Khai phá tri thức), Xây dựng mô hình (Supervised & Semi-supervised) và Thông tin Đánh giá chi tiết.
