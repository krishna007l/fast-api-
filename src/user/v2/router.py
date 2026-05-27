from fastapi import APIRouter, Depends,Request
from sqlalchemy.orm import Session
from src.user.dtos import UserSchema,UserResponseSchema,LoginSchema
from src.utils.db import get_db 
from src.user import controller 

user_router = APIRouter(prefix = "/user")

@user_router.post("/register")
def user_register(body:UserSchema,db: Session = Depends(get_db)):
    return controller.register(body,db) 

@user_router.post("/login")
def loin(body:LoginSchema,db: Session = Depends(get_db)):
    return controller.login_user(body,db)

@user_router.get("/is_auth")
def is_auth(request:Request,db: Session = Depends(get_db)):
    return controller.is_authenticated(request,db)
     