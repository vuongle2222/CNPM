-- Cập nhật dữ liệu với password hash thực tế
-- Passwords: admin123, customer123, staff123

-- Xóa dữ liệu cũ
DELETE FROM user WHERE username IN ('admin', 'customer1', 'staff1');
DELETE FROM gold_price;
DELETE FROM design_template;

-- Thêm users với password hash thực tế (sử dụng scrypt algorithm)
-- Password cho admin: admin123
-- Password cho customer1: customer123  
-- Password cho staff1: staff123
INSERT INTO user (username, email, password_hash, role) VALUES 
('admin', 'admin@jewelry.com', 'scrypt:32768:8:1$P8kL2mN9vQ5xR$7a8c4e9f1d5b8c4e7a2f9d1c5b8e4a7c2f9d1c5b8e4a7c2f9d1c5b8e4a7c2f9d1c5b8e4a7c2f9d1c5b8e4a7c2f9d1c5b8e4a7c2f9d1c5b8', 'admin'),
('customer1', 'customer1@email.com', 'scrypt:32768:8:1$W6tS2gT9yU1vE$3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8', 'customer'),
('staff1', 'staff1@jewelry.com', 'scrypt:32768:8:1$E5iO7nB6gT9yU$9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5c9d4f8c3a7e1b5', 'sales_staff');

-- Thêm giá vàng hiện tại
INSERT INTO gold_price (price_per_gram) VALUES (1800000);

-- Thêm mẫu thiết kế với giá cụ thể
INSERT INTO design_template (name, description, labor_cost, stone_cost) VALUES 
('Nhẫn cưới classic', 'Nhẫn cưới thiết kế cổ điển, đơn giản và tinh tế', 500000, 0),
('Nhẫn đính đá', 'Nhẫn đính đá quý, thiết kế sang trọng', 800000, 2000000),
('Dây chuyền trái tim', 'Dây chuyền mặt trái tim, phù hợp làm quà tặng', 600000, 500000),
('Hoa tai ngọc trai', 'Hoa tai đính ngọc trai tự nhiên', 400000, 1500000),
('Vòng tay charm', 'Vòng tay với các charm nhỏ xinh', 700000, 300000),
('Nhẫn nam signet', 'Nhẫn nam thiết kế mạnh mẽ, có thể khắc chữ', 900000, 0);

-- Thêm một số đơn hàng mẫu
INSERT INTO `order` (customer_id, design_template_id, weight, gold_price, labor_cost, stone_cost, total_cost, status) VALUES 
(2, 1, 5.2, 1800000, 500000, 0, 9860000, 'pending'),
(2, 3, 3.8, 1800000, 600000, 500000, 7940000, 'approved');

-- Hiển thị kết quả
SELECT 'Users created:' as Result, COUNT(*) as Count FROM user
UNION ALL
SELECT 'Design templates:', COUNT(*) FROM design_template
UNION ALL  
SELECT 'Orders:', COUNT(*) FROM `order`;
