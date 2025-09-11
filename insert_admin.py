import mysql.connector
from werkzeug.security import generate_password_hash

def insert_admin_user():
    try:
        # Kết nối MySQL (sử dụng thông tin từ app.py)
        connection = mysql.connector.connect(
            host='localhost',
            database='jewelry_db',
            user='root',
            password='123456'
        )
        
        cursor = connection.cursor()
        
        # Tạo password hash thực tế
        admin_password_hash = generate_password_hash('admin123')
        customer_password_hash = generate_password_hash('customer123')
        staff_password_hash = generate_password_hash('staff123')
        
        print("Password hashes được tạo:")
        print(f"Admin hash: {admin_password_hash}")
        print(f"Customer hash: {customer_password_hash}")
        print(f"Staff hash: {staff_password_hash}")
        
        # Xóa user cũ nếu có
        delete_query = "DELETE FROM user WHERE username IN ('admin', 'customer1', 'staff1')"
        cursor.execute(delete_query)
        print("Đã xóa user cũ")
        
        # Insert users mới với password hash thực tế
        insert_query = """
        INSERT INTO user (username, email, password_hash, role) VALUES 
        (%s, %s, %s, %s),
        (%s, %s, %s, %s),
        (%s, %s, %s, %s)
        """
        
        user_data = [
            ('admin', 'admin@jewelry.com', admin_password_hash, 'admin'),
            ('customer1', 'customer1@email.com', customer_password_hash, 'customer'),
            ('staff1', 'staff1@jewelry.com', staff_password_hash, 'sales_staff')
        ]
        
        cursor.execute(insert_query, [item for sublist in user_data for item in sublist])
        connection.commit()
        
        print("✅ Đã insert users thành công!")
        print("\n🔑 Thông tin đăng nhập:")
        print("Admin: admin / admin123")
        print("Customer: customer1 / customer123") 
        print("Staff: staff1 / staff123")
        
        # Kiểm tra kết quả
        cursor.execute("SELECT username, email, role FROM user")
        users = cursor.fetchall()
        print("\n📋 Danh sách users trong database:")
        for user in users:
            print(f"- {user[0]} ({user[1]}) - Role: {user[2]}")
            
    except mysql.connector.Error as error:
        print(f"❌ Lỗi MySQL: {error}")
    except Exception as e:
        print(f"❌ Lỗi: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("\n🔌 Đã đóng kết nối MySQL")

if __name__ == "__main__":
    insert_admin_user()