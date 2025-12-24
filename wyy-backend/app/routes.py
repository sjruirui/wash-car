from flask import Blueprint, request, jsonify
from . import db
from .models import User, Package, Order
from .utils import (
    validate_registration_data,
    validate_login_data,
    generate_token,
    verify_token
)

api_bp = Blueprint('api', __name__)

@api_bp.route('/register', methods=['POST'])
def register():
    """
    用户注册 API
    POST /api/register
    请求体: {
        "username": "用户名",
        "password": "密码",
        "phone": "手机号",
        "email": "邮箱",
        "gender": "性别"  // 可选，默认"保密"
    }
    """
    try:
        data = request.get_json()

        # 数据校验
        is_valid, error_msg = validate_registration_data(data)
        if not is_valid:
            return jsonify({'success': False, 'message': error_msg}), 400

        # 检查手机号是否已存在
        if User.query.filter_by(phone=data['phone']).first():
            return jsonify({'success': False, 'message': '手机号已被注册'}), 409

        # 检查邮箱是否已存在
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'success': False, 'message': '邮箱已被注册'}), 409

        # 创建新用户
        gender = data.get('gender', '保密')
        new_user = User(
            username=data['username'],
            password=data['password'],
            gender=gender,
            phone=data['phone'],
            email=data['email']
        )

        db.session.add(new_user)
        db.session.commit()

        # 生成 JWT Token
        token = generate_token(new_user.id)

        return jsonify({
            'success': True,
            'message': '注册成功',
            'data': {
                'user': new_user.to_dict(),
                'token': token
            }
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'注册失败: {str(e)}'}), 500


@api_bp.route('/login', methods=['POST'])
def login():
    """
    用户登录 API
    POST /api/login
    请求体: {
        "username": "用户名",
        "password": "密码"
    }
    """
    try:
        data = request.get_json()

        # 数据校验
        is_valid, error_msg = validate_login_data(data)
        if not is_valid:
            return jsonify({'success': False, 'message': error_msg}), 400

        # 查找用户（通过用户名）
        user = User.query.filter_by(username=data['username']).first()
        if not user:
            return jsonify({'success': False, 'message': '用户名或密码错误'}), 401

        # 验证密码
        if not user.check_password(data['password']):
            return jsonify({'success': False, 'message': '用户名或密码错误'}), 401

        # 生成 JWT Token
        token = generate_token(user.id)

        return jsonify({
            'success': True,
            'message': '登录成功',
            'data': {
                'user': user.to_dict(),
                'token': token
            }
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': f'登录失败: {str(e)}'}), 500


@api_bp.route('/user/profile', methods=['GET'])
def get_user_profile():
    """
    获取当前用户信息
    GET /api/user/profile
    请求头: Authorization: Bearer <token>
    """
    try:
        # 从请求头获取 token
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'message': '缺少认证令牌'}), 401

        token = auth_header.split(' ')[1]
        user_id = verify_token(token)

        if not user_id:
            return jsonify({'success': False, 'message': '无效的认证令牌'}), 401

        # 获取用户信息
        user = User.query.get(user_id)
        if not user:
            return jsonify({'success': False, 'message': '用户不存在'}), 404

        return jsonify({
            'success': True,
            'data': user.to_dict()
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': f'获取用户信息失败: {str(e)}'}), 500


@api_bp.route('/user/profile', methods=['PUT'])
def update_user_profile():
    """
    修改用户信息
    PUT /api/user/profile
    请求头: Authorization: Bearer <token>
    请求体: {
        "username": "新用户名",
        "phone": "新手机号",
        "email": "新邮箱",
        "gender": "新性别"
    }
    """
    try:
        # 从请求头获取 token
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'message': '缺少认证令牌'}), 401

        token = auth_header.split(' ')[1]
        user_id = verify_token(token)

        if not user_id:
            return jsonify({'success': False, 'message': '无效的认证令牌'}), 401

        data = request.get_json()

        # 获取用户信息
        user = User.query.get(user_id)
        if not user:
            return jsonify({'success': False, 'message': '用户不存在'}), 404

        # 更新字段
        if 'username' in data:
            user.username = data['username']

        if 'gender' in data:
            user.gender = data['gender']

        # 更新手机号（需要校验格式和唯一性）
        if 'phone' in data:
            from .utils import validate_phone
            is_valid, msg = validate_phone(data['phone'])
            if not is_valid:
                return jsonify({'success': False, 'message': msg}), 400

            # 检查手机号是否已被其他用户使用
            existing_user = User.query.filter_by(phone=data['phone']).first()
            if existing_user and existing_user.id != user_id:
                return jsonify({'success': False, 'message': '手机号已被其他用户使用'}), 409

            user.phone = data['phone']

        # 更新邮箱（需要校验格式和唯一性）
        if 'email' in data:
            from .utils import validate_email
            is_valid, msg = validate_email(data['email'])
            if not is_valid:
                return jsonify({'success': False, 'message': msg}), 400

            # 检查邮箱是否已被其他用户使用
            existing_user = User.query.filter_by(email=data['email']).first()
            if existing_user and existing_user.id != user_id:
                return jsonify({'success': False, 'message': '邮箱已被其他用户使用'}), 409

            user.email = data['email']

        db.session.commit()

        return jsonify({
            'success': True,
            'message': '用户信息更新成功',
            'data': user.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'更新用户信息失败: {str(e)}'}), 500


@api_bp.route('/user/change-password', methods=['PUT'])
def change_password():
    """
    修改用户密码
    PUT /api/user/change-password
    请求头: Authorization: Bearer <token>
    请求体: {
        "old_password": "旧密码",
        "new_password": "新密码"
    }
    """
    try:
        # 从请求头获取 token
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'message': '缺少认证令牌'}), 401

        token = auth_header.split(' ')[1]
        user_id = verify_token(token)

        if not user_id:
            return jsonify({'success': False, 'message': '无效的认证令牌'}), 401

        data = request.get_json()

        # 验证必填字段
        if 'old_password' not in data or 'new_password' not in data:
            return jsonify({'success': False, 'message': '缺少必要参数'}), 400

        if len(data['new_password']) < 6:
            return jsonify({'success': False, 'message': '新密码长度不能少于6位'}), 400

        # 获取用户信息
        user = User.query.get(user_id)
        if not user:
            return jsonify({'success': False, 'message': '用户不存在'}), 404

        # 验证旧密码
        if not user.check_password(data['old_password']):
            return jsonify({'success': False, 'message': '旧密码错误'}), 400

        # 更新密码
        user.set_password(data['new_password'])
        db.session.commit()

        return jsonify({
            'success': True,
            'message': '密码修改成功'
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'密码修改失败: {str(e)}'}), 500


# ===============================
# 套餐相关 API
# ===============================

@api_bp.route('/packages', methods=['GET'])
def get_packages():
    """
    获取所有洗车套餐信息
    GET /api/packages
    """
    try:
        packages = Package.query.all()
        return jsonify({
            'success': True,
            'data': [package.to_dict() for package in packages]
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': f'获取套餐信息失败: {str(e)}'}), 500


# ===============================
# 订单相关 API
# ===============================

@api_bp.route('/orders', methods=['GET'])
def get_orders():
    """
    获取当前用户的所有订单列表
    GET /api/orders
    请求头: Authorization: Bearer <token>
    """
    try:
        # 从请求头获取 token
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'message': '缺少认证令牌'}), 401

        token = auth_header.split(' ')[1]
        user_id = verify_token(token)

        if not user_id:
            return jsonify({'success': False, 'message': '无效的认证令牌'}), 401

        # 获取用户的订单
        orders = Order.query.filter_by(user_id=user_id).order_by(Order.create_time.desc()).all()

        return jsonify({
            'success': True,
            'data': [order.to_dict() for order in orders]
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': f'获取订单列表失败: {str(e)}'}), 500


@api_bp.route('/orders', methods=['POST'])
def create_order():
    """
    创建预约订单
    POST /api/orders
    请求头: Authorization: Bearer <token>
    请求体: {
        "package_name": "套餐名称",
        "price": 价格,
        "appoint_time": "2024-01-01 10:00:00",
        "location": "广州-天河区-天河路123号"
    }
    """
    try:
        # 从请求头获取 token
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'message': '缺少认证令牌'}), 401

        token = auth_header.split(' ')[1]
        user_id = verify_token(token)

        if not user_id:
            return jsonify({'success': False, 'message': '无效的认证令牌'}), 401

        data = request.get_json()

        # 验证必填字段
        required_fields = ['package_name', 'price', 'appoint_time', 'location']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'success': False, 'message': f'{field} 不能为空'}), 400

        # 验证预约时间不能是过去的时间
        from datetime import datetime
        appoint_time = datetime.fromisoformat(data['appoint_time'].replace('Z', '+00:00'))
        if appoint_time <= datetime.utcnow():
            return jsonify({'success': False, 'message': '预约时间不能是过去的时间'}), 400

        # 创建订单
        new_order = Order(
            user_id=user_id,
            package_name=data['package_name'],
            price=data['price'],
            appoint_time=appoint_time,
            location=data['location']
        )

        db.session.add(new_order)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': '预约订单创建成功',
            'data': new_order.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'创建订单失败: {str(e)}'}), 500


@api_bp.route('/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    """
    改变订单状态（已预约 -> 已完成）
    PUT /api/orders/<id>/status
    请求头: Authorization: Bearer <token>
    请求体: {
        "status": "已完成"
    }
    """
    try:
        # 从请求头获取 token
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'message': '缺少认证令牌'}), 401

        token = auth_header.split(' ')[1]
        user_id = verify_token(token)

        if not user_id:
            return jsonify({'success': False, 'message': '无效的认证令牌'}), 401

        data = request.get_json()

        if 'status' not in data or data['status'] not in ['已预约', '已完成']:
            return jsonify({'success': False, 'message': '无效的状态值'}), 400

        # 查找订单
        order = Order.query.filter_by(id=order_id, user_id=user_id).first()
        if not order:
            return jsonify({'success': False, 'message': '订单不存在'}), 404

        # 更新状态
        order.status = data['status']
        db.session.commit()

        return jsonify({
            'success': True,
            'message': '订单状态更新成功',
            'data': order.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'更新订单状态失败: {str(e)}'}), 500


@api_bp.route('/orders/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    """
    删除订单
    DELETE /api/orders/<id>
    请求头: Authorization: Bearer <token>
    """
    try:
        # 从请求头获取 token
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'success': False, 'message': '缺少认证令牌'}), 401

        token = auth_header.split(' ')[1]
        user_id = verify_token(token)

        if not user_id:
            return jsonify({'success': False, 'message': '无效的认证令牌'}), 401

        # 查找订单
        order = Order.query.filter_by(id=order_id, user_id=user_id).first()
        if not order:
            return jsonify({'success': False, 'message': '订单不存在'}), 404

        # 删除订单
        db.session.delete(order)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': '订单删除成功'
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'删除订单失败: {str(e)}'}), 500
