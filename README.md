# 背单词应用 API 服务

一个基于 FastAPI 构建的背单词应用后端服务，提供用户管理、单词管理和学习记录等功能。

## 🚀 功能特性

- **用户管理**：用户注册、登录、个人资料管理
- **单词管理**：单词增删改查、分类筛选、搜索功能
- **学习系统**：学习记录、进度跟踪、复习提醒
- **统计分析**：学习统计、准确率分析、连续学习天数
- **API文档**：自动生成的 Swagger/OpenAPI 文档

## 📋 技术栈

- **框架**：FastAPI 0.116.1
- **Python**：3.12.7+
- **认证**：JWT Token (PyJWT)
- **密码加密**：bcrypt + passlib
- **数据验证**：Pydantic
- **API文档**：Swagger UI / ReDoc
- **开发工具**：uvicorn, black, isort, pytest
- **环境管理**：Conda/Miniconda

## 📁 项目结构

```
recite-words/
├── app/                    # 应用主目录
│   ├── __init__.py
│   ├── core/              # 核心配置
│   │   ├── __init__.py
│   │   ├── config.py      # 应用配置
│   │   └── database.py    # 数据库配置
│   ├── models/            # 数据模型
│   │   ├── __init__.py
│   │   ├── user.py        # 用户模型
│   │   ├── word.py        # 单词模型
│   │   └── study_record.py # 学习记录模型
│   ├── routers/           # API路由
│   │   ├── __init__.py
│   │   ├── users.py       # 用户相关API
│   │   ├── words.py       # 单词相关API
│   │   └── study.py       # 学习相关API
│   ├── services/          # 业务逻辑
│   │   ├── __init__.py
│   │   ├── user_service.py
│   │   ├── word_service.py
│   │   └── study_service.py
│   ├── schemas/           # 数据验证模式
│   │   ├── __init__.py
│   │   └── responses.py   # 响应模式
│   └── utils/             # 工具函数
│       ├── __init__.py
│       └── security.py    # 安全相关工具
├── main.py                # 应用入口
├── pyproject.toml         # 项目配置
├── .env.example           # 环境变量示例
└── README.md              # 项目文档
```

## 🛠️ 安装和运行

### 环境要求

- **Python**: 3.12.7 或更高版本
- **Conda**: 24.9.2 或更高版本（推荐使用 Miniconda）
- **操作系统**: Windows 10/11, macOS 10.15+, Linux

### 1. 克隆项目

```bash
git clone <repository-url>
cd recite-words
```

### 2. 创建并激活 Conda 环境

```bash
# 创建新的 conda 环境
conda create -n recite-words python=3.12.7

# 激活环境
conda activate recite-words
```

### 3. 安装依赖包

```bash
# 安装项目依赖
pip install -r requirements.txt
```

### 主要依赖包版本

| 包名 | 版本 | 用途 |
|------|------|------|
| fastapi | 0.116.1 | Web 框架 |
| uvicorn | 0.35.0 | ASGI 服务器 |
| pydantic | latest | 数据验证 |
| PyJWT | latest | JWT 认证 |
| bcrypt | latest | 密码加密 |
| passlib | 1.7.4 | 密码哈希 |
| python-dotenv | latest | 环境变量管理 |
| email-validator | 2.3.0 | 邮箱验证 |
| pydantic-settings | latest | 配置管理 |
| dnspython | 2.7.0 | DNS 解析 |
| PyYAML | 6.0.2 | YAML 解析 |

### 4. 配置环境变量

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，修改相关配置
# Windows 用户可以使用 notepad .env
# macOS/Linux 用户可以使用 nano .env 或 vim .env
```

### 5. 验证环境配置

```bash
# 检查 Python 版本
python --version

# 检查已安装的包
pip list

# 验证 FastAPI 安装
python -c "import fastapi; print(f'FastAPI version: {fastapi.__version__}')"
```

### 6. 运行应用

```bash
# 确保在 recite-words conda 环境中
conda activate recite-words

# 开发模式运行
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 或直接运行主文件
python main.py

# 生产模式运行
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 5. 访问应用

- **API文档（Swagger）**：http://localhost:8000/docs
- **API文档（ReDoc）**：http://localhost:8000/redoc
- **健康检查**：http://localhost:8000/health
- **API信息**：http://localhost:8000/api/v1/info

## 📚 API 接口

### 用户管理 (`/api/v1/users`)

- `POST /users/` - 创建用户
- `GET /users/` - 获取用户列表
- `GET /users/{user_id}` - 获取用户详情
- `PUT /users/{user_id}` - 更新用户信息
- `DELETE /users/{user_id}` - 删除用户
- `GET /users/{user_id}/profile` - 获取用户资料

### 单词管理 (`/api/v1/words`)

- `POST /words/` - 创建单词
- `GET /words/` - 获取单词列表（支持筛选和搜索）
- `GET /words/{word_id}` - 获取单词详情
- `PUT /words/{word_id}` - 更新单词信息
- `DELETE /words/{word_id}` - 删除单词
- `GET /words/search/{keyword}` - 搜索单词
- `GET /words/random/{count}` - 获取随机单词

### 学习系统 (`/api/v1/study`)

- `POST /study/records` - 创建学习记录
- `GET /study/records/{user_id}` - 获取用户学习记录
- `POST /study/progress` - 创建学习进度
- `GET /study/progress/{user_id}` - 获取学习进度
- `PUT /study/progress/{user_id}/{word_id}` - 更新学习进度
- `GET /study/statistics/{user_id}` - 获取学习统计
- `GET /study/review/{user_id}` - 获取复习单词
- `POST /study/session/{user_id}` - 开始学习会话
- `POST /study/session/{user_id}/complete` - 完成学习会话

## 🔧 开发工具

### 代码格式化

```bash
    # 格式化代码
    black .
    
    # 排序导入
    isort .
    
    # 代码检查
    flake8 .
```

### 运行测试

```bash
    # 安装开发依赖
    uv pip install -e ".[dev]"
    
    # 运行测试
    pytest
    
    # 运行测试并生成覆盖率报告
    pytest --cov=app
```

## 📝 数据模型

### 用户模型

- 用户基本信息（用户名、邮箱、全名）
- 账户状态管理
- 密码安全存储

### 单词模型

- 单词基本信息（单词、发音、释义、中文含义）
- 单词分类（词性、难度等级）
- 例句和翻译

### 学习记录模型

- 学习记录（用户、单词、学习类型、正确性）
- 学习进度（学习状态、正确次数、错误次数）
- 复习计划（下次复习时间）

## 🚀 部署

### Docker 部署

```dockerfile
# Dockerfile 示例
FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install -e .

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 生产环境配置

1. 设置安全的 `SECRET_KEY`
2. 配置真实的数据库连接
3. 启用 HTTPS
4. 配置日志记录
5. 设置适当的 CORS 策略

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 项目 Issues：[GitHub Issues](https://github.com/ziptako/recite-words/issues)
- 邮箱：zipang0218@gamil.com

## 🙏 致谢

感谢所有为这个项目做出贡献的开发者和用户！