"""API响应模式定义"""
from typing import Generic, TypeVar, List, Optional
from pydantic import BaseModel

T = TypeVar('T')


class BaseResponse(BaseModel, Generic[T]):
    """基础响应模型"""
    success: bool = True
    message: str = "操作成功"
    data: Optional[T] = None


class ErrorResponse(BaseModel):
    """错误响应模型"""
    success: bool = False
    message: str
    error_code: Optional[str] = None
    details: Optional[dict] = None


class PaginatedResponse(BaseModel, Generic[T]):
    """分页响应模型"""
    success: bool = True
    message: str = "获取成功"
    data: List[T]
    pagination: dict
    
    @classmethod
    def create(
        cls,
        data: List[T],
        total: int,
        page: int,
        size: int,
        message: str = "获取成功"
    ):
        """创建分页响应"""
        return cls(
            data=data,
            message=message,
            pagination={
                "total": total,
                "page": page,
                "size": size,
                "pages": (total + size - 1) // size if size > 0 else 0,
                "has_next": page * size < total,
                "has_prev": page > 1
            }
        )


class TokenResponse(BaseModel):
    """令牌响应模型"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user_info: Optional[dict] = None


class HealthResponse(BaseModel):
    """健康检查响应模型"""
    status: str = "healthy"
    timestamp: str
    version: str
    uptime: Optional[str] = None
    database: Optional[str] = None
    cache: Optional[str] = None