from pydantic import BaseModel, ConfigDict



class CategoryRead(BaseModel):
    """Схема для чтения категорий."""
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    name: str


class Category(BaseModel):
    id: str
    name: str

class CategoryCreate(BaseModel):
    name: str

class CategoryUpdate(BaseModel):
    name: str | None = None