"""学习记录业务逻辑服务"""
from typing import List, Optional
from datetime import datetime, timedelta
from ..models.study_record import (
    StudyRecord, StudyRecordCreate, UserWordProgress, 
    UserWordProgressCreate, UserWordProgressUpdate, 
    StudyStatistics, StudyStatus, StudyType
)
from .word_service import WordService


class StudyService:
    """学习服务类"""
    
    # 模拟数据库存储
    _study_records_db: List[StudyRecord] = []
    _user_word_progress_db: List[UserWordProgress] = []
    _next_record_id = 1
    _next_progress_id = 1
    
    @classmethod
    async def create_study_record(cls, user_id: int, record_create: StudyRecordCreate) -> StudyRecord:
        """创建学习记录"""
        # 验证单词是否存在
        word = await WordService.get_word_by_id(record_create.word_id)
        if not word:
            raise ValueError("单词不存在")
        
        # 创建学习记录
        study_record = StudyRecord(
            id=cls._next_record_id,
            user_id=user_id,
            word_id=record_create.word_id,
            study_type=record_create.study_type,
            is_correct=record_create.is_correct,
            response_time=record_create.response_time,
            study_time=datetime.now(),
            created_at=datetime.now()
        )
        
        cls._study_records_db.append(study_record)
        cls._next_record_id += 1
        
        # 更新用户单词进度
        await cls._update_word_progress_from_record(user_id, record_create)
        
        return study_record
    
    @classmethod
    async def get_user_study_records(
        cls,
        user_id: int,
        skip: int = 0,
        limit: int = 20,
        study_type: Optional[StudyType] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[StudyRecord]:
        """获取用户学习记录"""
        filtered_records = [
            record for record in cls._study_records_db 
            if record.user_id == user_id
        ]
        
        # 应用筛选条件
        if study_type:
            filtered_records = [r for r in filtered_records if r.study_type == study_type]
        
        if start_date:
            filtered_records = [r for r in filtered_records if r.study_time >= start_date]
        
        if end_date:
            filtered_records = [r for r in filtered_records if r.study_time <= end_date]
        
        # 按时间倒序排列
        filtered_records.sort(key=lambda x: x.study_time, reverse=True)
        
        return filtered_records[skip:skip + limit]
    
    @classmethod
    async def create_user_word_progress(cls, user_id: int, progress_create: UserWordProgressCreate) -> UserWordProgress:
        """创建用户单词学习进度"""
        # 验证单词是否存在
        word = await WordService.get_word_by_id(progress_create.word_id)
        if not word:
            raise ValueError("单词不存在")
        
        # 检查是否已存在该用户和单词的进度记录
        existing_progress = await cls._get_user_word_progress(user_id, progress_create.word_id)
        if existing_progress:
            raise ValueError("该单词的学习进度已存在")
        
        # 创建进度记录
        progress = UserWordProgress(
            id=cls._next_progress_id,
            user_id=user_id,
            word_id=progress_create.word_id,
            status=progress_create.status,
            correct_count=0,
            incorrect_count=0,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        cls._user_word_progress_db.append(progress)
        cls._next_progress_id += 1
        
        return progress
    
    @classmethod
    async def get_user_word_progress(
        cls,
        user_id: int,
        skip: int = 0,
        limit: int = 20,
        status: Optional[StudyStatus] = None
    ) -> List[UserWordProgress]:
        """获取用户单词学习进度"""
        filtered_progress = [
            progress for progress in cls._user_word_progress_db 
            if progress.user_id == user_id
        ]
        
        if status:
            filtered_progress = [p for p in filtered_progress if p.status == status]
        
        # 按更新时间倒序排列
        filtered_progress.sort(key=lambda x: x.updated_at or datetime.min, reverse=True)
        
        return filtered_progress[skip:skip + limit]
    
    @classmethod
    async def _get_user_word_progress(cls, user_id: int, word_id: int) -> Optional[UserWordProgress]:
        """获取特定用户和单词的学习进度（内部使用）"""
        for progress in cls._user_word_progress_db:
            if progress.user_id == user_id and progress.word_id == word_id:
                return progress
        return None
    
    @classmethod
    async def update_user_word_progress(
        cls, 
        user_id: int, 
        word_id: int, 
        progress_update: UserWordProgressUpdate
    ) -> Optional[UserWordProgress]:
        """更新用户单词学习进度"""
        progress = await cls._get_user_word_progress(user_id, word_id)
        if not progress:
            return None
        
        # 更新进度信息
        update_data = progress_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(progress, field, value)
        
        progress.updated_at = datetime.now()
        return progress
    
    @classmethod
    async def _update_word_progress_from_record(cls, user_id: int, record: StudyRecordCreate):
        """根据学习记录更新单词进度"""
        progress = await cls._get_user_word_progress(user_id, record.word_id)
        
        if not progress:
            # 如果不存在进度记录，创建一个
            progress_create = UserWordProgressCreate(
                word_id=record.word_id,
                status=StudyStatus.LEARNING
            )
            progress = await cls.create_user_word_progress(user_id, progress_create)
        
        # 更新统计信息
        if record.is_correct:
            progress.correct_count += 1
        else:
            progress.incorrect_count += 1
        
        progress.last_studied = datetime.now()
        
        # 根据正确率更新学习状态
        total_attempts = progress.correct_count + progress.incorrect_count
        if total_attempts >= 5:  # 至少学习5次后才判断掌握程度
            accuracy = progress.correct_count / total_attempts
            if accuracy >= 0.8 and progress.correct_count >= 3:
                progress.status = StudyStatus.MASTERED
                progress.next_review = datetime.now() + timedelta(days=7)  # 7天后复习
            elif accuracy >= 0.6:
                progress.status = StudyStatus.REVIEWING
                progress.next_review = datetime.now() + timedelta(days=3)  # 3天后复习
            else:
                progress.status = StudyStatus.LEARNING
                progress.next_review = datetime.now() + timedelta(days=1)  # 1天后复习
        else:
            progress.next_review = datetime.now() + timedelta(hours=4)  # 4小时后复习
        
        progress.updated_at = datetime.now()
    
    @classmethod
    async def get_user_study_statistics(cls, user_id: int) -> StudyStatistics:
        """获取用户学习统计信息"""
        user_progress = [
            progress for progress in cls._user_word_progress_db 
            if progress.user_id == user_id
        ]
        
        total_words = len(user_progress)
        new_words = len([p for p in user_progress if p.status == StudyStatus.NEW])
        learning_words = len([p for p in user_progress if p.status == StudyStatus.LEARNING])
        reviewing_words = len([p for p in user_progress if p.status == StudyStatus.REVIEWING])
        mastered_words = len([p for p in user_progress if p.status == StudyStatus.MASTERED])
        
        # 计算今日学习数量
        today = datetime.now().date()
        today_records = [
            record for record in cls._study_records_db 
            if record.user_id == user_id and record.study_time.date() == today
        ]
        today_studied = len(set(record.word_id for record in today_records))
        
        # 计算连续学习天数
        streak_days = await cls._calculate_streak_days(user_id)
        
        # 计算准确率
        user_records = [
            record for record in cls._study_records_db 
            if record.user_id == user_id
        ]
        if user_records:
            correct_records = len([r for r in user_records if r.is_correct])
            accuracy_rate = correct_records / len(user_records)
        else:
            accuracy_rate = 0.0
        
        return StudyStatistics(
            total_words=total_words,
            new_words=new_words,
            learning_words=learning_words,
            reviewing_words=reviewing_words,
            mastered_words=mastered_words,
            today_studied=today_studied,
            streak_days=streak_days,
            accuracy_rate=round(accuracy_rate, 2)
        )
    
    @classmethod
    async def _calculate_streak_days(cls, user_id: int) -> int:
        """计算连续学习天数"""
        user_records = [
            record for record in cls._study_records_db 
            if record.user_id == user_id
        ]
        
        if not user_records:
            return 0
        
        # 获取所有学习日期
        study_dates = set(record.study_time.date() for record in user_records)
        study_dates = sorted(study_dates, reverse=True)
        
        if not study_dates:
            return 0
        
        # 计算连续天数
        streak = 0
        current_date = datetime.now().date()
        
        for date in study_dates:
            if date == current_date or date == current_date - timedelta(days=streak):
                streak += 1
                current_date = date
            else:
                break
        
        return streak
    
    @classmethod
    async def get_words_for_review(cls, user_id: int, limit: int = 20) -> List[UserWordProgress]:
        """获取需要复习的单词"""
        now = datetime.now()
        review_words = [
            progress for progress in cls._user_word_progress_db 
            if (progress.user_id == user_id and 
                progress.next_review and 
                progress.next_review <= now and
                progress.status != StudyStatus.NEW)
        ]
        
        # 按复习时间排序
        review_words.sort(key=lambda x: x.next_review or datetime.min)
        
        return review_words[:limit]
    
    @classmethod
    async def start_study_session(cls, user_id: int, word_count: int) -> dict:
        """开始学习会话"""
        # 获取需要学习的单词（优先复习，然后是新单词）
        review_words = await cls.get_words_for_review(user_id, word_count // 2)
        
        remaining_count = word_count - len(review_words)
        learning_words = []
        if remaining_count > 0:
            # 获取新单词或学习中的单词
            learning_words = await cls.get_user_word_progress(
                user_id, 
                limit=remaining_count,
                status=StudyStatus.LEARNING
            )
            
            if len(learning_words) < remaining_count:
                # 如果学习中的单词不够，添加新单词
                new_words_needed = remaining_count - len(learning_words)
                # 这里应该从单词库中随机选择新单词，简化处理
                pass
        
        session_words = review_words + learning_words
        
        return {
            "session_id": f"session_{user_id}_{int(datetime.now().timestamp())}",
            "words": session_words[:word_count],
            "total_count": len(session_words[:word_count]),
            "review_count": len(review_words),
            "learning_count": len(session_words) - len(review_words)
        }
    
    @classmethod
    async def complete_study_session(cls, user_id: int, session_data: dict) -> dict:
        """完成学习会话"""
        # 处理会话结果
        results = session_data.get("results", [])
        
        total_words = len(results)
        correct_count = len([r for r in results if r.get("is_correct", False)])
        
        # 创建学习记录
        for result in results:
            record_create = StudyRecordCreate(
                word_id=result["word_id"],
                study_type=StudyType(result.get("study_type", "recognition")),
                is_correct=result.get("is_correct", False),
                response_time=result.get("response_time")
            )
            await cls.create_study_record(user_id, record_create)
        
        return {
            "session_completed": True,
            "total_words": total_words,
            "correct_count": correct_count,
            "accuracy": round(correct_count / total_words, 2) if total_words > 0 else 0,
            "session_time": session_data.get("session_time", 0)
        }