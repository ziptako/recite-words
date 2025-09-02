"""单词业务逻辑服务"""
from typing import List, Optional
from datetime import datetime
import random
from ..models.word import Word, WordCreate, WordUpdate, WordList, DifficultyLevel, WordType


class WordService:
    """单词服务类"""
    
    # 模拟数据库存储
    _words_db: List[Word] = []
    _next_id = 1
    
    @classmethod
    async def create_word(cls, word_create: WordCreate) -> Word:
        """创建新单词"""
        # 检查单词是否已存在
        if await cls._get_word_by_text(word_create.word):
            raise ValueError("单词已存在")
        
        # 创建单词
        word = Word(
            id=cls._next_id,
            word=word_create.word,
            pronunciation=word_create.pronunciation,
            definition=word_create.definition,
            chinese_meaning=word_create.chinese_meaning,
            word_type=word_create.word_type,
            difficulty_level=word_create.difficulty_level,
            example_sentence=word_create.example_sentence,
            example_translation=word_create.example_translation,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        cls._words_db.append(word)
        cls._next_id += 1
        
        return word
    
    @classmethod
    async def get_words(
        cls, 
        skip: int = 0, 
        limit: int = 20,
        difficulty: Optional[DifficultyLevel] = None,
        word_type: Optional[WordType] = None,
        search: Optional[str] = None
    ) -> WordList:
        """获取单词列表"""
        filtered_words = cls._words_db.copy()
        
        # 应用筛选条件
        if difficulty:
            filtered_words = [w for w in filtered_words if w.difficulty_level == difficulty]
        
        if word_type:
            filtered_words = [w for w in filtered_words if w.word_type == word_type]
        
        if search:
            search_lower = search.lower()
            filtered_words = [
                w for w in filtered_words 
                if (search_lower in w.word.lower() or 
                    search_lower in w.chinese_meaning.lower() or 
                    search_lower in w.definition.lower())
            ]
        
        total = len(filtered_words)
        words_slice = filtered_words[skip:skip + limit]
        
        return WordList(
            words=words_slice,
            total=total,
            page=skip // limit + 1,
            size=len(words_slice)
        )
    
    @classmethod
    async def get_word_by_id(cls, word_id: int) -> Optional[Word]:
        """根据ID获取单词"""
        for word in cls._words_db:
            if word.id == word_id:
                return word
        return None
    
    @classmethod
    async def _get_word_by_text(cls, word_text: str) -> Optional[Word]:
        """根据单词文本获取单词（内部使用）"""
        for word in cls._words_db:
            if word.word.lower() == word_text.lower():
                return word
        return None
    
    @classmethod
    async def update_word(cls, word_id: int, word_update: WordUpdate) -> Optional[Word]:
        """更新单词信息"""
        for i, word in enumerate(cls._words_db):
            if word.id == word_id:
                # 检查单词是否已被其他记录使用
                if word_update.word and word_update.word != word.word:
                    existing_word = await cls._get_word_by_text(word_update.word)
                    if existing_word and existing_word.id != word_id:
                        raise ValueError("单词已存在")
                
                # 更新单词信息
                update_data = word_update.dict(exclude_unset=True)
                for field, value in update_data.items():
                    setattr(word, field, value)
                
                word.updated_at = datetime.now()
                return word
        return None
    
    @classmethod
    async def delete_word(cls, word_id: int) -> bool:
        """删除单词"""
        for i, word in enumerate(cls._words_db):
            if word.id == word_id:
                cls._words_db.pop(i)
                return True
        return False
    
    @classmethod
    async def search_words(cls, keyword: str, limit: int = 10) -> List[Word]:
        """搜索单词"""
        keyword_lower = keyword.lower()
        results = []
        
        for word in cls._words_db:
            if (keyword_lower in word.word.lower() or 
                keyword_lower in word.chinese_meaning.lower() or 
                keyword_lower in word.definition.lower()):
                results.append(word)
                
                if len(results) >= limit:
                    break
        
        return results
    
    @classmethod
    async def get_random_words(
        cls, 
        count: int, 
        difficulty: Optional[DifficultyLevel] = None
    ) -> List[Word]:
        """获取随机单词"""
        available_words = cls._words_db.copy()
        
        if difficulty:
            available_words = [w for w in available_words if w.difficulty_level == difficulty]
        
        if len(available_words) <= count:
            return available_words
        
        return random.sample(available_words, count)
    
    @classmethod
    async def get_words_by_difficulty(cls, difficulty: DifficultyLevel) -> List[Word]:
        """根据难度获取单词"""
        return [word for word in cls._words_db if word.difficulty_level == difficulty]
    
    @classmethod
    async def get_words_by_type(cls, word_type: WordType) -> List[Word]:
        """根据类型获取单词"""
        return [word for word in cls._words_db if word.word_type == word_type]
    
    @classmethod
    async def initialize_sample_words(cls):
        """初始化示例单词数据"""
        if cls._words_db:  # 如果已有数据则不重复初始化
            return
        
        sample_words = [
            WordCreate(
                word="hello",
                pronunciation="/həˈloʊ/",
                definition="used as a greeting or to begin a phone conversation",
                chinese_meaning="你好",
                word_type=WordType.INTERJECTION,
                difficulty_level=DifficultyLevel.EASY,
                example_sentence="Hello, how are you?",
                example_translation="你好，你好吗？"
            ),
            WordCreate(
                word="beautiful",
                pronunciation="/ˈbjuːtɪfl/",
                definition="pleasing the senses or mind aesthetically",
                chinese_meaning="美丽的",
                word_type=WordType.ADJECTIVE,
                difficulty_level=DifficultyLevel.MEDIUM,
                example_sentence="She is a beautiful woman.",
                example_translation="她是一个美丽的女人。"
            ),
            WordCreate(
                word="sophisticated",
                pronunciation="/səˈfɪstɪkeɪtɪd/",
                definition="having great knowledge or experience of the world and social situations",
                chinese_meaning="复杂的，精密的",
                word_type=WordType.ADJECTIVE,
                difficulty_level=DifficultyLevel.HARD,
                example_sentence="He has a sophisticated understanding of art.",
                example_translation="他对艺术有着深刻的理解。"
            )
        ]
        
        for word_create in sample_words:
            await cls.create_word(word_create)