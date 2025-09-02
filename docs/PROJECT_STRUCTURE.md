# 项目结构说明

本文档详细介绍了背单词应用 FastAPI 项目的目录结构和各个模块的功能。

## 📁 项目目录结构

```
recite-words/
├── app/                          # 应用主目录
│   ├── __init__.py              # 包初始化文件
│   ├── core/                    # 核心配置模块
│   │   ├── __init__.py
│   │   ├── config.py           # 应用配置设置
│   │   └── database.py         # 数据库配置和连接
│   ├── models/                  # 数据模型
│   │   ├── __init__.py
│   │   ├── user.py             # 用户数据模型
│   │   ├── word.py             # 单词数据模型
│   │   └── study_record.py     # 学习记录数据模型
│   ├── routers/                 # API 路由
│   │   ├── __init__.py
│   │   ├── users.py            # 用户相关路由
│   │   ├── words.py            # 单词相关路由
│   │   └── study.py            # 学习相关路由
│   ├── services/                # 业务逻辑服务
│   │   ├── __init__.py
│   │   ├── user_service.py     # 用户业务逻辑
│   │   ├── word_service.py     # 单词业务逻辑
│   │   └── study_service.py    # 学习业务逻辑
│   ├── schemas/                 # 响应模式
│   │   ├── __init__.py
│   │   └── responses.py        # API 响应模式
│   └── utils/                   # 工具模块
│       ├── __init__.py
│       └── security.py         # 安全相关工具
├── docs/                        # 项目文档
│   ├── API_GUIDE.md            # API 使用指南
│   └── PROJECT_STRUCTURE.md    # 项目结构说明（本文档）
├── tests/                       # 测试文件（待创建）
│   ├── __init__.py
│   ├── test_users.py
│   ├── test_words.py
│   └── test_study.py
├── .env.example                 # 环境变量示例文件
├── .gitignore                   # Git 忽略文件配置
├── main.py                      # 应用入口文件
├── pyproject.toml              # 项目配置和依赖管理
└── README.md                   # 项目说明文档
```

## 📋 模块详细说明

### 🏗️ 核心模块 (app/core/)

#### config.py
- **功能**：应用配置管理
- **主要内容**：
  - `Settings` 类：包含所有应用配置项
  - 环境变量读取和验证
  - 数据库、JWT、CORS 等配置
  - 分页、学习、文件上传等业务配置

#### database.py
- **功能**：数据库连接和会话管理
- **主要内容**：
  - 数据库引擎配置
  - 会话工厂创建
  - 数据库依赖注入
  - 内存存储类（用于演示）

### 📊 数据模型 (app/models/)

#### user.py
- **功能**：用户相关数据模型
- **主要模型**：
  - `User`：用户基础信息
  - `UserCreate`：用户创建模型
  - `UserUpdate`：用户更新模型
  - `UserProfile`：用户个人资料

#### word.py
- **功能**：单词相关数据模型
- **主要模型**：
  - `Word`：单词基础信息
  - `WordCreate`：单词创建模型
  - `WordUpdate`：单词更新模型
  - `WordList`：单词列表模型
  - `DifficultyLevel`：难度等级枚举
  - `WordType`：单词类型枚举

#### study_record.py
- **功能**：学习记录相关数据模型
- **主要模型**：
  - `StudyRecord`：学习记录
  - `StudyRecordCreate`：学习记录创建模型
  - `UserWordProgress`：用户单词学习进度
  - `StudyStatistics`：学习统计信息
  - `StudyStatus`：学习状态枚举
  - `StudyType`：学习类型枚举

### 🛣️ 路由模块 (app/routers/)

#### users.py
- **功能**：用户管理 API 路由
- **主要端点**：
  - `POST /users/`：创建用户
  - `GET /users/`：获取用户列表
  - `GET /users/{user_id}`：获取用户详情
  - `PUT /users/{user_id}`：更新用户信息
  - `DELETE /users/{user_id}`：删除用户
  - `GET /users/{user_id}/profile`：获取用户个人资料

#### words.py
- **功能**：单词管理 API 路由
- **主要端点**：
  - `POST /words/`：创建单词
  - `GET /words/`：获取单词列表（支持筛选）
  - `GET /words/{word_id}`：获取单词详情
  - `PUT /words/{word_id}`：更新单词信息
  - `DELETE /words/{word_id}`：删除单词
  - `GET /words/search/{query}`：搜索单词
  - `GET /words/random/{count}`：获取随机单词

#### study.py
- **功能**：学习系统 API 路由
- **主要端点**：
  - `POST /study/records`：创建学习记录
  - `GET /study/records/{user_id}`：获取用户学习记录
  - `POST /study/progress`：创建用户单词学习进度
  - `GET /study/progress/{user_id}`：获取用户学习进度
  - `PUT /study/progress/{progress_id}`：更新学习进度
  - `GET /study/statistics/{user_id}`：获取学习统计
  - `GET /study/review/{user_id}`：获取需要复习的单词
  - `POST /study/session/{user_id}`：开始学习会话
  - `POST /study/session/{user_id}/complete`：完成学习会话

### 🔧 服务模块 (app/services/)

#### user_service.py
- **功能**：用户业务逻辑处理
- **主要方法**：
  - `create_user()`：创建用户
  - `get_user()`：获取用户信息
  - `get_users()`：获取用户列表
  - `update_user()`：更新用户信息
  - `delete_user()`：删除用户
  - `authenticate_user()`：用户认证

#### word_service.py
- **功能**：单词业务逻辑处理
- **主要方法**：
  - `create_word()`：创建单词
  - `get_word()`：获取单词信息
  - `get_words()`：获取单词列表
  - `search_words()`：搜索单词
  - `get_random_words()`：获取随机单词
  - `update_word()`：更新单词信息
  - `delete_word()`：删除单词
  - `initialize_sample_words()`：初始化示例单词

#### study_service.py
- **功能**：学习系统业务逻辑处理
- **主要方法**：
  - `create_study_record()`：创建学习记录
  - `get_user_study_records()`：获取用户学习记录
  - `create_user_word_progress()`：创建学习进度
  - `get_user_word_progress()`：获取学习进度
  - `update_user_word_progress()`：更新学习进度
  - `get_user_statistics()`：获取学习统计
  - `get_words_for_review()`：获取复习单词
  - `start_study_session()`：开始学习会话
  - `complete_study_session()`：完成学习会话

### 📝 响应模式 (app/schemas/)

#### responses.py
- **功能**：定义 API 响应格式
- **主要模型**：
  - `BaseResponse`：基础响应模型
  - `ErrorResponse`：错误响应模型
  - `PaginatedResponse`：分页响应模型
  - `TokenResponse`：令牌响应模型
  - `HealthResponse`：健康检查响应模型

### 🔐 工具模块 (app/utils/)

#### security.py
- **功能**：安全相关工具函数
- **主要功能**：
  - 密码哈希和验证
  - JWT 令牌生成和验证
  - 密码重置令牌处理

### 📄 配置文件

#### .env.example
- **功能**：环境变量配置模板
- **包含配置**：
  - 应用基础配置
  - 数据库连接配置
  - JWT 安全配置
  - CORS 配置
  - 业务逻辑配置

#### pyproject.toml
- **功能**：项目配置和依赖管理
- **主要内容**：
  - 项目元信息
  - 生产依赖包
  - 开发依赖包
  - 工具配置（black、isort、pytest）

#### main.py
- **功能**：应用入口文件
- **主要内容**：
  - FastAPI 应用实例创建
  - 中间件配置
  - 路由注册
  - 应用生命周期管理

## 🏛️ 架构设计原则

### 1. 分层架构

```
┌─────────────────┐
│   API Layer    │  ← 路由层 (routers/)
├─────────────────┤
│ Business Layer  │  ← 业务逻辑层 (services/)
├─────────────────┤
│   Data Layer    │  ← 数据访问层 (models/)
├─────────────────┤
│  Storage Layer  │  ← 存储层 (database)
└─────────────────┘
```

### 2. 依赖注入
- 使用 FastAPI 的依赖注入系统
- 数据库会话通过依赖注入获取
- 服务类实例化通过依赖注入管理

### 3. 关注点分离
- **路由层**：只负责 HTTP 请求处理和响应
- **服务层**：包含所有业务逻辑
- **模型层**：定义数据结构和验证规则
- **工具层**：提供通用功能函数

### 4. 配置管理
- 使用 Pydantic Settings 进行配置管理
- 支持环境变量和配置文件
- 配置验证和类型检查

## 🔄 数据流程

### 典型请求处理流程

```
1. HTTP Request → Router (routers/)
2. Router → Service (services/)
3. Service → Model Validation (models/)
4. Service → Database/Storage (core/database.py)
5. Database → Service
6. Service → Router
7. Router → HTTP Response
```

### 学习系统数据流

```
用户学习 → 创建学习记录 → 更新单词进度 → 计算统计信息
    ↓              ↓              ↓              ↓
学习会话 → StudyRecord → UserWordProgress → StudyStatistics
```

## 🧪 测试策略

### 测试层级
1. **单元测试**：测试各个服务类的方法
2. **集成测试**：测试 API 端点的完整流程
3. **端到端测试**：测试完整的用户场景

### 测试文件组织
```
tests/
├── test_users.py      # 用户相关测试
├── test_words.py      # 单词相关测试
├── test_study.py      # 学习相关测试
├── conftest.py        # 测试配置和夹具
└── utils/             # 测试工具函数
```

## 🚀 部署架构

### 开发环境
```
FastAPI App (main.py) → 内存存储 (MemoryStorage)
```

### 生产环境
```
Nginx → FastAPI App → PostgreSQL/MySQL
  ↓         ↓              ↓
SSL      Gunicorn    数据持久化
```

## 📈 扩展性考虑

### 1. 水平扩展
- 无状态服务设计
- 数据库连接池
- 缓存层支持

### 2. 功能扩展
- 插件化架构
- 事件驱动设计
- 微服务拆分准备

### 3. 性能优化
- 异步处理支持
- 数据库查询优化
- 缓存策略

## 🔧 开发工具配置

### 代码格式化
- **Black**：Python 代码格式化
- **isort**：导入语句排序

### 代码质量
- **Flake8**：代码风格检查
- **Pytest**：单元测试框架

### 开发环境
- **FastAPI**：Web 框架
- **Uvicorn**：ASGI 服务器
- **Pydantic**：数据验证

## 📚 最佳实践

### 1. 代码组织
- 遵循 PEP 8 代码风格
- 使用类型注解
- 编写清晰的文档字符串

### 2. 错误处理
- 统一的异常处理机制
- 详细的错误信息
- 适当的 HTTP 状态码

### 3. 安全性
- 密码哈希存储
- JWT 令牌认证
- 输入数据验证

### 4. 性能
- 数据库查询优化
- 适当的缓存策略
- 异步处理支持

## 🔗 相关文档

- [API 使用指南](./API_GUIDE.md)
- [项目 README](../README.md)
- [FastAPI 官方文档](https://fastapi.tiangolo.com/)
- [Pydantic 官方文档](https://pydantic-docs.helpmanual.io/)