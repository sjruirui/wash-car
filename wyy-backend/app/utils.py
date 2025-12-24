import re
from jose import jwt
from datetime import datetime, timedelta
from flask import current_app

def validate_phone(phone):
    """
    手机号校验
    必须满足正则表达式 ^1[3-9]\\d{9}$（11位数字，1开头）
    """
    if not phone:
        return False, "手机号不能为空"

    pattern = r'^1[3-9]\d{9}$'
    if not re.match(pattern, phone):
        return False, "手机号格式不正确，必须为11位数字，以1开头"

    return True, "手机号格式正确"


def validate_email(email):
    """
    邮箱校验
    必须满足正则表达式 ^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\\.[a-zA-Z0-9-.]+$
    """
    if not email:
        return False, "邮箱不能为空"

    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if not re.match(pattern, email):
        return False, "邮箱格式不正确"

    return True, "邮箱格式正确"


def generate_token(user_id):
    """
    生成 JWT Token
    """
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(days=7),  # 7天过期
        'iat': datetime.utcnow()
    }
    token = jwt.encode(payload, current_app.config['SECRET_KEY'], algorithm='HS256')
    return token


def verify_token(token):
    """
    验证 JWT Token
    """
    try:
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=['HS256'])
        return payload['user_id']
    except jwt.ExpiredSignatureError:
        return None  # Token 已过期
    except jwt.InvalidTokenError:
        return None  # Token 无效


def validate_registration_data(data):
    """
    注册数据校验
    返回 (is_valid, error_message)
    """
    required_fields = ['username', 'password', 'phone', 'email']
    for field in required_fields:
        if field not in data or not data[field]:
            return False, f"{field} 不能为空"

    # 校验手机号
    is_valid_phone, phone_msg = validate_phone(data['phone'])
    if not is_valid_phone:
        return False, phone_msg

    # 校验邮箱
    is_valid_email, email_msg = validate_email(data['email'])
    if not is_valid_email:
        return False, email_msg

    # 校验密码长度
    if len(data['password']) < 6:
        return False, "密码长度不能少于6位"

    return True, "数据校验通过"


def validate_login_data(data):
    """
    登录数据校验
    返回 (is_valid, error_message)
    """
    if 'username' not in data or not data['username']:
        return False, "用户名不能为空"

    if 'password' not in data or not data['password']:
        return False, "密码不能为空"

    return True, "数据校验通过"
