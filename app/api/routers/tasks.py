from fastapi import Depends, APIRouter, status, HTTPException

from app.api.Dependencies import get_task_service
from app.schemas.task import TaskRead, TaskUpdate, TaskCreate
from app.services.task import TaskNotFoundError, TaskService


router = APIRouter(prefix="/tasks", tags=["tasks"])



@router.get("", response_model=list[TaskRead])
def get_tasks(service: TaskService = Depends(get_task_service)) -> list[TaskRead]:
    """Получение списка всех задач."""
    return service.list_task()

@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, service: TaskService = Depends(get_task_service)) -> TaskRead:
    """Создание новой задачи."""
    return service.create_task(payload)


@router.patch("/{task_id}", response_model=TaskRead)
def update_task(task_id: str, payload: TaskUpdate, service: TaskService = Depends(get_task_service)):
    """Обновить существующую задачу."""
    try:
        return service.update_task(task_id, payload)
    except TaskNotFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Задача не найдена")


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str, service: TaskService = Depends(get_task_service)):
    """Удалить задачу."""
    try:
        service.delete_task(task_id)
    except TaskNotFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Задача не найдена")
    
