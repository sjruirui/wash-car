from app import create_app, db
from app.models import Package

app = create_app()

def init_packages():
    """初始化套餐数据"""
    packages_data = [
        {'id': 1, 'name': '基础套餐', 'duration': 30, 'price': 38.00},
        {'id': 2, 'name': '精致套餐', 'duration': 45, 'price': 58.00},
        {'id': 3, 'name': '豪华套餐', 'duration': 60, 'price': 88.00},
        {'id': 4, 'name': '定制套餐', 'duration': 90, 'price': 128.00},
        {'id': 5, 'name': '全家桶套餐', 'duration': 120, 'price': 168.00}
    ]

    for package_data in packages_data:
        # 检查套餐是否已存在
        existing_package = Package.query.get(package_data['id'])
        if not existing_package:
            package = Package(
                id=package_data['id'],
                name=package_data['name'],
                duration=package_data['duration'],
                price=package_data['price']
            )
            db.session.add(package)

    db.session.commit()
    print("套餐数据初始化完成")

if __name__ == '__main__':
    with app.app_context():
        # 创建所有表（如果不存在）
        db.create_all()
        print("数据库表创建完成")

        # 初始化套餐数据
        init_packages()

    # 启动 Flask 应用
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True  # 生产环境请设置为 False
    )
