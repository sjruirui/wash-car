from . import db
from datetime import datetime
import bcrypt

class User(db.Model):
    """用户模型"""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    gender = db.Column(db.Enum('男', '女', '保密'), default='保密')
    phone = db.Column(db.String(11), unique=True)
    email = db.Column(db.String(100), unique=True)

    def __init__(self, username, password, gender='保密', phone=None, email=None):
        self.username = username
        self.set_password(password)
        self.gender = gender
        self.phone = phone
        self.email = email

    def set_password(self, password):
        """设置加密密码"""
        self.password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password):
        """验证密码"""
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))

    def to_dict(self):
        """转换为字典格式（不包含密码）"""
        return {
            'id': self.id,
            'username': self.username,
            'gender': self.gender,
            'phone': self.phone,
            'email': self.email
        }


class Package(db.Model):
    """套餐模型"""
    __tablename__ = 'packages'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    duration = db.Column(db.Integer, nullable=False)  # 服务时长（分钟）
    price = db.Column(db.Numeric(10, 2), nullable=False)  # 套餐价格

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'duration': self.duration,
            'price': float(self.price)
        }


class Order(db.Model):
    """订单模型"""
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    package_name = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    appoint_time = db.Column(db.DateTime, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    status = db.Column(db.Enum('已预约', '已完成'), default='已预约')
    create_time = db.Column(db.TIMESTAMP, default=datetime.utcnow)

    # 关联用户
    user = db.relationship('User', backref=db.backref('orders', lazy=True))

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'package_name': self.package_name,
            'price': float(self.price),
            'appoint_time': self.appoint_time.strftime('%Y-%m-%d %H:%M:%S'),
            'location': self.location,
            'status': self.status,
            'create_time': self.create_time.strftime('%Y-%m-%d %H:%M:%S') if self.create_time else None
        }
