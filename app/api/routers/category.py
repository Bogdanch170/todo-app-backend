from fastapi import Depends, APIRouter, status, HTTPException

from app.api.Dependencies import get_category_service
from app.schemas.category import CategoryRead, CategoryCreate, CategoryUpdate
from app.services.category import CategoryNotFoundError, CategoryService


router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryRead])
def read_categories(service: CategoryService = Depends(get_category_service)):
    """Получение списка всех категорий."""
    return service.list_categories()


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate, service: CategoryService = Depends(get_category_service)):
    """Создание новой категории."""
    return service.create_category(payload)


@router.patch("/{category_id}", response_model=CategoryRead)
def update_category(category_id: str,
    payload: CategoryUpdate,
    service: CategoryService = Depends(get_category_service)
    ) -> CategoryRead:
    """Обновить существующую задачу."""
    try:
        return service.update_category(category_id, payload)
    except CategoryNotFoundError: 
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Категория не найдена")

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: str, service: CategoryService = Depends(get_category_service)):
    try:
        return service.delete_category(category_id)
    except CategoryNotFoundError: 
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Категория не найдена")    
