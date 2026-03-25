from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from sqlalchemy import select
from schemas import (CategoryCreate, CategoryResponse,
                     NewsCreate, NewsResponse)
from models import Category, News

async def create_category(category: CategoryCreate, db: AsyncSession) -> CategoryResponse:
    db_category = Category(**category.model_dump())
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)
    return CategoryResponse.model_validate(db_category)

async def read_categories(db: AsyncSession) -> list[CategoryResponse]:
    results = await db. execute(select(Category))
    return [CategoryResponse.model_validate(category) for category in results.scalars().all()]

async def read_category(category_id: int, db: AsyncSession) -> CategoryResponse:
    category = await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category Not Found")
    return CategoryResponse.model_validate(category)

async def update_category(category_id: int, category: CategoryCreate, db: AsyncSession) -> CategoryResponse:
    db_category = await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category Not Found")

    for attr, value in category.model_dump().items():
        setattr(db_category, attr, value)
    await db.commit()
    await db.refresh(db_category)
    return CategoryResponse.model_validate(db_category)

async def delete_category(category_id: int, db: AsyncSession) -> CategoryResponse:
    category = await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category Not Found")

    await db.delete(category)
    await db.commit()

    return CategoryResponse.model_validate(category)


async def create_news(news: NewsCreate, db:AsyncSession) -> NewsResponse:
    db_news = News(**news.model_dump())
    db.add(db_news)
    await db.commit()
    await db.refresh(db_news)
    return NewsResponse.model_validate(db_news)

async def read_news(db: AsyncSession) -> list[NewsResponse]:
    results = await db.execute(select(News))
    return [NewsResponse.model_validate(news) for news in results.scalars().all()]

async def read_one_news(news_id: int, db: AsyncSession) -> NewsResponse:
    news = await db.get(News, news_id)

    if not news:
        raise HTTPException(status_code=404, detail="News Not Found")

    return NewsResponse.model_validate(news)


async def update_news(news_id: int, news: NewsCreate, db: AsyncSession) -> NewsResponse:
    db_news = await db.get(News, news_id)
    if not db_news:
        raise HTTPException(status_code=404, detail="News Not Found")

    for attr, value in news.model_dump().items():
        setattr(db_news, attr, value)

    await db.commit()
    await db.refresh(db_news)
    return NewsResponse.model_validate(db_news)

async def delete_news(news_id: int, db: AsyncSession) -> NewsResponse:
    db_news = await db.get(News, news_id)
    if not db_news:
        raise HTTPException(status_code=404, detail="News Not Found")

    await db.delete(db_news)
    await db.commit()

    return NewsResponse.model_validate(db_news)