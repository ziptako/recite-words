"""单词相关API路由"""
from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from ..models.word import Word, WordCreate, WordUpdate, WordList, DifficultyLevel, WordType
from ..services.word_service import WordService

router = APIRouter(prefix="/words", tags=["words"])


@router.post("/", response_model=Word)
async def create_word(word: WordCreate):
    """创建新单词"""
    try:
        return await WordService.create_word(word)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="创建单词失败")


@router.get("/", response_model=WordList)
async def get_words(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(20, ge=1, le=100, description="返回的记录数"),
    difficulty: Optional[DifficultyLevel] = Query(None, description="难度等级筛选"),
    word_type: Optional[WordType] = Query(None, description="单词类型筛选"),
    search: Optional[str] = Query(None, description="搜索关键词")
):
    """获取单词列表"""
    try:
        return await WordService.get_words(
            skip=skip, 
            limit=limit, 
            difficulty=difficulty, 
            word_type=word_type, 
            search=search
        )
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="获取单词列表失败")


@router.get("/{word_id}", response_model=Word)
async def get_word(word_id: int):
    """根据ID获取单词详情"""
    try:
        word = await WordService.get_word_by_id(word_id)
        if not word:
            raise HTTPException(status_code=404, detail="单词不存在")
        return word
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="获取单词详情失败")


@router.put("/{word_id}", response_model=Word)
async def update_word(word_id: int, word_update: WordUpdate):
    """更新单词信息"""
    try:
        word = await WordService.update_word(word_id, word_update)
        if not word:
            raise HTTPException(status_code=404, detail="单词不存在")
        return word
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="更新单词信息失败")


@router.delete("/{word_id}")
async def delete_word(word_id: int):
    """删除单词"""
    try:
        success = await WordService.delete_word(word_id)
        if not success:
            raise HTTPException(status_code=404, detail="单词不存在")
        return {"message": "单词删除成功"}
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="删除单词失败")


@router.get("/search/{keyword}", response_model=List[Word])
async def search_words(keyword: str, limit: int = Query(10, ge=1, le=50)):
    """搜索单词"""
    try:
        return await WordService.search_words(keyword, limit)
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="搜索单词失败")


@router.get("/random/{count}", response_model=List[Word])
async def get_random_words(
    count: int, 
    difficulty: Optional[DifficultyLevel] = Query(None, description="难度等级筛选")
):
    """获取随机单词"""
    try:
        if count > 50:
            raise HTTPException(status_code=400, detail="单次最多获取50个单词")
        return await WordService.get_random_words(count, difficulty)
    except HTTPException:
        raise
    except Exception as e:
        # TODO: 添加日志
        print(e)
        raise HTTPException(status_code=500, detail="获取随机单词失败")