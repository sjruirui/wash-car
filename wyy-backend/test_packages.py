#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试套餐数据初始化
"""

from app import create_app, db
from app.models import Package

def test_packages():
    """测试套餐数据"""
    app = create_app()

    with app.app_context():
        # 查询所有套餐
        packages = Package.query.all()

        print("当前数据库中的套餐数据：")
        print("-" * 50)

        for package in packages:
            print(f"ID: {package.id}")
            print(f"名称: {package.name}")
            print(f"时长: {package.duration} 分钟")
            print(f"价格: ¥{package.price}")
            print("-" * 30)

        if len(packages) == 0:
            print("警告：数据库中没有套餐数据！")
        elif len(packages) == 5:
            expected_names = ['基础套餐', '精致套餐', '豪华套餐', '定制套餐', '全家桶套餐']
            actual_names = [p.name for p in packages]

            if set(expected_names) == set(actual_names):
                print("✅ 套餐数据完整，五种套餐都已正确添加！")
            else:
                print("❌ 套餐名称不匹配")
                print(f"期望: {expected_names}")
                print(f"实际: {actual_names}")
        else:
            print(f"❌ 套餐数量不正确，期望5个，实际{len(packages)}个")

if __name__ == '__main__':
    test_packages()

