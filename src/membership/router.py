from fastapi import APIRouter, Depends
from src.tasks.dtos import TaskSchema,TaskResponseSchema
from src.tasks.models import TaskModel
from sqlalchemy.orm import Session
from src.utils.db import get_db 
from typing import List
from src.user.models import UserModel,MembershipModel
from src.utils.helpers import is_authenticated_username,Master_token
from src.membership import controller

member = APIRouter(prefix ="/pro")

@member.get("/all_task", response_model=List[TaskResponseSchema])
def get_task(
    db: Session = Depends(get_db),
    is_user: UserModel = Depends(is_authenticated_username),
): 
    return controller.get_task(db, is_user)

@member.get("/one_task/{task}")
def get_one_task(
    task: str,
    db: Session = Depends(get_db),
    is_user: UserModel = Depends(is_authenticated_username),
):
    return controller.get_one_task(db, task)