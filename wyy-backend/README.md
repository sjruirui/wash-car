# 洗车预约系统后端

这是一个基于 Flask 的洗车预约系统后端 API。

## 环境要求

- Python 3.8+
- MySQL 5.7+

## 安装依赖

```bash
pip install -r requirements.txt
```

## 数据库配置

数据库配置存储在 `config.json` 文件中：

```json
{
  "mysql": {
    "MYSQL_HOST": "8.148.85.137",
    "MYSQL_PORT": "3306",
    "MYSQL_USER": "Ruiui",
    "MYSQL_PASSWORD": "123456",
    "MYSQL_DATABASE": "xiche"
  }
}
```

## 运行数据库连接测试

进入 tests 目录并运行测试程序：

```bash
cd tests
python test_db_connection.py
```

测试程序将启动一个 Flask 服务器，默认运行在 http://localhost:5000

### 测试接口

- `GET /` - 主页，显示可用的测试接口
- `GET /test_connection` - 测试数据库连接
- `GET /db_info` - 查看数据库配置信息（密码已隐藏）

## 项目结构

```
wyy-backend/
├── app/                    # 主要应用代码
├── tests/                  # 测试文件
│   └── test_db_connection.py  # 数据库连接测试
├── config.json            # 数据库配置文件
├── requirements.txt       # Python 依赖
├── run.py                # 应用启动文件
└── README.md             # 项目说明
```
