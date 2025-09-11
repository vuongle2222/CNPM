from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
# Using SQLite for simplicity

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:123456@localhost/jewelry_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='customer')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class GoldPrice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    price_per_gram = db.Column(db.Float, nullable=False)
    date_updated = db.Column(db.DateTime, default=datetime.utcnow)

class DesignTemplate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    image = db.Column(db.String(255))  # Tên file ảnh mẫu thiết kế
    labor_cost = db.Column(db.Float, nullable=False)
    stone_cost = db.Column(db.Float, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    design_template_id = db.Column(db.Integer, db.ForeignKey('design_template.id'))
    custom_design_desc = db.Column(db.Text)
    weight = db.Column(db.Float)
    gold_price = db.Column(db.Float)
    labor_cost = db.Column(db.Float)
    stone_cost = db.Column(db.Float)
    total_cost = db.Column(db.Float)
    status = db.Column(db.String(50), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    customer = db.relationship('User', backref='orders')
    design_template = db.relationship('DesignTemplate', backref='orders')

class OrderStatus(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    order = db.relationship('Order', backref='status_history')

class OrderNote(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    order = db.relationship('Order', backref='notes')
    staff = db.relationship('User')

# Routes
@app.route('/')
def index():
    designs = DesignTemplate.query.limit(6).all()
    return render_template('index.html', designs=designs)

@app.route('/designs')
def all_designs():
    page = request.args.get('page', 1, type=int)
    per_page = 9  # Số lượng mẫu thiết kế trên một trang
    sort = request.args.get('sort', 'newest')
    search = request.args.get('search', '')
    
    # Bắt đầu truy vấn
    query = DesignTemplate.query
    
    # Thêm điều kiện tìm kiếm nếu có
    if search:
        query = query.filter(DesignTemplate.name.like(f'%{search}%') | 
                          DesignTemplate.description.like(f'%{search}%'))
    
    # Sắp xếp kết quả
    if sort == 'price_asc':
        query = query.order_by((DesignTemplate.labor_cost + DesignTemplate.stone_cost).asc())
    elif sort == 'price_desc':
        query = query.order_by((DesignTemplate.labor_cost + DesignTemplate.stone_cost).desc())
    else:  # newest
        query = query.order_by(DesignTemplate.created_at.desc())
    
    # Phân trang
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    designs = pagination.items
    total_pages = pagination.pages
    current_page = pagination.page
    
    return render_template('all_designs.html', designs=designs, total_pages=total_pages, current_page=current_page)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return render_template('register.html')
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            role='customer'
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'customer':
        orders = Order.query.filter_by(customer_id=current_user.id).all()
        return render_template('customer_dashboard.html', orders=orders)
    else:
        orders = Order.query.all()
        return render_template('staff_dashboard.html', orders=orders)

@app.route('/new_order', methods=['GET', 'POST'])
@login_required
def new_order():
    if request.method == 'POST':
        design_id = request.form.get('design_template_id')
        custom_desc = request.form.get('custom_design_desc')
        weight = float(request.form.get('weight', 0))
        
        # Get current gold price
        gold_price_record = GoldPrice.query.order_by(GoldPrice.date_updated.desc()).first()
        gold_price = gold_price_record.price_per_gram if gold_price_record else 0
        
        # Calculate costs
        gold_cost = gold_price * weight
        
        if design_id:
            design = DesignTemplate.query.get(design_id)
            labor_cost = design.labor_cost
            stone_cost = design.stone_cost
        else:
            labor_cost = float(request.form.get('labor_cost', 0))
            stone_cost = float(request.form.get('stone_cost', 0))
        
        total_cost = gold_cost + labor_cost + stone_cost
        
        order = Order(
            customer_id=current_user.id,
            design_template_id=design_id if design_id else None,
            custom_design_desc=custom_desc,
            weight=weight,
            gold_price=gold_price,
            labor_cost=labor_cost,
            stone_cost=stone_cost,
            total_cost=total_cost
        )
        
        db.session.add(order)
        db.session.commit()
        
        # Add initial status
        status = OrderStatus(
            order_id=order.id,
            status='pending',
            notes='Đơn hàng được tạo bởi khách hàng',
            created_by=current_user.id
        )
        db.session.add(status)
        db.session.commit()
        
        flash('Đơn hàng đã được tạo thành công')
        return redirect(url_for('dashboard'))
    
    designs = DesignTemplate.query.all()
    gold_price = GoldPrice.query.order_by(GoldPrice.date_updated.desc()).first()
    return render_template('new_order.html', designs=designs, gold_price=gold_price)

@app.route('/admin')
@login_required
def admin():
    if current_user.role != 'admin':
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    orders = Order.query.all()
    designs = DesignTemplate.query.all()
    gold_price = GoldPrice.query.order_by(GoldPrice.date_updated.desc()).first()
    
    return render_template('admin.html', orders=orders, designs=designs, gold_price=gold_price)

@app.route('/order/<int:order_id>')
@login_required
def view_order(order_id):
    order = Order.query.get_or_404(order_id)
    
    # Kiểm tra quyền truy cập: admin, nhân viên hoặc khách hàng đã đặt đơn này
    if current_user.role not in ['admin', 'sales_staff'] and current_user.id != order.customer_id:
        flash('Bạn không có quyền xem đơn hàng này')
        return redirect(url_for('dashboard'))
    
    # Lấy lịch sử trạng thái của đơn hàng
    status_history = OrderStatus.query.filter_by(order_id=order_id).order_by(OrderStatus.created_at).all()
    
    return render_template('order_detail.html', order=order, status_history=status_history)

@app.route('/admin/order/<int:order_id>')
@login_required
def admin_view_order(order_id):
    if current_user.role != 'admin':
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    order = Order.query.get_or_404(order_id)
    users = User.query.all()
    
    return render_template('admin_order_detail.html', order=order, users=users)

@app.route('/staff/order/<int:order_id>')
@login_required
def staff_view_order(order_id):
    if current_user.role not in ['admin', 'staff']:
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    order = Order.query.get_or_404(order_id)
    status_history = OrderStatus.query.filter_by(order_id=order_id).order_by(OrderStatus.created_at).all()
    
    return render_template('staff_order_detail.html', order=order, status_history=status_history)

@app.route('/staff/order/<int:order_id>/edit', methods=['GET', 'POST'])
@login_required
def staff_edit_order(order_id):
    if current_user.role not in ['admin', 'staff']:
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    order = Order.query.get_or_404(order_id)
    designs = DesignTemplate.query.all()
    
    if request.method == 'POST':
        # Lưu trạng thái cũ để so sánh
        old_status = order.status
        
        # Cập nhật thông tin đơn hàng
        order.weight = float(request.form.get('weight', 0))
        order.gold_price = float(request.form.get('gold_price', 0))
        order.status = request.form.get('status')
        
        design_type = request.form.get('design_type')
        
        if design_type == 'template':
            design_id = request.form.get('design_template_id')
            if design_id:
                design = DesignTemplate.query.get(design_id)
                order.design_template_id = design.id
                order.labor_cost = design.labor_cost
                order.stone_cost = design.stone_cost
                order.custom_design_desc = None
            else:
                order.design_template_id = None
        else:  # custom design
            order.design_template_id = None
            order.custom_design_desc = request.form.get('custom_design_desc')
            order.labor_cost = float(request.form.get('labor_cost', 0))
            order.stone_cost = float(request.form.get('stone_cost', 0))
        
        # Cập nhật tổng chi phí
        gold_cost = order.gold_price * order.weight
        order.total_cost = gold_cost + order.labor_cost + order.stone_cost
        
        # Lưu thay đổi vào database
        db.session.commit()
        
        # Nếu trạng thái thay đổi, thêm vào lịch sử trạng thái
        if old_status != order.status:
            status_note = request.form.get('status_note', '')
            status_entry = OrderStatus(
                order_id=order.id,
                status=order.status,
                notes=status_note,
                created_by=current_user.id
            )
            db.session.add(status_entry)
            db.session.commit()
        
        flash('Đơn hàng đã được cập nhật thành công')
        return redirect(url_for('staff_view_order', order_id=order.id))
    
    return render_template('staff_edit_order.html', order=order, designs=designs)

@app.route('/staff/order/<int:order_id>/update-status', methods=['POST'])
@login_required
def staff_update_order_status(order_id):
    if current_user.role not in ['admin', 'staff']:
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    order = Order.query.get_or_404(order_id)
    new_status = request.form.get('status')
    notes = request.form.get('note', '')
    
    # Update order status
    old_status = order.status
    order.status = new_status
    db.session.commit()
    
    # Add status history entry
    status_entry = OrderStatus(
        order_id=order.id,
        status=new_status,
        notes=notes,
        created_by=current_user.id
    )
    db.session.add(status_entry)
    db.session.commit()
    
    flash(f'Trạng thái đơn hàng đã được cập nhật từ {old_status} thành {new_status}')
    return redirect(url_for('staff_view_order', order_id=order.id))

@app.route('/staff/order/<int:order_id>/send-email', methods=['GET', 'POST'])
@login_required
def send_order_email(order_id):
    if current_user.role not in ['admin', 'staff']:
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    order = Order.query.get_or_404(order_id)
    
    if request.method == 'POST':
        recipient = request.form.get('recipient')
        subject = request.form.get('subject')
        content = request.form.get('content')
        
        # Ở đây, bạn có thể tích hợp hệ thống gửi email thực sự
        # Ví dụ: sử dụng Flask-Mail để gửi email
        # Nhưng trong ví dụ này, chúng ta sẽ giả định email đã được gửi
        
        # Ghi lại hoạt động gửi email trong lịch sử trạng thái
        note = f"Đã gửi email với tiêu đề: {subject}"
        status_entry = OrderStatus(
            order_id=order.id,
            status=order.status,  # Giữ nguyên trạng thái hiện tại
            notes=note,
            created_by=current_user.id
        )
        db.session.add(status_entry)
        db.session.commit()
        
        flash(f'Email đã được gửi thành công đến {recipient}')
        return redirect(url_for('staff_view_order', order_id=order.id))
    
    return render_template('staff_send_email.html', order=order)

@app.route('/admin/order/<int:order_id>/update_status', methods=['POST'])
@login_required
def update_order_status(order_id):
    if current_user.role != 'admin':
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    order = Order.query.get_or_404(order_id)
    new_status = request.form.get('status')
    notes = request.form.get('note', '')
    
    # Update order status
    old_status = order.status
    order.status = new_status
    db.session.commit()
    
    # Add status history entry
    status_entry = OrderStatus(
        order_id=order.id,
        status=new_status,
        notes=notes,
        created_by=current_user.id
    )
    db.session.add(status_entry)
    db.session.commit()
    
    flash(f'Trạng thái đơn hàng đã được cập nhật từ {old_status} thành {new_status}')
    return redirect(url_for('admin_view_order', order_id=order_id))

@app.route('/admin/order/<int:order_id>/add_note', methods=['POST'])
@login_required
def add_order_note(order_id):
    if current_user.role != 'admin':
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    order = Order.query.get_or_404(order_id)
    note_content = request.form.get('note', '')
    
    if note_content.strip():
        note = OrderNote(
            order_id=order.id,
            staff_id=current_user.id,
            content=note_content
        )
        db.session.add(note)
        db.session.commit()
        flash('Ghi chú đã được thêm vào đơn hàng')
    else:
        flash('Ghi chú không được để trống')
    
    return redirect(url_for('admin_view_order', order_id=order_id))

@app.route('/admin/gold_price', methods=['POST'])
@login_required
def update_gold_price():
    if current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    price = float(request.form['price'])
    gold_price = GoldPrice(price_per_gram=price)
    db.session.add(gold_price)
    db.session.commit()
    
    flash('Gold price updated successfully')
    return redirect(url_for('admin'))

@app.route('/admin/design', methods=['POST'])
@login_required
def add_design():
    if current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    name = request.form['name']
    description = request.form['description']
    labor_cost = float(request.form['labor_cost'])
    stone_cost = float(request.form.get('stone_cost', 0))

    image_file = request.files.get('image')
    image_filename = None
    if image_file and image_file.filename:
        import os
        from werkzeug.utils import secure_filename
        uploads_dir = os.path.join(app.root_path, 'static', 'uploads')
        os.makedirs(uploads_dir, exist_ok=True)
        image_filename = secure_filename(image_file.filename)
        image_path = os.path.join(uploads_dir, image_filename)
        image_file.save(image_path)

    design = DesignTemplate(
        name=name,
        description=description,
        image=image_filename,
        labor_cost=labor_cost,
        stone_cost=stone_cost
    )
    db.session.add(design)
    db.session.commit()

    flash('Mẫu thiết kế đã được thêm thành công')
    return redirect(url_for('admin'))

@app.route('/admin/design/<int:design_id>')
@login_required
def view_design(design_id):
    if current_user.role != 'admin':
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    design = DesignTemplate.query.get_or_404(design_id)
    return render_template('design_detail.html', design=design)

@app.route('/design/<int:design_id>')
def design_detail(design_id):
    design = DesignTemplate.query.get_or_404(design_id)
    # Lấy các mẫu thiết kế khác để hiển thị trong phần "Mẫu thiết kế tương tự"
    related_designs = DesignTemplate.query.filter(DesignTemplate.id != design_id).limit(6).all()
    
    return render_template('customer_design_detail.html', design=design, related_designs=related_designs)

@app.route('/admin/design/<int:design_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_design(design_id):
    if current_user.role != 'admin':
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    design = DesignTemplate.query.get_or_404(design_id)
    
    if request.method == 'POST':
        design.name = request.form['name']
        design.description = request.form['description']
        design.labor_cost = float(request.form['labor_cost'])
        design.stone_cost = float(request.form['stone_cost'])
        
        # Kiểm tra nếu người dùng muốn xóa ảnh hiện tại
        if request.form.get('remove_image') == '1':
            if design.image:
                import os
                # Xóa file ảnh cũ nếu tồn tại
                try:
                    os.remove(os.path.join(app.root_path, 'static', 'uploads', design.image))
                except:
                    pass  # Bỏ qua nếu không tìm thấy file để xóa
            design.image = None
        
        # Kiểm tra nếu có ảnh mới được tải lên
        image_file = request.files.get('image')
        if image_file and image_file.filename:
            import os
            from werkzeug.utils import secure_filename
            
            # Xóa file ảnh cũ nếu tồn tại
            if design.image:
                try:
                    os.remove(os.path.join(app.root_path, 'static', 'uploads', design.image))
                except:
                    pass  # Bỏ qua nếu không tìm thấy file để xóa
            
            # Lưu file ảnh mới
            uploads_dir = os.path.join(app.root_path, 'static', 'uploads')
            os.makedirs(uploads_dir, exist_ok=True)
            image_filename = secure_filename(image_file.filename)
            image_path = os.path.join(uploads_dir, image_filename)
            image_file.save(image_path)
            design.image = image_filename
        
        db.session.commit()
        flash('Mẫu thiết kế đã được cập nhật thành công')
        return redirect(url_for('view_design', design_id=design.id))
    
    return render_template('edit_design.html', design=design)

@app.route('/admin/design/<int:design_id>/delete', methods=['POST'])
@login_required
def delete_design(design_id):
    if current_user.role != 'admin':
        return jsonify({'success': False, 'message': 'Access denied'}), 403
    
    design = DesignTemplate.query.get_or_404(design_id)
    
    # Kiểm tra xem mẫu thiết kế này có đang được sử dụng trong đơn hàng nào không
    orders_using_design = Order.query.filter_by(design_template_id=design_id).count()
    if orders_using_design > 0:
        return jsonify({
            'success': False, 
            'message': f'Không thể xóa vì mẫu thiết kế này đang được sử dụng trong {orders_using_design} đơn hàng'
        })
    
    try:
        # Xóa file ảnh nếu có
        if design.image:
            import os
            try:
                os.remove(os.path.join(app.root_path, 'static', 'uploads', design.image))
            except:
                pass  # Bỏ qua nếu không tìm thấy file để xóa
        
        db.session.delete(design)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Mẫu thiết kế đã được xóa thành công'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'Lỗi: {str(e)}'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Create admin user if not exists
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
        # create staff user if not exists
        staff = User.query.filter_by(username='staff').first()
        if not staff:
            staff = User(
                username='staff',
                email='staff@jewelry.com',
                password_hash=generate_password_hash('staff123'),
                role='staff'
            )
            db.session.add(staff)
            db.session.commit()

    app.run(debug=True)
