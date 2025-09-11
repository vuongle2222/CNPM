import sys
from app import app, db
import os
from werkzeug.security import generate_password_hash

def recreate_database():
    """Script để xóa và tạo lại toàn bộ database với cấu trúc mới"""
    print("Bắt đầu tạo lại database...")
    sys.stdout.flush()
    
    with app.app_context():
        try:
            # In ra URI cơ sở dữ liệu (che mật khẩu)
            db_uri = app.config.get('SQLALCHEMY_DATABASE_URI', 'Không tìm thấy')
            if 'mysql://' in db_uri:
                safe_uri = db_uri.split('@')
                if len(safe_uri) > 1:
                    user_part = safe_uri[0].split('mysql://')[1].split(':')[0]
                    print(f"Đang kết nối đến: mysql://{user_part}:******@{safe_uri[1]}")
                else:
                    print(f"Đang kết nối đến: {db_uri}")
            else:
                print(f"Đang kết nối đến: {db_uri}")
            sys.stdout.flush()
            
            # Xóa tất cả bảng và tạo lại từ đầu
            db.drop_all()
            print("Đã xóa tất cả các bảng")
            sys.stdout.flush()
            
            # In ra tất cả các model được định nghĩa
            print("Các model đã định nghĩa:")
            for table in db.metadata.tables:
                print(f"  - {table}")
            sys.stdout.flush()
            
            # Tạo lại tất cả bảng theo model mới
            db.create_all()
            print("Đã tạo lại tất cả các bảng với cấu trúc mới")
            sys.stdout.flush()
            
            # Kiểm tra cấu trúc bảng design_template
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            design_columns = inspector.get_columns('design_template')
            print("Cấu trúc bảng design_template:")
            for column in design_columns:
                print(f"  - {column['name']}: {column['type']}")
            sys.stdout.flush()
            
            # Tạo thư mục uploads nếu chưa tồn tại
            uploads_dir = os.path.join(app.root_path, 'static', 'uploads')
            os.makedirs(uploads_dir, exist_ok=True)
            print(f"Thư mục uploads đã được tạo tại: {uploads_dir}")
            sys.stdout.flush()
            
            # Tạo lại tài khoản admin
            from app import User
            admin = User.query.filter_by(username='admin').first()
            if not admin:
                admin = User(
                    username='admin',
                    email='admin@jewelry.com',
                    password_hash=generate_password_hash('admin123'),
                    role='admin'
                )
                db.session.add(admin)
                db.session.commit()
                print("Đã tạo lại tài khoản admin")
            else:
                print("Tài khoản admin đã tồn tại")
            
            print("Tạo lại database hoàn tất!")
            sys.stdout.flush()
        except Exception as e:
            print(f"Lỗi khi tạo lại database: {e}")
            import traceback
            traceback.print_exc()
            sys.stdout.flush()

if __name__ == "__main__":
    recreate_database()
