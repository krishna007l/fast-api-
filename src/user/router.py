from fastapi import APIRouter, Depends,Request
from sqlalchemy.orm import Session
from src.user.dtos import UserSchema,LoginSchema,MembershipSchema
from src.user.models import UserModel
from src.utils.db import get_db 
from src.user import controller 
from src.utils.helpers import is_authenticated_username

user_router = APIRouter(prefix = "/user")
@user_router.post("/register",tags=["user"])
def user_register(body:UserSchema,db: Session = Depends(get_db)):
    return controller.register(body,db) 

@user_router.post("/login",tags=["user"])
def loin(body:LoginSchema,db: Session = Depends(get_db)):
    return controller.login_user(body,db)

@user_router.get("/is_auth",tags=["user"])
def is_auth(request:Request,db: Session = Depends(get_db)):
    return controller.is_authenticated(request,db)

@user_router.post("/membership",tags=["practice"])
def membershipragister(db: Session = Depends(get_db),is_user: UserModel = Depends(is_authenticated_username)):
    return controller.membership_ragister(db,is_user)

@user_router.delete("/membership",tags=["practice"])
def cancel_membership(db: Session = Depends(get_db),is_user: UserModel = Depends(is_authenticated_username)):
    return controller.cancel_membership(db,is_user)

@user_router.post("/login_membership",tags=["practice"])
def verifymembership(body:MembershipSchema,db: Session = Depends(get_db)):
    return controller.membership_valid(body,db)

@user_router.get("/verify",tags=["practice"])
def is_auth(request:Request,db: Session = Depends(get_db)):
    return controller.Master_token(request,db)
 
