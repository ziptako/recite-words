"""数据库配置和初始化模块"""
from typing import AsyncGenerator, Optional
from sqlalchemy import create_engine, pool
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Session
from .config import get_settings

settings = get_settings()


class Base(DeclarativeBase):
    """数据库模型基类"""
    pass


# MySQL数据库引擎（当配置了数据库URL时使用）
engine = None
SessionLocal = None

if settings.database_url:
    engine = create_engine(
        settings.database_url,
        echo=settings.database_echo,
        pool_size=settings.database_pool_size,
        max_overflow=settings.database_max_overflow,
        pool_timeout=settings.database_pool_timeout,
        pool_recycle=settings.database_pool_recycle,
        poolclass=pool.QueuePool
    )
    SessionLocal = sessionmaker(
        bind=engine,
        autocommit=False,
        autoflush=False
    )


def get_db() -> Session:
    """获取数据库会话"""
    if SessionLocal is None:
        raise RuntimeError("数据库未配置，请设置 DATABASE_URL 环境变量")
    
    db = SessionLocal()
    try:
        return db
    except Exception:
        db.rollback()
        db.close()
        raise


def init_db() -> None:
    """初始化数据库表"""
    if engine is None:
        print("⚠️  数据库未配置，跳过数据库初始化")
        return
    
    # 创建所有表
    Base.metadata.create_all(bind=engine)
    print("✅ 数据库表初始化完成")


def close_db() -> None:
    """关闭数据库连接"""
    if engine:
        engine.dispose()
        print("🔌 数据库连接已关闭")


# 内存存储（用于演示，生产环境应使用真实数据库）
class MemoryStorage:
    """内存存储类，用于演示目的"""
    
    def __init__(self):
        self.users = []
        self.words = []
        self.study_records = []
        self.user_word_progress = []
        self._next_user_id = 1
        self._next_word_id = 1
        self._next_record_id = 1
        self._next_progress_id = 1
    
    def get_next_user_id(self) -> int:
        """获取下一个用户ID"""
        user_id = self._next_user_id
        self._next_user_id += 1
        return user_id
    
    def get_next_word_id(self) -> int:
        """获取下一个单词ID"""
        word_id = self._next_word_id
        self._next_word_id += 1
        return word_id
    
    def get_next_record_id(self) -> int:
        """获取下一个记录ID"""
        record_id = self._next_record_id
        self._next_record_id += 1
        return record_id
    
    def get_next_progress_id(self) -> int:
        """获取下一个进度ID"""
        progress_id = self._next_progress_id
        self._next_progress_id += 1
        return progress_id
    
    def clear_all(self) -> None:
        """清空所有数据"""
        self.users.clear()
        self.words.clear()
        self.study_records.clear()
        self.user_word_progress.clear()
        self._next_user_id = 1
        self._next_word_id = 1
        self._next_record_id = 1
        self._next_progress_id = 1


# 全局内存存储实例
memory_storage = MemoryStorage()


def get_memory_storage() -> MemoryStorage:
    """获取内存存储实例"""
    return memory_storage