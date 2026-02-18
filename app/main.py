from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.tasks import router as tasks_router
from app.db.session import create_db_and_tables

app = FastAPI(title="Backend Automation API")


@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()


app.include_router(health_router)
app.include_router(tasks_router)
