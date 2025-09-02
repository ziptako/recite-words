"""学习记录相关API路由"""
from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime
from ..models.study_record import (
    StudyRecord, StudyRecordCreate, UserWordProgress, 
    UserWordProgressCreate, UserWordProgressUpdate, 
    StudyStatistics, StudyStatus, StudyType
)
from ..services.study_service import StudyService

router = APIRouter(prefix="/study", tags=["study"])


@router.post("/records", response_model=StudyRecord)
async def create_study_record(user_id: int, record: StudyRecordCreate):
    """创建学习记录"""
    try:
        return await StudyService.create_study_record(user_id, record)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="创建学习记录失败")


@router.get("/records/{user_id}", response_model=List[StudyRecord])
async def get_user_study_records(
    user_id: int,
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(20, ge=1, le=100, description="返回的记录数"),
    study_type: Optional[StudyType] = Query(None, description="学习类型筛选"),
    start_date: Optional[datetime] = Query(None, description="开始日期"),
    end_date: Optional[datetime] = Query(None, description="结束日期")
):
    """获取用户学习记录"""
    try:
        return await StudyService.get_user_study_records(
            user_id=user_id,
            skip=skip,
            limit=limit,
            study_type=study_type,
            start_date=start_date,
            end_date=end_date
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail="获取学习记录失败")


@router.post("/progress", response_model=UserWordProgress)
async def create_user_word_progress(user_id: int, progress: UserWordProgressCreate):
    """创建用户单词学习进度"""
    try:
        return await StudyService.create_user_word_progress(user_id, progress)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="创建学习进度失败")


@router.get("/progress/{user_id}", response_model=List[UserWordProgress])
async def get_user_word_progress(
    user_id: int,
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(20, ge=1, le=100, description="返回的记录数"),
    status: Optional[StudyStatus] = Query(None, description="学习状态筛选")
):
    """获取用户单词学习进度"""
    try:
        return await StudyService.get_user_word_progress(
            user_id=user_id,
            skip=skip,
            limit=limit,
            status=status
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail="获取学习进度失败")


@router.put("/progress/{user_id}/{word_id}", response_model=UserWordProgress)
async def update_user_word_progress(
    user_id: int, 
    word_id: int, 
    progress_update: UserWordProgressUpdate
):
    """更新用户单词学习进度"""
    try:
        progress = await StudyService.update_user_word_progress(
            user_id, word_id, progress_update
        )
        if not progress:
            raise HTTPException(status_code=404, detail="学习进度记录不存在")
        return progress
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail="更新学习进度失败")


@router.get("/statistics/{user_id}", response_model=StudyStatistics)
async def get_user_study_statistics(user_id: int):
    """获取用户学习统计信息"""
    try:
        return await StudyService.get_user_study_statistics(user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail="获取学习统计失败")


@router.get("/review/{user_id}", response_model=List[UserWordProgress])
async def get_words_for_review(
    user_id: int,
    limit: int = Query(20, ge=1, le=100, description="返回的记录数")
):
    """获取需要复习的单词"""
    try:
        return await StudyService.get_words_for_review(user_id, limit)
    except Exception as e:
        raise HTTPException(status_code=500, detail="获取复习单词失败")


@router.post("/session/{user_id}")
async def start_study_session(user_id: int, word_count: int = Query(10, ge=1, le=50)):
    """开始学习会话"""
    try:
        return await StudyService.start_study_session(user_id, word_count)
    except Exception as e:
        raise HTTPException(status_code=500, detail="开始学习会话失败")


@router.post("/session/{user_id}/complete")
async def complete_study_session(user_id: int, session_data: dict):
    """完成学习会话"""
    try:
        return await StudyService.complete_study_session(user_id, session_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail="完成学习会话失败")