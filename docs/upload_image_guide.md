# Hướng dẫn sử dụng tính năng upload hình ảnh mẫu thiết kế

## Tổng quan

Tính năng upload hình ảnh cho phép quản trị viên tải lên hình ảnh minh họa cho mỗi mẫu thiết kế trang sức, giúp khách hàng dễ dàng hình dung về sản phẩm cuối cùng.

## Cách sử dụng

### Bước 1: Truy cập trang Admin

- Đăng nhập với tài khoản admin (username: admin, password: admin123)
- Truy cập trang quản trị tại đường dẫn: http://localhost:5000/admin

### Bước 2: Thêm mẫu thiết kế mới với hình ảnh

- Trong tab "Quản lý chung", tìm phần "Thêm mẫu thiết kế"
- Điền đầy đủ thông tin: Tên mẫu, Mô tả, Tiền công, Tiền đá
- Click vào "Choose File" trong trường "Hình ảnh mẫu thiết kế" để tải lên file ảnh
- Chọn file ảnh từ máy tính của bạn (các định dạng được hỗ trợ: JPG, PNG, GIF)
- Nhấn nút "Thêm mẫu thiết kế" để hoàn tất

### Bước 3: Xem hình ảnh trong danh sách mẫu thiết kế

- Hình ảnh đã tải lên sẽ được hiển thị trong bảng danh sách mẫu thiết kế
- Hình ảnh sẽ được hiển thị ở cột "Tên mẫu" bên cạnh tên của mẫu thiết kế

## Lưu ý kỹ thuật

- Hình ảnh được lưu trong thư mục: `/static/uploads/`
- Kích thước hiển thị hình ảnh trong bảng: 48x48px (được tự động căn chỉnh)
- Nếu không có hình ảnh, biểu tượng mặc định 💎 sẽ được hiển thị

## Khắc phục sự cố

- **Không tải được ảnh**: Đảm bảo thư mục `/static/uploads/` đã được tạo và có quyền ghi
- **Ảnh không hiển thị**: Kiểm tra đường dẫn ảnh trong nguồn trang hoặc kiểm tra định dạng file
- **Database không cập nhật**: Chạy file `update_db.py` để thêm trường image vào bảng design_template

## Cải tiến tiếp theo

- Thêm chức năng chỉnh sửa hình ảnh hiện có
- Bổ sung khả năng tải nhiều hình ảnh cho một mẫu thiết kế
- Thêm tính năng xem trước hình ảnh kích thước lớn
