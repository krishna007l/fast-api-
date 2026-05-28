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

def get_one_task(db: Session, is_user: UserModel, task: str | None = None):
    
    if not task:
        onetask = db.query(TaskModel).filter(TaskModel.user_id == is_user.id).all()
        return onetask
        
    if task.isdigit():
        onetask = db.query(TaskModel).filter(
            TaskModel.id == int(task),
            TaskModel.user_id == is_user.id
        ).all()
    else:
        onetask = db.query(TaskModel).filter(
            TaskModel.title == task,
            TaskModel.user_id == is_user.id
        ).all()

    if not onetask:
        raise HTTPException(404,detail = "task not found")
     
    return{"status":"task fatched done","data":onetask}

def update_task(body:TaskSchema,task_id:int,db: Session,is_user: UserModel):
    
    onetask: TaskModel | None = db.get(TaskModel, task_id)
    
    if not onetask:
        raise HTTPException(404,detail = "task not found")
    
    if onetask.user_id != is_user.id:
        raise HTTPException(403,detail = "you are not allowed to update task")
    onetask.title = body.title
    onetask.description = body.description
    onetask.is_completed = body.is_completed 
    
    db.add(onetask)
    db.commit()
    db.refresh(onetask)
    
    
    return onetask

def delete_task(db: Session,id_del: int,is_user:UserModel):
    task = db.get(TaskModel, id_del)
    if not task:
        raise HTTPException(404,detail = "task not found")
    
    if task.user_id != is_user.id:
        raise HTTPException(403,detail = "you are not allowed to delete task")

    if not has_membership(db,is_user):
        raise HTTPException(403,detail = "Free users cannot delete tasks. Upgrade membership to delete tasks.")
    
    db.delete(task)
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

def task_table_pagination(db: Session, is_user: UserModel, action: str, page: int = 1, limit: int = 15):
    if limit < 1 or limit > 100:
        raise HTTPException(400, detail="limit must be between 1 and 100")

    if page < 1:
        raise HTTPException(400, detail="page must be greater than 0")

    if action == "next":
        page += 1
    elif action in ("back", "previous"):
        page = max(1, page - 1)
    elif action not in ("current", "page"):
        raise HTTPException(400, detail="Invalid action use next, back, previous, current, or page")

    offset = (page - 1) * limit
    query = db.query(TaskModel).filter(TaskModel.user_id == is_user.id).order_by(TaskModel.id)
    task_data = query.offset(offset).limit(limit).all()

    return {
        "data": task_data,
        "page": page,
        "limit": limit,
        "has_more": query.offset(offset + limit).limit(1).first() is not None
    }
