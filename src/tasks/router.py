from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.tasks import controller
from src.tasks.dtos import TaskResponseSchema, TaskSchema
from src.user.models import MembershipModel, UserModel
from src.utils.db import get_db
from src.utils.helpers import Master_token, is_authenticated_username

task_routes = APIRouter(prefix="/tasks")

@task_routes.get("/globel")
def globel_task(db: Session = Depends(get_db),is_user : MembershipModel = Depends(Master_token)):
    return controller.globel_task(db,is_user)

@task_routes.post("/create", response_model=TaskResponseSchema)
def create_task(
    body: TaskSchema,
    db: Session = Depends(get_db),
    is_user: UserModel = Depends(is_authenticated_username)
):
    return controller.create_task(body, db, is_user)

@task_routes.get("/all_task",response_model=List[TaskResponseSchema])
def get_task(db: Session = Depends(get_db),is_user: UserModel = Depends(is_authenticated_username)):
    return controller.get_task(db, is_user)

@task_routes.get("/one_task")
def get_null_task(db: Session = Depends(get_db),):
    return controller.get_one_task(db)

@task_routes.get("/one_task/{task}")
def get_one_task(task: str,db: Session = Depends(get_db),is_user: UserModel = Depends(is_authenticated_username)):
    return controller.get_one_task(db, task)

@task_routes.put("/update_task/{task_id}", response_model=TaskResponseSchema)
def update_task(task_id: int,body: TaskSchema,db: Session = Depends(get_db),is_user: UserModel = Depends(is_authenticated_username)):
    return controller.update_task(body, task_id, db, is_user)

@task_routes.delete("/delete_task/{id_del}")
def delete_task(id_del: int,db: Session = Depends(get_db),is_user: UserModel = Depends(is_authenticated_username)):
    return controller.delete_task(db, id_del, is_user)
    
@task_routes.get("/tasks/page/{action}")
def task_table_pagination(action: str,db: Session = Depends(get_db)):
    return controller.task_table_pagination(db, action)
