from pydantic import BaseModel

class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(CategoryCreate):
    id: int

    class Config:
        from_attributes = True

class NewsCreate(BaseModel):
    title: str

class NewsResponse(NewsCreate):
    id: int

    class Config:
        from_attributes = True