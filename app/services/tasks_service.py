from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Task
from app.schemas.tasks import TaskCreate


def create_task(db: Session, payload: TaskCreate) -> Task:
    task = Task(title=payload.title, description=payload.description)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def list_tasks(db: Session) -> list[Task]:
    stmt = select(Task).order_by(Task.id.desc())
    return list(db.scalars(stmt))
