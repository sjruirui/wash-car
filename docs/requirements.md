这份详细的设计文档旨在为你提供一个清晰的开发蓝图。它包含了系统架构、数据库建模、API 接口设计以及逻辑校验规则，确保在开发过程中逻辑严密且符合你的服务器部署需求。

---

# 线上洗车预约系统 - 详细设计文档

## 1. 项目概述
本系统是一个基于 **Vue 3 (前端)** + **Flask (后端)** + **MySQL (数据库)** 的轻量级预约平台。系统部署于远程服务器 `8.148.85.137`，旨在为用户提供便捷的洗车套餐选择及预约管理服务。

## 2. 数据库设计 (MySQL)
数据库名称：`xiche`

### 2.1 用户表 (`users`)
| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| `id` | INT | Primary Key, Auto_Increment | 用户唯一标识 |
| `username` | VARCHAR(50) | NOT NULL | 用户姓名 |
| `password` | VARCHAR(255) | NOT NULL | 加密存储的密码 |
| `gender` | ENUM('男', '女', '保密') | DEFAULT '保密' | 性别 |
| `phone` | VARCHAR(11) | UNIQUE | 11位手机号 |
| `email` | VARCHAR(100) | UNIQUE | 邮箱地址 |

### 2.2 套餐表 (`packages`)
| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| `id` | INT | Primary Key | 套餐ID |
| `name` | VARCHAR(50) | NOT NULL | 基础/精致/豪华/定制/全家桶 |
| `duration` | INT | NOT NULL | 服务时长（分钟） |
| `price` | DECIMAL(10, 2) | NOT NULL | 套餐价格 |

### 2.3 订单表 (`orders`)
| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| `id` | INT | Primary Key, Auto_Increment | 订单ID |
| `user_id` | INT | Foreign Key (users.id) | 关联用户 |
| `package_name` | VARCHAR(50) | NOT NULL | 下单时的套餐名 |
| `price` | DECIMAL(10, 2) | NOT NULL | 下单时的成交价格 |
| `appoint_time` | DATETIME | NOT NULL | 用户预约的服务时间 |
| `location` | VARCHAR(255) | NOT NULL | 格式：广州-**区-**** |
| `status` | ENUM('已预约', '已完成') | DEFAULT '已预约' | 订单状态 |
| `create_time` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 订单创建时间 |

---

## 3. 核心业务逻辑与校验规则

### 3.1 格式校验 (Regex)
*   **手机号校验**：必须满足正则表达式 `^1[3-9]\d{9}$`（11位数字，1开头）。
*   **邮箱校验**：必须满足正则表达式 `^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$`。
*   **触发时机**：用户注册、用户登录（若使用该项）、修改个人信息。

### 3.2 预约逻辑
*   **地点生成**：前端提供三个级联选择器（城市：广州 -> 行政区 -> 具体街道/大厦）。
*   **时间选择**：用户只能选择当前时间点之后的时段。
*   **数据一致性**：下单时需快照记录当前的套餐价格，防止未来套餐调价影响历史订单记录。

### 3.3 状态管理
*   **流程**：默认状态为“已预约”。
*   **修改权限**：用户进入订单中心，点击“确认完成”按钮，状态变更为“已完成”。
*   **删除权限**：用户可物理删除或逻辑删除订单记录（建议逻辑删除，即标记 `is_deleted=1`）。

---

## 4. API 接口设计 (Flask)
后端基础 URL: `http://8.148.85.137:5000/api`

### 4.1 用户模块
*   `POST /register`: 用户注册（含手机/邮箱格式校验）。
*   `POST /login`: 用户登录（返回 JWT Token）。
*   `GET /user/profile`: 获取当前用户信息。
*   `PUT /user/profile`: 修改用户信息（验证手机/邮箱唯一性及格式）。

### 4.2 套餐与预约模块
*   `GET /packages`: 获取所有洗车套餐信息。
*   `POST /orders`: 创建预约订单。
*   `GET /orders`: 获取当前用户的所有订单列表。
*   `PUT /orders/<id>/status`: 改变订单状态（已预约 -> 已完成）。
*   `DELETE /orders/<id>`: 删除订单。

---

## 5. 前端页面结构 (Vue 3 + Element Plus)

### 5.1 页面清单
1.  **登录/注册页**：双表单切换，包含正则实时校验提示。
2.  **首页/套餐展示页**：以卡片形式展示 5 种套餐（基础、精致、豪华、定制、全家桶）。
3.  **预约表单页**：
    *   选择器：选择已有的套餐。
    *   日期时间选择器 (DateTimePicker)：选择服务时间。
    *   级联选择器 (Cascader)：选择“广州-**区-****”地点。
4.  **个人中心/订单页**：
    *   用户信息展示与编辑入口。
    *   订单列表卡片：展示订单ID、创建时间、地点、状态等，提供“确认完成”和“删除”按钮。

---

## 6. 技术实现细节 (后端部署配置)

### 6.1 数据库连接配置 (flask_sqlalchemy)
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://Ruiui:123456@8.148.85.137:3306/xiche'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
```

### 6.2 跨域处理 (CORS)
由于前后端分离，需要在 Flask 中配置 CORS 以允许 Vue 3 前端访问：
```python
from flask_cors import CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})
```

---

## 7. 开发路线建议
1.  **第一步**：在 `8.148.85.137` 上执行 SQL 脚本初始化数据库表。
2.  **第二步**：编写 Flask 注册登录 API，并在后端实现正则校验函数。
3.  **第三步**：使用 Vue 3 搭建基础框架，对接登录接口。
4.  **第四步**：开发预约功能，注意地点字符串的拼接逻辑。
5.  **第五步**：开发订单管理功能，实现状态流转和删除逻辑。

