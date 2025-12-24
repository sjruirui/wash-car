from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import json
import os

# 创建 SQLAlchemy 实例
db = SQLAlchemy()

def create_app():
    """应用工厂函数"""
    app = Flask(__name__)

    # 加载配置文件
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    mysql_config = config['mysql']

    # 数据库配置
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"mysql+pymysql://{mysql_config['MYSQL_USER']}:"
        f"{mysql_config['MYSQL_PASSWORD']}@"
        f"{mysql_config['MYSQL_HOST']}:"
        f"{mysql_config['MYSQL_PORT']}/"
        f"{mysql_config['MYSQL_DATABASE']}"
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # JWT 配置
    app.config['SECRET_KEY'] = 'your-secret-key-here'  # 生产环境应该使用环境变量

    # 初始化扩展
    db.init_app(app)

    # 配置 CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # 注册蓝图
    from .routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    return app
