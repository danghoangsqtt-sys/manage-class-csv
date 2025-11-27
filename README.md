# Hệ Thống Quản Lý Cán Bộ Quân Đội
## Military Personnel Management System

Ứng dụng desktop quản lý cán bộ quân đội được xây dựng bằng Python với giao diện CustomTkinter hiện đại.

### Tính Năng Chính

#### 1. Tổng Quan (Dashboard)
- Hiển thị thống kê tổng hợp:
  - Tổng số cán bộ
  - Tổng số đơn vị
  - Số lượng đảng viên
  - Số lượng dân tộc thiểu số
- Cập nhật tự động khi có thay đổi dữ liệu

#### 2. Quản Lý Đơn Vị
- Thêm, sửa, xóa đơn vị
- Xem danh sách cán bộ theo đơn vị
- Hiển thị số lượng cán bộ trong mỗi đơn vị

#### 3. Quản Lý Cán Bộ
- Thêm, sửa, xóa thông tin cán bộ
- Tìm kiếm theo tên hoặc cấp bậc
- Lọc theo nhiều tiêu chí:
  - Dân tộc
  - Tôn giáo
  - Học vấn
  - Tình trạng tài chính
- Xem chi tiết hồ sơ cán bộ (bao gồm ảnh)
- Upload ảnh hồ sơ cho cán bộ

#### 4. Nhập/Xuất Dữ Liệu
- **Nhập CSV**: Import dữ liệu từ file CSV
  - Tự động tạo đơn vị nếu chưa tồn tại
  - Hỗ trợ Unicode (tiếng Việt)
- **Xuất Excel**: Export dữ liệu ra file .xlsx
- **Xuất CSV**: Export dữ liệu ra file .csv với mã hóa UTF-8

### Yêu Cầu Hệ Thống

- Python 3.11 trở lên
- Hệ điều hành: Windows, macOS, hoặc Linux

### Cài Đặt

1. **Cài đặt các thư viện cần thiết:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Tạo cấu trúc thư mục:**
   Các thư mục sau sẽ được tự động tạo khi chạy ứng dụng:
   - `database/` - Lưu trữ cơ sở dữ liệu SQLite
   - `images/` - Lưu trữ ảnh hồ sơ cán bộ
   - `exports/` - Lưu trữ file xuất ra

### Sử Dụng

**Chạy ứng dụng:**
```bash
python main.py
```

### Cấu Trúc Dữ Liệu

#### Database Schema

**Bảng `units` (Đơn vị):**
- `id`: ID đơn vị (Primary Key)
- `unit_name`: Tên đơn vị (Unique)
- `description`: Mô tả đơn vị

**Bảng `personnel` (Cán bộ):**
- `id`: ID cán bộ (Primary Key)
- `unit_id`: ID đơn vị (Foreign Key)
- `full_name`: Họ tên
- `rank`: Cấp bậc
- `date_of_birth`: Ngày sinh
- `ethnicity`: Dân tộc
- `religion`: Tôn giáo
- `education_level`: Học vấn
- `financial_status`: Tình trạng tài chính
- `image_path`: Đường dẫn ảnh
- `join_date`: Ngày nhập ngũ

#### Format File CSV Nhập

File CSV cần có các cột sau (tối thiểu):
- `unit_name`: Tên đơn vị (bắt buộc)
- `full_name`: Họ tên (bắt buộc)
- `rank`: Cấp bậc (bắt buộc)
- `date_of_birth`: Ngày sinh (tùy chọn, định dạng YYYY-MM-DD)
- `ethnicity`: Dân tộc (tùy chọn, mặc định "Kinh")
- `religion`: Tôn giáo (tùy chọn, mặc định "Không")
- `education_level`: Học vấn (tùy chọn, mặc định "Trung Học")
- `financial_status`: Tình trạng tài chính (tùy chọn, mặc định "Bình Thường")
- `image_path`: Đường dẫn ảnh (tùy chọn)
- `join_date`: Ngày nhập ngũ (tùy chọn, định dạng YYYY-MM-DD)

**Ví dụ file CSV:**
```csv
unit_name,full_name,rank,date_of_birth,ethnicity,religion,education_level,financial_status
Tiểu Đoàn 1,Nguyễn Văn A,Trung Úy,1990-05-15,Kinh,Đảng Viên,Đại Học,Bình Thường
Tiểu Đoàn 1,Trần Văn B,Hạ Sĩ,1995-08-20,Tày,Không,Trung Học,Khó Khăn
Đại Đội 2,Lê Thị C,Thiếu Úy,1992-03-10,Kinh,Phật Giáo,Đại Học,Bình Thường
```

### Tính Năng Đặc Biệt

- **Giao diện tiếng Việt** hoàn toàn
- **Hỗ trợ Unicode** đầy đủ cho tiếng Việt
- **Tự động tạo đơn vị** khi nhập CSV
- **Cập nhật thống kê real-time**
- **Giao diện hiện đại** với CustomTkinter
- **Lưu trữ ảnh** cho mỗi cán bộ

### Cấu Trúc File

```
military-personnel-system/
│
├── main.py                    # File chính chạy ứng dụng
├── db_manager.py              # Quản lý cơ sở dữ liệu
├── requirements.txt           # Danh sách thư viện
├── README.md                  # Tài liệu hướng dẫn
│
├── database/                  # Thư mục cơ sở dữ liệu
│   └── military_personnel.db  # File database SQLite
│
├── images/                    # Thư mục lưu ảnh cán bộ
│   └── [profile photos]
│
└── exports/                   # Thư mục file xuất
    └── [exported files]
```

### Hỗ Trợ

Nếu gặp vấn đề khi sử dụng ứng dụng, vui lòng kiểm tra:
1. Đã cài đặt đầy đủ các thư viện trong requirements.txt
2. Python phiên bản 3.11 trở lên
3. Các thư mục `database/`, `images/`, `exports/` đã được tạo

### Phiên Bản

- **Version**: 1.0.0
- **Date**: November 2025
- **Language**: Vietnamese
- **Framework**: CustomTkinter
