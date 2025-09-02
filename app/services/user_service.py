"""用户业务逻辑服务"""
from typing import List, Optional
from datetime import datetime

from pydantic import EmailStr

from ..models.user import User, UserCreate, UserUpdate, UserInDB
from ..utils.security import get_password_hash, verify_password


class UserService:
    """用户服务类"""
    
    # 模拟数据库存储
    _users_db: List[UserInDB] = []
    _next_id = 1
    
    @classmethod
    async def create_user(cls, user_create: UserCreate) -> User:
        """创建新用户"""
        # 检查用户名是否已存在
        if await cls._get_user_by_username(user_create.username):
            raise ValueError("用户名已存在")
        
        # 检查邮箱是否已存在
        if await cls._get_user_by_email(user_create.email):
            raise ValueError("邮箱已存在")
        
        # 创建用户
        hashed_password = get_password_hash(user_create.password)
        user_in_db = UserInDB(
            id=cls._next_id,
            username=user_create.username,
            email=user_create.email,
            full_name=user_create.full_name,
            hashed_password=hashed_password,
            is_active=True,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        cls._users_db.append(user_in_db)
        cls._next_id += 1
        
        # 返回不包含密码的用户信息
        return User(
            id=user_in_db.id,
            username=user_in_db.username,
            email=user_in_db.email,
            full_name=user_in_db.full_name,
            is_active=user_in_db.is_active,
            created_at=user_in_db.created_at,
            updated_at=user_in_db.updated_at
        )
    
    @classmethod
    async def get_users(cls, skip: int = 0, limit: int = 100) -> List[User]:
        """获取用户列表"""
        users_slice = cls._users_db[skip:skip + limit]
        return [
            User(
                id=user.id,
                username=user.username,
                email=user.email,
                full_name=user.full_name,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at
            )
            for user in users_slice
        ]
    
    @classmethod
    async def get_user_by_id(cls, user_id: int) -> Optional[User]:
        """根据ID获取用户"""
        for user in cls._users_db:
            if user.id == user_id:
                return User(
                    id=user.id,
                    username=user.username,
                    email=user.email,
                    full_name=user.full_name,
                    is_active=user.is_active,
                    created_at=user.created_at,
                    updated_at=user.updated_at
                )
        return None
    
    @classmethod
    async def _get_user_by_username(cls, username: str) -> Optional[UserInDB]:
        """根据用户名获取用户（内部使用）"""
        for user in cls._users_db:
            if user.username == username:
                return user
        return None
    
    @classmethod
    async def _get_user_by_email(cls, email: EmailStr) -> Optional[UserInDB]:
        """根据邮箱获取用户（内部使用）"""
        for user in cls._users_db:
            if user.email == email:
                return user
        return None
    
    @classmethod
    async def update_user(cls, user_id: int, user_update: UserUpdate) -> Optional[User]:
        """更新用户信息"""
        for i, user in enumerate(cls._users_db):
            if user.id == user_id:
                # 检查用户名是否已被其他用户使用
                if user_update.username and user_update.username != user.username:
                    existing_user = await cls._get_user_by_username(user_update.username)
                    if existing_user and existing_user.id != user_id:
                        raise ValueError("用户名已存在")
                
                # 检查邮箱是否已被其他用户使用
                if user_update.email and user_update.email != user.email:
                    existing_user = await cls._get_user_by_email(user_update.email)
                    if existing_user and existing_user.id != user_id:
                        raise ValueError("邮箱已存在")
                
                # 更新用户信息
                update_data = user_update.dict(exclude_unset=True)
                for field, value in update_data.items():
                    setattr(user, field, value)
                
                user.updated_at = datetime.now()
                
                return User(
                    id=user.id,
                    username=user.username,
                    email=user.email,
                    full_name=user.full_name,
                    is_active=user.is_active,
                    created_at=user.created_at,
                    updated_at=user.updated_at
                )
        return None
    
    @classmethod
    async def delete_user(cls, user_id: int) -> bool:
        """删除用户"""
        for i, user in enumerate(cls._users_db):
            if user.id == user_id:
                cls._users_db.pop(i)
                return True
        return False
    
    @classmethod
    async def authenticate_user(cls, username: str, password: str) -> Optional[User]:
        """用户认证"""
        user = await cls._get_user_by_username(username)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        
        return User(
            id=user.id,
            username=user.username,
            email=user.email,
            full_name=user.full_name,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at
        )