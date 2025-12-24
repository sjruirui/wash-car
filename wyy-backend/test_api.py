#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试API端点
"""

from app import create_app
import traceback

def test_api():
    """测试API端点"""
    print("测试Flask API...")
    print("=" * 60)

    try:
        app = create_app()
        print("Flask应用创建成功")

        with app.test_client() as client:
            print("测试 /api/packages 端点...")

            # 测试packages API
            response = client.get('/api/packages')
            print(f"响应状态码: {response.status_code}")

            if response.status_code == 200:
                data = response.get_json()
                print("响应数据:")
                print(f"   success: {data.get('success')}")
                if data.get('success'):
                    packages = data.get('data', [])
                    print(f"   套餐数量: {len(packages)}")
                    for pkg in packages:
                        print(f"   - {pkg['id']}. {pkg['name']} ¥{pkg['price']} ({pkg['duration']}分钟)")
                else:
                    print(f"   错误信息: {data.get('message')}")
            else:
                print(f"API调用失败，状态码: {response.status_code}")
                print(f"响应内容: {response.get_data(as_text=True)}")

    except Exception as e:
        print(f"测试过程出错: {e}")
        traceback.print_exc()

if __name__ == '__main__':
    test_api()
