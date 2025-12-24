import json
import pymysql
from flask import Flask, jsonify
import os

# 创建 Flask 应用
app = Flask(__name__)

def get_db_config():
    """从 config.json 读取数据库配置"""
    try:
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config.json')
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
            return config.get('mysql', {})
    except Exception as e:
        print(f"读取配置文件失败: {e}")
        return {}

def test_db_connection():
    """测试数据库连接"""
    config = get_db_config()

    if not config:
        return False, "无法读取数据库配置"

    try:
        connection = pymysql.connect(
            host=config.get('MYSQL_HOST'),
            port=int(config.get('MYSQL_PORT', 3306)),
            user=config.get('MYSQL_USER'),
            password=config.get('MYSQL_PASSWORD'),
            database=config.get('MYSQL_DATABASE'),
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )

        with connection.cursor() as cursor:
            cursor.execute("SELECT 1 as test")
            result = cursor.fetchone()

        connection.close()
        return True, f"数据库连接成功！测试查询结果: {result}"

    except pymysql.Error as e:
        return False, f"数据库连接失败: {str(e)}"
    except Exception as e:
        return False, f"连接测试出错: {str(e)}"

@app.route('/')
def index():
    """首页"""
    return jsonify({
        "message": "洗车预约系统 - 数据库连接测试",
        "endpoints": {
            "/test_connection": "测试数据库连接",
            "/db_info": "显示数据库配置信息"
        }
    })

@app.route('/test_connection')
def test_connection():
    """测试数据库连接路由"""
    success, message = test_db_connection()
    return jsonify({
        "success": success,
        "message": message,
        "timestamp": "2025-01-15"  # 可以替换为实际时间戳
    })

@app.route('/db_info')
def db_info():
    """显示数据库配置信息（不显示密码）"""
    config = get_db_config()
    if config:
        # 不显示密码
        safe_config = config.copy()
        safe_config['MYSQL_PASSWORD'] = '***'
        return jsonify({
            "config_loaded": True,
            "database_config": safe_config
        })
    else:
        return jsonify({
            "config_loaded": False,
            "error": "无法读取数据库配置"
        })

if __name__ == '__main__':
    print("启动数据库连接测试服务器...")
    print("访问 http://localhost:5000 查看测试页面")
    print("访问 http://localhost:5000/test_connection 测试数据库连接")

    # 测试连接
    success, message = test_db_connection()
    print(f"数据库连接测试: {'成功' if success else '失败'}")
    print(f"详细信息: {message}")

    app.run(debug=True, port=5000)
