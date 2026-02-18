from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.tasks import TaskCreate, TaskRead
from app.services.tasks_service import create_task, list_tasks

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task_endpoint(payload: TaskCreate, db: Session = Depends(get_db)) -> TaskRead:
    return create_task(db=db, payload=payload) # type: ignore


@router.get("", response_model=list[TaskRead])
def list_tasks_endpoint(db: Session = Depends(get_db)) -> list[TaskRead]:
    return list_tasks(db=db) # type: ignore
