from app import app, db
import os
from sqlalchemy.exc import OperationalError

def update_database():
    """Script để cập nhật cấu trúc database sau khi thêm trường image vào DesignTemplate"""
    print("Bắt đầu cập nhật database...")
    
    with app.app_context():
        # Tạo thư mục uploads nếu chưa tồn tại
        uploads_dir = os.path.join(app.root_path, 'static', 'uploads')
        os.makedirs(uploads_dir, exist_ok=True)
        print(f"Thư mục uploads đã được tạo tại: {uploads_dir}")
        
        # Thêm cột mới vào bảng design_template nếu chưa tồn tại
        try:
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            columns = [col['name'] for col in inspector.get_columns('design_template')]
            
            if 'image' not in columns:
                print("Cột 'image' chưa tồn tại trong bảng design_template")
                try:
                    db.session.execute('ALTER TABLE design_template ADD COLUMN image VARCHAR(255)')
                    db.session.commit()
                    print("Đã thêm cột 'image' vào bảng design_template")
                except OperationalError as e:
                    print(f"Lỗi khi thêm cột: {e}")
                    print("Đang tạo lại bảng design_template...")
                    # Lưu dữ liệu hiện có
                    try:
                        designs = db.session.execute('SELECT id, name, description, labor_cost, stone_cost, created_at FROM design_template').fetchall()
                        # Xóa bảng và tạo lại
                        db.session.execute('DROP TABLE design_template')
                        db.create_all()  # Tạo lại bảng với cấu trúc mới
                        # Khôi phục dữ liệu
                        for d in designs:
                            db.session.execute(
                                'INSERT INTO design_template (id, name, description, labor_cost, stone_cost, created_at) VALUES (:id, :name, :desc, :labor, :stone, :created)',
                                {'id': d[0], 'name': d[1], 'desc': d[2], 'labor': d[3], 'stone': d[4], 'created': d[5]}
                            )
                        db.session.commit()
                        print("Đã tạo lại bảng design_template với cột image")
                    except Exception as inner_e:
                        print(f"Không thể tạo lại bảng: {inner_e}")
                        print("Khuyến nghị: Chạy recreate_db.py để tạo lại toàn bộ database")
            else:
                print("Cột 'image' đã tồn tại trong bảng design_template")
                
        except Exception as e:
            print(f"Lỗi: {e}")
            print("Khuyến nghị: Chạy recreate_db.py để tạo lại toàn bộ database")
            
        print("Cập nhật database hoàn tất!")

if __name__ == "__main__":
    update_database()
