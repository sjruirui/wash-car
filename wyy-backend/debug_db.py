#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
调试数据库连接和套餐数据
"""

from app import create_app, db
from app.models import Package
import traceback

def debug_database():
    """调试数据库连接和数据"""
    print("🔍 开始数据库调试...")
    print("=" * 60)

    try:
        # 创建应用
        app = create_app()
        print("✅ Flask应用创建成功")

        with app.app_context():
            print("📡 正在连接数据库...")

            # 测试数据库连接
            try:
                from sqlalchemy import text
                with db.engine.connect() as connection:
                    connection.execute(text("SELECT 1"))
                    connection.commit()
                print("✅ 数据库连接成功")
            except Exception as e:
                print(f"❌ 数据库连接失败: {e}")
                return

            # 检查表是否存在
            inspector = db.inspect(db.engine)
            tables = inspector.get_table_names()

            print(f"📋 数据库中的表: {tables}")

            if 'packages' not in tables:
                print("❌ packages表不存在，正在创建...")
                db.create_all()
                print("✅ 数据库表创建完成")
            else:
                print("✅ packages表已存在")

            # 查询套餐数据
            try:
                packages = Package.query.all()
                print(f"📊 packages表中有 {len(packages)} 条记录")

                if len(packages) == 0:
                    print("⚠️  套餐表为空，正在初始化数据...")

                    # 初始化套餐数据
                    packages_data = [
                        {'id': 1, 'name': '基础套餐', 'duration': 30, 'price': 38.00},
                        {'id': 2, 'name': '精致套餐', 'duration': 45, 'price': 58.00},
                        {'id': 3, 'name': '豪华套餐', 'duration': 60, 'price': 88.00},
                        {'id': 4, 'name': '定制套餐', 'duration': 90, 'price': 128.00},
                        {'id': 5, 'name': '全家桶套餐', 'duration': 120, 'price': 168.00}
                    ]

                    for package_data in packages_data:
                        package = Package(
                            id=package_data['id'],
                            name=package_data['name'],
                            duration=package_data['duration'],
                            price=package_data['price']
                        )
                        db.session.add(package)

                    db.session.commit()
                    print("✅ 套餐数据初始化完成")

                    # 重新查询
                    packages = Package.query.all()
                    print(f"📊 初始化后packages表中有 {len(packages)} 条记录")

                # 显示所有套餐
                print("\n📋 套餐列表:")
                for package in packages:
                    print(f"  {package.id}. {package.name} - ¥{package.price} ({package.duration}分钟)")

                # 测试API响应格式
                print("\n🧪 测试API响应格式:")
                response_data = {
                    'success': True,
                    'data': [package.to_dict() for package in packages]
                }
                print(f"响应数据: {response_data}")

            except Exception as e:
                print(f"❌ 查询套餐数据失败: {e}")
                traceback.print_exc()

    except Exception as e:
        print(f"❌ 调试过程出错: {e}")
        traceback.print_exc()

if __name__ == '__main__':
    debug_database()
