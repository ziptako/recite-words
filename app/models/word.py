"""单词数据模型"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
from enum import Enum


class DifficultyLevel(str, Enum):
    """难度等级枚举"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class WordType(str, Enum):
    """单词类型枚举"""
    NOUN = "noun"
    VERB = "verb"
    ADJECTIVE = "adjective"
    ADVERB = "adverb"
    PREPOSITION = "preposition"
    CONJUNCTION = "conjunction"
    INTERJECTION = "interjection"


class Word(BaseModel):
    """单词基础模型"""
    id: Optional[int] = None
    word: str
    pronunciation: Optional[str] = None
    definition: str
    chinese_meaning: str
    word_type: WordType
    difficulty_level: DifficultyLevel
    example_sentence: Optional[str] = None
    example_translation: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class WordCreate(BaseModel):
    """创建单词请求模型"""
    word: str
    pronunciation: Optional[str] = None
    definition: str
    chinese_meaning: str
    word_type: WordType
    difficulty_level: DifficultyLevel
    example_sentence: Optional[str] = None
    example_translation: Optional[str] = None


class WordUpdate(BaseModel):
    """更新单词请求模型"""
    word: Optional[str] = None
    pronunciation: Optional[str] = None
    definition: Optional[str] = None
    chinese_meaning: Optional[str] = None
    word_type: Optional[WordType] = None
    difficulty_level: Optional[DifficultyLevel] = None
    example_sentence: Optional[str] = None
    example_translation: Optional[str] = None


class WordList(BaseModel):
    """单词列表响应模型"""
    words: List[Word]
    total: int
    page: int
    size: int