from src.tasks.dtos import TaskSchema   
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException
from src.user.models import UserModel ,MembershipModel

FREE_TASK_LIMIT = 10

def has_membership(db: Session,is_user: UserModel):
    return db.query(MembershipModel).filter(MembershipModel.pro_id == is_user.id).first() is not None

def create_task(body:TaskSchema,db:Session,is_user:UserModel):
    
    data = body.model_dump()
    if not has_membership(db,is_user):
        task_count = db.query(TaskModel).filter(TaskModel.user_id == is_user.id).count()
        if task_count >= FREE_TASK_LIMIT:
            raise HTTPException(403,detail = "Free users can create up to 10 tasks. Upgrade membership to create more.")
    
    new_task = TaskModel(
        title = data["title"],
        description =data["description"],
        is_completed = data["is_completed"],
        user_id = is_user.id
        )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return new_task

def get_one_task(db: Session,task: str):
    
    if task.isdigit():
        onetask = db.query(TaskModel).filter(TaskModel.id == int(task) ).all()
    else:
        onetask = db.query(TaskModel).filter(TaskModel.title == task ).all()

    if not onetask:
        raise HTTPException(404,detail = "task id incorrect")
    
    
    return{"status":"task fatched done","data":onetask}

def update_task(body:TaskSchema,task_id:int,db: Session,is_user: UserModel):
    
    onetask:TaskModel = db.query(TaskModel).get(task_id)
    
    if not onetask:
        raise HTTPException(404,detail = "task id not incorrect")
    
    if onetask.user_id != is_user.id:
        raise HTTPException(401,detail = "you are not allowed to update task")
    onetask.title = body.title
    onetask.description = body.description
    onetask.is_completed = body.is_completed 
    
    db.add(onetask)
    db.commit()
    db.refresh(onetask)
    
    
    return onetask

def delete_task(db: Session,id_del: int,is_user:UserModel):
    id = db.query(TaskModel).get(id_del)
    if not id:
        raise HTTPException(404,detail = "task id not incorrect")
    
    if id.user_id != is_user.id:
        raise HTTPException(401,detail = "you are not allowed to deleted task")

    if not has_membership(db,is_user):
        raise HTTPException(403,detail = "Free users cannot delete tasks. Upgrade membership to delete tasks.")
    
    db.delete(id)
    db.commit()
    
    return{"status":"data clear..."}

def globel_task(db:Session,pro_user : MembershipModel):
    
    if not pro_user:
        raise HTTPException(407,detail = "buy membership")
    
    tasks_data : TaskModel = db.query(TaskModel).all()

    return tasks_data
     
def get_task(db: Session,is_user: UserModel):
    
    onetask = db.query(TaskModel).filter(TaskModel.user_id == is_user.id ).all()
    
    return onetask
