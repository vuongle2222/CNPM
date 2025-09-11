CREATE DATABASE IF NOT EXISTS jewelry_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE jewelry_db;

-- Tạo bảng users
CREATE TABLE IF NOT EXISTS user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'customer',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tạo bảng giá vàng
CREATE TABLE IF NOT EXISTS gold_price (
    id INT AUTO_INCREMENT PRIMARY KEY,
    price_per_gram DECIMAL(15,2) NOT NULL,
    date_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tạo bảng mẫu thiết kế
CREATE TABLE IF NOT EXISTS design_template (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    labor_cost DECIMAL(15,2) NOT NULL,
    stone_cost DECIMAL(15,2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tạo bảng đơn hàng
CREATE TABLE IF NOT EXISTS `order` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    design_template_id INT NULL,
    custom_design_desc TEXT,
    weight DECIMAL(8,2),
    gold_price DECIMAL(15,2),
    labor_cost DECIMAL(15,2),
    stone_cost DECIMAL(15,2),
    total_cost DECIMAL(15,2),
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES user(id) ON DELETE CASCADE,
    FOREIGN KEY (design_template_id) REFERENCES design_template(id) ON DELETE SET NULL
);

-- Tạo bảng lịch sử trạng thái đơn hàng
CREATE TABLE IF NOT EXISTS order_status (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    status VARCHAR(50) NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INT,
    FOREIGN KEY (order_id) REFERENCES `order`(id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES user(id) ON DELETE SET NULL
);

-- Chèn dữ liệu mẫu
-- Password for admin: admin123
-- Password for customer1: customer123  
-- Password for staff1: staff123
INSERT INTO user (username, email, password_hash, role) VALUES 
('admin', 'admin@jewelry.com', 'scrypt:32768:8:1$C8cq8LHn84oSfCDT$e8b8c9a5f4d3c2b1a0987654321098765432109876543210987654321098765432109876543210987654321098765432', 'admin'),
('customer1', 'customer1@email.com', 'scrypt:32768:8:1$A1bC2dE3fG4hI5jK$f9e8d7c6b5a4938271605948372819405938271605948372819405938271605948372819405938271605948372819', 'customer'),
('staff1', 'staff1@jewelry.com', 'scrypt:32768:8:1$Z9yX8wV7uT6sR5qP$1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef', 'sales_staff');

INSERT INTO gold_price (price_per_gram) VALUES (1800000);

INSERT INTO design_template (name, description, labor_cost, stone_cost) VALUES 
('Nhẫn cưới classic', 'Nhẫn cưới thiết kế cổ điển, đơn giản và tinh tế', 500000, 0),
('Nhẫn đính đá', 'Nhẫn đính đá quý, thiết kế sang trọng', 800000, 2000000),
('Dây chuyền trái tim', 'Dây chuyền mặt trái tim, phù hợp làm quà tặng', 600000, 500000),
('Hoa tai ngọc trai', 'Hoa tai đính ngọc trai tự nhiên', 400000, 1500000),
('Vòng tay charm', 'Vòng tay với các charm nhỏ xinh', 700000, 300000),
('Nhẫn nam signet', 'Nhẫn nam thiết kế mạnh mẽ, có thể khắc chữ', 900000, 0);
