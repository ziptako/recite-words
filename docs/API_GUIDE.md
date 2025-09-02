# API 使用指南

本文档详细介绍了背单词应用 API 的使用方法和示例。

## 🔗 基础信息

- **基础URL**：`http://localhost:8000`
- **API版本**：v1
- **API前缀**：`/api/v1`
- **认证方式**：JWT Bearer Token
- **数据格式**：JSON

## 📋 通用响应格式

### 成功响应

```json
{
  "success": true,
  "message": "操作成功",
  "data": {
    // 具体数据
  }
}
```

### 错误响应

```json
{
  "success": false,
  "message": "错误描述",
  "error_code": "ERROR_CODE",
  "details": {
    // 错误详情
  }
}
```

### 分页响应

```json
{
  "success": true,
  "message": "获取成功",
  "data": [
    // 数据列表
  ],
  "pagination": {
    "total": 100,
    "page": 1,
    "size": 20,
    "pages": 5,
    "has_next": true,
    "has_prev": false
  }
}
```

## 👤 用户管理 API

### 1. 创建用户

**请求**
```http
POST /api/v1/users/
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "secure_password123",
  "full_name": "John Doe"
}
```

**响应**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### 2. 获取用户列表

**请求**
```http
GET /api/v1/users/?skip=0&limit=20
```

**响应**
```json
[
  {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "full_name": "John Doe",
    "is_active": true,
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
]
```

### 3. 获取用户详情

**请求**
```http
GET /api/v1/users/1
```

**响应**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

## 📚 单词管理 API

### 1. 创建单词

**请求**
```http
POST /api/v1/words/
Content-Type: application/json

{
  "word": "beautiful",
  "pronunciation": "/ˈbjuːtɪfl/",
  "definition": "pleasing the senses or mind aesthetically",
  "chinese_meaning": "美丽的",
  "word_type": "adjective",
  "difficulty_level": "medium",
  "example_sentence": "She is a beautiful woman.",
  "example_translation": "她是一个美丽的女人。"
}
```

**响应**
```json
{
  "id": 1,
  "word": "beautiful",
  "pronunciation": "/ˈbjuːtɪfl/",
  "definition": "pleasing the senses or mind aesthetically",
  "chinese_meaning": "美丽的",
  "word_type": "adjective",
  "difficulty_level": "medium",
  "example_sentence": "She is a beautiful woman.",
  "example_translation": "她是一个美丽的女人。",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### 2. 获取单词列表（带筛选）

**请求**
```http
GET /api/v1/words/?skip=0&limit=20&difficulty=medium&word_type=adjective&search=beautiful
```

**响应**
```json
{
  "words": [
    {
      "id": 1,
      "word": "beautiful",
      "pronunciation": "/ˈbjuːtɪfl/",
      "definition": "pleasing the senses or mind aesthetically",
      "chinese_meaning": "美丽的",
      "word_type": "adjective",
      "difficulty_level": "medium",
      "example_sentence": "She is a beautiful woman.",
      "example_translation": "她是一个美丽的女人。",
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ],
  "total": 1,
  "page": 1,
  "size": 1
}
```

### 3. 搜索单词

**请求**
```http
GET /api/v1/words/search/beautiful?limit=10
```

**响应**
```json
[
  {
    "id": 1,
    "word": "beautiful",
    "pronunciation": "/ˈbjuːtɪfl/",
    "definition": "pleasing the senses or mind aesthetically",
    "chinese_meaning": "美丽的",
    "word_type": "adjective",
    "difficulty_level": "medium",
    "example_sentence": "She is a beautiful woman.",
    "example_translation": "她是一个美丽的女人。",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
]
```

### 4. 获取随机单词

**请求**
```http
GET /api/v1/words/random/5?difficulty=medium
```

**响应**
```json
[
  {
    "id": 1,
    "word": "beautiful",
    "pronunciation": "/ˈbjuːtɪfl/",
    "definition": "pleasing the senses or mind aesthetically",
    "chinese_meaning": "美丽的",
    "word_type": "adjective",
    "difficulty_level": "medium",
    "example_sentence": "She is a beautiful woman.",
    "example_translation": "她是一个美丽的女人。",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
]
```

## 📖 学习系统 API

### 1. 创建学习记录

**请求**
```http
POST /api/v1/study/records?user_id=1
Content-Type: application/json

{
  "word_id": 1,
  "study_type": "recognition",
  "is_correct": true,
  "response_time": 2.5
}
```

**响应**
```json
{
  "id": 1,
  "user_id": 1,
  "word_id": 1,
  "study_type": "recognition",
  "is_correct": true,
  "response_time": 2.5,
  "study_time": "2024-01-01T00:00:00Z",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### 2. 获取学习统计

**请求**
```http
GET /api/v1/study/statistics/1
```

**响应**
```json
{
  "total_words": 100,
  "new_words": 20,
  "learning_words": 30,
  "reviewing_words": 25,
  "mastered_words": 25,
  "today_studied": 10,
  "streak_days": 7,
  "accuracy_rate": 0.85
}
```

### 3. 开始学习会话

**请求**
```http
POST /api/v1/study/session/1?word_count=10
```

**响应**
```json
{
  "session_id": "session_1_1704067200",
  "words": [
    {
      "id": 1,
      "user_id": 1,
      "word_id": 1,
      "status": "learning",
      "correct_count": 2,
      "incorrect_count": 1,
      "last_studied": "2024-01-01T00:00:00Z",
      "next_review": "2024-01-02T00:00:00Z",
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ],
  "total_count": 10,
  "review_count": 5,
  "learning_count": 5
}
```

### 4. 完成学习会话

**请求**
```http
POST /api/v1/study/session/1/complete
Content-Type: application/json

{
  "session_id": "session_1_1704067200",
  "results": [
    {
      "word_id": 1,
      "study_type": "recognition",
      "is_correct": true,
      "response_time": 2.5
    },
    {
      "word_id": 2,
      "study_type": "recognition",
      "is_correct": false,
      "response_time": 5.0
    }
  ],
  "session_time": 300
}
```

**响应**
```json
{
  "session_completed": true,
  "total_words": 10,
  "correct_count": 8,
  "accuracy": 0.8,
  "session_time": 300
}
```

## 🔍 查询参数说明

### 分页参数

- `skip`：跳过的记录数（默认：0）
- `limit`：返回的记录数（默认：20，最大：100）

### 单词筛选参数

- `difficulty`：难度等级（`easy`, `medium`, `hard`）
- `word_type`：单词类型（`noun`, `verb`, `adjective`, `adverb`, `preposition`, `conjunction`, `interjection`）
- `search`：搜索关键词

### 学习记录筛选参数

- `study_type`：学习类型（`recognition`, `spelling`, `listening`, `speaking`）
- `start_date`：开始日期（ISO 8601 格式）
- `end_date`：结束日期（ISO 8601 格式）

### 学习进度筛选参数

- `status`：学习状态（`new`, `learning`, `reviewing`, `mastered`）

## 🚨 错误代码说明

| 错误代码 | HTTP状态码 | 描述 |
|---------|-----------|------|
| `USER_NOT_FOUND` | 404 | 用户不存在 |
| `USER_ALREADY_EXISTS` | 400 | 用户已存在 |
| `WORD_NOT_FOUND` | 404 | 单词不存在 |
| `WORD_ALREADY_EXISTS` | 400 | 单词已存在 |
| `INVALID_CREDENTIALS` | 401 | 认证失败 |
| `PERMISSION_DENIED` | 403 | 权限不足 |
| `VALIDATION_ERROR` | 422 | 数据验证失败 |
| `INTERNAL_ERROR` | 500 | 服务器内部错误 |

## 📝 使用示例

### Python 示例

```python
import requests

# 基础URL
base_url = "http://localhost:8000/api/v1"

# 创建用户
user_data = {
    "username": "john_doe",
    "email": "john@example.com",
    "password": "secure_password123",
    "full_name": "John Doe"
}

response = requests.post(f"{base_url}/users/", json=user_data)
user = response.json()
print(f"Created user: {user['username']}")

# 获取单词列表
response = requests.get(f"{base_url}/words/?limit=10&difficulty=medium")
words = response.json()
print(f"Found {len(words['words'])} words")

# 创建学习记录
study_data = {
    "word_id": 1,
    "study_type": "recognition",
    "is_correct": True,
    "response_time": 2.5
}

response = requests.post(f"{base_url}/study/records?user_id=1", json=study_data)
study_record = response.json()
print(f"Created study record: {study_record['id']}")
```

### JavaScript 示例

```javascript
const baseUrl = 'http://localhost:8000/api/v1';

// 创建用户
async function createUser() {
  const userData = {
    username: 'john_doe',
    email: 'john@example.com',
    password: 'secure_password123',
    full_name: 'John Doe'
  };

  const response = await fetch(`${baseUrl}/users/`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(userData)
  });

  const user = await response.json();
  console.log('Created user:', user.username);
}

// 获取单词列表
async function getWords() {
  const response = await fetch(`${baseUrl}/words/?limit=10&difficulty=medium`);
  const words = await response.json();
  console.log('Found words:', words.words.length);
}

// 创建学习记录
async function createStudyRecord() {
  const studyData = {
    word_id: 1,
    study_type: 'recognition',
    is_correct: true,
    response_time: 2.5
  };

  const response = await fetch(`${baseUrl}/study/records?user_id=1`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(studyData)
  });

  const studyRecord = await response.json();
  console.log('Created study record:', studyRecord.id);
}
```

## 🔧 开发和测试

### 使用 curl 测试

```bash
# 健康检查
curl -X GET "http://localhost:8000/health"

# 创建用户
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "test_user",
    "email": "test@example.com",
    "password": "test_password",
    "full_name": "Test User"
  }'

# 获取单词列表
curl -X GET "http://localhost:8000/api/v1/words/?limit=5"

# 搜索单词
curl -X GET "http://localhost:8000/api/v1/words/search/hello?limit=5"
```

### 使用 HTTPie 测试

```bash
# 安装 HTTPie
pip install httpie

# 健康检查
http GET localhost:8000/health

# 创建用户
http POST localhost:8000/api/v1/users/ \
  username=test_user \
  email=test@example.com \
  password=test_password \
  full_name="Test User"

# 获取单词列表
http GET localhost:8000/api/v1/words/ limit==5 difficulty==medium

# 创建学习记录
http POST localhost:8000/api/v1/study/records user_id==1 \
  word_id:=1 \
  study_type=recognition \
  is_correct:=true \
  response_time:=2.5
```

## 📚 更多资源

- **Swagger UI**：http://localhost:8000/docs
- **ReDoc**：http://localhost:8000/redoc
- **OpenAPI JSON**：http://localhost:8000/openapi.json
- **项目仓库**：[GitHub Repository](https://github.com/your-username/recite-words)
- **问题反馈**：[GitHub Issues](https://github.com/your-username/recite-words/issues)