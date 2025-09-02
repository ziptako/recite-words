"""学习记录数据模型"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
from enum import Enum


class StudyStatus(str, Enum):
    """学习状态枚举"""
    NEW = "new"  # 新单词
    LEARNING = "learning"  # 学习中
    REVIEWING = "reviewing"  # 复习中
    MASTERED = "mastered"  # 已掌握


class StudyType(str, Enum):
    """学习类型枚举"""
    RECOGNITION = "recognition"  # 认识
    SPELLING = "spelling"  # 拼写
    LISTENING = "listening"  # 听力
    SPEAKING = "speaking"  # 口语


class StudyRecord(BaseModel):
    """学习记录基础模型"""
    id: Optional[int] = None
    user_id: int
    word_id: int
    study_type: StudyType
    is_correct: bool
    study_time: datetime
    response_time: Optional[float] = None  # 响应时间（秒）
    created_at: Optional[datetime] = None


class StudyRecordCreate(BaseModel):
    """创建学习记录请求模型"""
    word_id: int
    study_type: StudyType
    is_correct: bool
    response_time: Optional[float] = None


class UserWordProgress(BaseModel):
    """用户单词学习进度模型"""
    id: Optional[int] = None
    user_id: int
    word_id: int
    status: StudyStatus
    correct_count: int = 0
    incorrect_count: int = 0
    last_studied: Optional[datetime] = None
    next_review: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class UserWordProgressCreate(BaseModel):
    """创建用户单词进度请求模型"""
    word_id: int
    status: StudyStatus = StudyStatus.NEW


class UserWordProgressUpdate(BaseModel):
    """更新用户单词进度请求模型"""
    status: Optional[StudyStatus] = None
    correct_count: Optional[int] = None
    incorrect_count: Optional[int] = None
    last_studied: Optional[datetime] = None
    next_review: Optional[datetime] = None


class StudyStatistics(BaseModel):
    """学习统计模型"""
    total_words: int
    new_words: int
    learning_words: int
    reviewing_words: int
    mastered_words: int
    today_studied: int
    streak_days: int
    accuracy_rate: float