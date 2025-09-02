"""应用配置模块"""
from pydantic_settings import BaseSettings
from typing import Optional, List
from pydantic import field_validator


class Settings(BaseSettings):
    """应用设置类"""
    
    # 应用基本信息
    app_name: str = "Recite Words API"
    app_version: str = "0.1.0"
    app_description: str = "背单词应用API服务"
    
    # 服务器配置
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    
    # MySQL数据库配置
    database_url: Optional[str] = None
    database_echo: bool = False
    
    # MySQL连接池配置
    database_pool_size: int = 5
    database_max_overflow: int = 10
    database_pool_timeout: int = 30
    database_pool_recycle: int = 3600
    
    # JWT配置
    secret_key: str = "your-secret-key-here-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS配置
    allowed_origins: str = "*"
    allowed_methods: str = "*"
    allowed_headers: str = "*"
    
    # 分页配置
    default_page_size: int = 20
    max_page_size: int = 100
    
    # 学习配置
    default_study_words_count: int = 10
    max_study_words_count: int = 50
    
    # 文件上传配置
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    allowed_file_types: str = ".txt,.csv,.json"
    
    def get_allowed_origins_list(self) -> List[str]:
        """获取允许的来源列表"""
        if self.allowed_origins == "*":
            return ["*"]
        return [item.strip() for item in self.allowed_origins.split(',') if item.strip()]
    
    def get_allowed_methods_list(self) -> List[str]:
        """获取允许的方法列表"""
        if self.allowed_methods == "*":
            return ["*"]
        return [item.strip() for item in self.allowed_methods.split(',') if item.strip()]
    
    def get_allowed_headers_list(self) -> List[str]:
        """获取允许的头部列表"""
        if self.allowed_headers == "*":
            return ["*"]
        return [item.strip() for item in self.allowed_headers.split(',') if item.strip()]
    
    def get_allowed_file_types_list(self) -> List[str]:
        """获取允许的文件类型列表"""
        return [item.strip() for item in self.allowed_file_types.split(',') if item.strip()]
    
    # 缓存配置（暂时移除Redis）
    # redis_url: Optional[str] = None
    # cache_expire_seconds: int = 3600
    
    # 日志配置
    log_level: str = "INFO"
    log_file: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# 创建全局设置实例
settings = Settings()


def get_settings() -> Settings:
    """获取应用设置"""
    return settings