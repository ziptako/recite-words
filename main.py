"""背单词应用主入口文件"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import get_settings
from app.routers import users, words, study
from app.services.word_service import WordService

# 获取应用设置
settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI):
    """应用生命周期管理"""
    # 启动时初始化
    print("🚀 启动背单词应用...")
    
    # 初始化示例数据
    await WordService.initialize_sample_words()
    print("📚 示例单词数据初始化完成")
    
    yield
    
    # 关闭时清理
    print("👋 关闭背单词应用...")


# 创建FastAPI应用实例
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=settings.app_description,
    lifespan=lifespan
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_allowed_origins_list(),
    allow_credentials=True,
    allow_methods=settings.get_allowed_methods_list(),
    allow_headers=settings.get_allowed_headers_list(),
)

# 注册路由
app.include_router(users.router, prefix="/api/v1")
app.include_router(words.router, prefix="/api/v1")
app.include_router(study.router, prefix="/api/v1")


@app.get("/")
async def root():
    """根路径，返回API信息"""
    return {
        "message": "欢迎使用背单词API",
        "app_name": settings.app_name,
        "version": settings.app_version,
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {
        "status": "healthy",
        "timestamp": "2024-01-01T00:00:00Z",
        "version": settings.app_version
    }


@app.get("/api/v1/info")
async def api_info():
    """API信息接口"""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "description": settings.app_description,
        "endpoints": {
            "users": "/api/v1/users",
            "words": "/api/v1/words",
            "study": "/api/v1/study"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
