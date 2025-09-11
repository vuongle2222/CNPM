# Jewelry Production Order Management System

Hệ thống quản lý đơn hàng gia công trang sức chuyên nghiệp được phát triển bằng Python Flask, MySQL và Bootstrap, giúp quản lý toàn diện quy trình từ đặt hàng đến bàn giao sản phẩm trang sức.

![Jewelry Production](https://img.shields.io/badge/Jewelry-Production-gold)
![Version](https://img.shields.io/badge/Version-1.0-blue)
![Flask](https://img.shields.io/badge/Flask-2.0.1-green)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)

## 📋 Tổng quan hệ thống

Jewelry Production Order Management System là một hệ thống web toàn diện dành cho doanh nghiệp sản xuất và gia công trang sức, giúp quản lý hiệu quả quy trình từ thiết kế đến bàn giao sản phẩm. Hệ thống tối ưu hóa quy trình đặt hàng, theo dõi sản xuất và quản lý khách hàng.

## 🌟 Tính năng chính

### 👤 Người dùng chung
- **Hệ thống xác thực:** Đăng ký, đăng nhập, đăng xuất
- **Giao diện thân thiện:** Thiết kế responsive, trải nghiệm người dùng tốt trên mọi thiết bị
- **Xem mẫu thiết kế:** Duyệt và tìm kiếm các mẫu thiết kế trang sức
- **Chi tiết mẫu thiết kế:** Xem thông tin chi tiết về mẫu thiết kế, bao gồm hình ảnh, giá tiền công, giá đá quý

### 🧑‍💼 Khách hàng
- **Dashboard cá nhân:** Xem tổng quan về đơn hàng và trạng thái
- **Đặt đơn hàng mới:**
  - Chọn mẫu có sẵn hoặc yêu cầu thiết kế riêng
  - Tính toán giá dựa trên trọng lượng, giá vàng và tiền công
- **Theo dõi đơn hàng:** Theo dõi trạng thái và tiến độ đơn hàng
- **Xem lịch sử đơn hàng:** Truy cập thông tin về các đơn hàng đã đặt
- **Xem chi tiết đơn hàng:** Kiểm tra thông tin chi tiết về đơn hàng cụ thể

### 👷 Nhân viên
- **Quản lý đơn hàng:**
  - Xem danh sách tất cả đơn hàng
  - Lọc và tìm kiếm đơn hàng theo nhiều tiêu chí
  - Sắp xếp đơn hàng theo trạng thái, ngày tạo
- **Xử lý đơn hàng:**
  - **Xem chi tiết đơn hàng:** Kiểm tra thông tin chi tiết, lịch sử trạng thái và ghi chú
  - **Chỉnh sửa đơn hàng:** Cập nhật thông tin về cân nặng, giá vàng, tiền công, mẫu thiết kế
  - **Cập nhật trạng thái:** Thay đổi trạng thái đơn hàng (chờ duyệt, đã duyệt, đang gia công, hoàn thành, đã hủy)
  - **Gửi email thông báo:** Soạn và gửi email thông báo cập nhật đơn hàng tới khách hàng
- **Thống kê đơn hàng:** Xem tổng quan về số lượng đơn hàng theo trạng thái

### 👨‍💼 Quản trị viên
- **Dashboard quản trị:** Tổng quan về đơn hàng, doanh thu, mẫu thiết kế
- **Quản lý giá vàng:**
  - Cập nhật giá vàng hiện tại
  - Lưu lịch sử giá vàng theo thời gian
- **Quản lý mẫu thiết kế:**
  - Thêm mẫu thiết kế mới với hình ảnh, mô tả, giá
  - Chỉnh sửa thông tin mẫu thiết kế
  - Xem chi tiết mẫu thiết kế
  - Xóa mẫu thiết kế (nếu không có đơn hàng liên quan)
- **Quản lý đơn hàng nâng cao:**
  - Xem và quản lý tất cả đơn hàng trong hệ thống
  - Phê duyệt đơn hàng
  - Ghi chú nội bộ cho đơn hàng
  - Lưu lịch sử thay đổi trạng thái
- **Thống kê và báo cáo:**
  - Theo dõi doanh thu
  - Phân tích đơn hàng theo trạng thái
  - Thông tin tổng quan về hệ thống

## 💹 Quy trình làm việc

1. **Khách hàng đặt hàng:**
   - Khách hàng chọn mẫu thiết kế có sẵn hoặc yêu cầu thiết kế riêng
   - Nhập thông tin và gửi đơn hàng

2. **Nhân viên tiếp nhận đơn:**
   - Xem chi tiết đơn hàng mới
   - Tính toán giá và gửi báo giá
   - Cập nhật trạng thái đơn hàng

3. **Sản xuất và theo dõi:**
   - Cập nhật trạng thái "Đang gia công"
   - Theo dõi quá trình sản xuất
   - Cập nhật tiến độ cho khách hàng qua email

4. **Hoàn thành và bàn giao:**
   - Cập nhật trạng thái "Hoàn thành"
   - Gửi thông báo cho khách hàng
   - Lưu thông tin đơn hàng để tham khảo trong tương lai

## 💰 Công thức tính giá

```
Tổng giá trị = (Giá vàng × Trọng lượng) + Tiền công + Tiền đá quý
```

## 🛠️ Cài đặt và chạy

### Yêu cầu hệ thống:
- Python 3.7+
- MySQL Server 8.0+
- pip (Python package manager)

### Các bước cài đặt:

1. **Clone repository:**
   ```bash
   git clone https://github.com/your-username/jewelry-production.git
   cd jewelry-production
   ```

2. **Tạo môi trường ảo (khuyến nghị):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Cài đặt các thư viện Python:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Cài đặt và cấu hình MySQL:**
   - Tải và cài đặt MySQL Server
   - Tạo database tên `jewelry_db`
   - Thực thi script SQL để tạo schema (nếu có)

5. **Cấu hình kết nối database:**
   - Mở file `app.py`
   - Chỉnh sửa dòng kết nối database:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://username:password@localhost/jewelry_db'
   ```
   Thay `username` và `password` bằng thông tin MySQL của bạn.

6. **Chạy ứng dụng:**
   ```bash
   python app.py
   ```

7. **Truy cập ứng dụng:**
   - Mở trình duyệt và truy cập: `http://127.0.0.1:5000`
   - Tài khoản admin mặc định:
     - Username: `admin`
     - Password: `admin123`

## 📁 Cấu trúc dự án

```
jewelry_production/
├── app.py                      # File chính của ứng dụng
├── requirements.txt            # Danh sách thư viện cần thiết
├── static/                     # Tài nguyên tĩnh (CSS, JS, hình ảnh)
│   ├── css/                    # File CSS
│   ├── js/                     # File JavaScript
│   └── uploads/                # Hình ảnh mẫu thiết kế được tải lên
├── templates/                  # Các template HTML
│   ├── base.html               # Template cơ sở
│   ├── index.html              # Trang chủ
│   ├── login.html              # Đăng nhập
│   ├── register.html           # Đăng ký
│   ├── customer_dashboard.html # Dashboard khách hàng
│   ├── customer_design_detail.html # Chi tiết mẫu thiết kế cho khách hàng
│   ├── all_designs.html        # Danh sách tất cả mẫu thiết kế
│   ├── staff_dashboard.html    # Dashboard nhân viên
│   ├── staff_order_detail.html # Chi tiết đơn hàng cho nhân viên
│   ├── staff_edit_order.html   # Chỉnh sửa đơn hàng
│   ├── staff_send_email.html   # Gửi email thông báo
│   ├── admin.html              # Dashboard quản trị
│   ├── admin_order_detail.html # Chi tiết đơn hàng cho admin
│   ├── design_detail.html      # Chi tiết mẫu thiết kế cho admin
│   ├── edit_design.html        # Chỉnh sửa mẫu thiết kế
│   ├── order_detail.html       # Chi tiết đơn hàng chung
│   └── new_order.html          # Tạo đơn hàng mới
└── README.md                   # File hướng dẫn này
```

## 📊 Mô hình dữ liệu

### Các bảng chính:

1. **User** - Thông tin người dùng
   - Phân quyền: admin, staff, customer

2. **DesignTemplate** - Mẫu thiết kế trang sức
   - Thông tin: tên, mô tả, hình ảnh, tiền công, tiền đá

3. **Order** - Đơn hàng
   - Liên kết với khách hàng và mẫu thiết kế (nếu có)
   - Thông tin: cân nặng, giá vàng, tiền công, tiền đá, tổng tiền, trạng thái

4. **OrderStatus** - Lịch sử trạng thái đơn hàng
   - Ghi lại tất cả các thay đổi trạng thái với thời gian và ghi chú

5. **OrderNote** - Ghi chú cho đơn hàng
   - Ghi chú nội bộ của nhân viên

6. **GoldPrice** - Giá vàng
   - Lưu trữ lịch sử giá vàng theo thời gian

## 💻 Công nghệ sử dụng

- **Backend:** Python Flask, SQLAlchemy ORM
- **Frontend:** HTML, CSS, JavaScript, Bootstrap 5
- **Database:** MySQL
- **Authentication:** Flask-Login
- **Form Validation:** Flask-WTF
- **File Upload:** Werkzeug
- **Email:** Flask-Mail (chức năng mô phỏng)

## 🚀 Tính năng đã triển khai

- ✅ **Hệ thống xác thực người dùng** (đăng ký, đăng nhập, phân quyền)
- ✅ **Quản lý mẫu thiết kế** (thêm, sửa, xóa, xem chi tiết)
- ✅ **Quản lý đơn hàng** (tạo, theo dõi, cập nhật trạng thái)
- ✅ **Upload hình ảnh thiết kế** (hỗ trợ nhiều định dạng ảnh)
- ✅ **Tính toán giá tự động** (dựa trên giá vàng, cân nặng và tiền công)
- ✅ **Lọc và tìm kiếm đơn hàng** (theo khách hàng, trạng thái, ngày tạo)
- ✅ **Dashboard thống kê** (tổng quan về đơn hàng, doanh thu)
- ✅ **Xem chi tiết mẫu thiết kế** (cho cả khách hàng và admin)
- ✅ **Lịch sử trạng thái đơn hàng** (theo dõi toàn bộ quá trình xử lý)
- ✅ **Giao diện responsive** (hiển thị tốt trên máy tính, tablet và điện thoại)
- ✅ **Chỉnh sửa đơn hàng** (cập nhật thông tin, giá, trọng lượng)
- ✅ **Gửi email thông báo** (cập nhật trạng thái đơn hàng)

## 🔮 Kế hoạch phát triển tương lai

- 📱 **Ứng dụng di động** (iOS & Android)
- 💳 **Tích hợp thanh toán trực tuyến** (VNPay, Momo, thẻ tín dụng)
- 📦 **Quản lý kho vàng và đá quý**
- 📊 **Báo cáo và thống kê nâng cao** (biểu đồ, xuất Excel/PDF)
- 🌐 **Đa ngôn ngữ** (Tiếng Anh, Tiếng Việt, và các ngôn ngữ khác)
- 🔔 **Hệ thống thông báo thời gian thực**
- 📝 **Quản lý hợp đồng điện tử**
- 👨‍👩‍👧‍👦 **Hỗ trợ nhiều chi nhánh** (mở rộng cho doanh nghiệp lớn)
- 🤖 **Tích hợp AI** (dự đoán xu hướng, gợi ý thiết kế)

## 👥 Đóng góp

Nếu bạn muốn đóng góp cho dự án, hãy tạo pull request hoặc báo cáo lỗi thông qua issues.

## 📄 Giấy phép

Dự án được phát hành dưới giấy phép MIT. Xem file LICENSE để biết thêm chi tiết.

## 📞 Liên hệ

Nếu có bất kỳ câu hỏi hoặc đề xuất, vui lòng liên hệ: admin@jewelry.com

---

© 2025 Jewelry Production Order Management System
