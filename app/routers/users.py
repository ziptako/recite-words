"""用户相关API路由"""
from fastapi import APIRouter, HTTPException
from typing import List
from ..models.user import User, UserCreate, UserUpdate
from ..services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=User)
async def create_user(user: UserCreate):
    """创建新用户"""
    try:
        return await UserService.create_user(user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="创建用户失败")


@router.get("/", response_model=List[User])
async def get_users(skip: int = 0, limit: int = 100):
    """获取用户列表"""
    try:
        return await UserService.get_users(skip=skip, limit=limit)
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="获取用户列表失败")


@router.get("/{user_id}", response_model=User)
async def get_user(user_id: int):
    """根据ID获取用户信息"""
    try:
        user = await UserService.get_user_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="用户不存在")
        return user
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="获取用户信息失败")


@router.put("/{user_id}", response_model=User)
async def update_user(user_id: int, user_update: UserUpdate):
    """更新用户信息"""
    try:
        user = await UserService.update_user(user_id, user_update)
        if not user:
            raise HTTPException(status_code=404, detail="用户不存在")
        return user
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="更新用户信息失败")


@router.delete("/{user_id}")
async def delete_user(user_id: int):
    """删除用户"""
    try:
        success = await UserService.delete_user(user_id)
        if not success:
            raise HTTPException(status_code=404, detail="用户不存在")
        return {"message": "用户删除成功"}
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="删除用户失败")


@router.get("/{user_id}/profile", response_model=User)
async def get_user_profile(user_id: int):
    """获取用户个人资料"""
    try:
        user = await UserService.get_user_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="用户不存在")
        return user
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="获取用户资料失败")