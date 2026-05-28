from src.user.dtos import UserSchema ,LoginSchema,MembershipSchema
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.user.models import UserModel,MembershipModel
from src.utils import db 
from fastapi import HTTPException,Request
from pwdlib import PasswordHash
import jwt
from src.utils.settings import settings
from datetime import datetime,timedelta,timezone
from jwt.exceptions import InvalidTokenError
password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def register(body:UserSchema,db:Session):
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    
    if is_user:
        raise HTTPException(400,detail = "Username already exist..")
    
    is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
    
    if is_user:
        raise HTTPException(400,detail = "email address already exist..")
    
    hash_password = get_password_hash(body.password)
    
    
    new_user = UserModel(
        name = body.name,
        username = body.username,
        hash_password = hash_password,
        email = body.email
        )
    
    db.add(new_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(400,detail = "username or email already exist")
    db.refresh(new_user)
    
    return{"status":"register done"} 

def login_user(body: LoginSchema,db: Session ):
    
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    
    if not is_user:
        raise HTTPException(401,detail = "you enter wrong username")
    
    if not verify_password(body.password,is_user.hash_password):
        raise HTTPException(401,detail = "you enter wrong username")
    
    exp_time = datetime.now(timezone.utc) + timedelta(minutes=settings.EXP_TIME)
    
    token = jwt.encode({"_id":is_user.id,"exp":exp_time},settings.SECRET_KEY,settings.ALGORITHM)
    
    return {"token": token}

def membership_ragister(db: Session,is_user:UserModel):
    
    if not is_user:
        raise HTTPException(400,detail = "you are not valid for membership")
        
    membership = db.query(MembershipModel).filter(MembershipModel.pro_id == is_user.id).first()

    if membership:
        return{"status":"you already have plan access"}

    new_user = MembershipModel(
        pro_id = is_user.id
        )
    
    db.add(new_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return{"status":"you already have plan access"}
    db.refresh(new_user)
    
    return{"status":"register done"} 
        
        
def cancel_membership(db: Session,is_user:UserModel):
    
    if not is_user:
        raise HTTPException(400,detail = "you are not valid for membership")
    
    membership = db.query(MembershipModel).filter(MembershipModel.pro_id == is_user.id).first()

    if not membership:
        return{"status":"membership already inactive"}

    db.delete(membership)
    db.commit()

    return{"status":"membership cancelled","pro_id":is_user.id}

def membership_valid(body: MembershipSchema,db: Session,):
    
    is_user = db.query(MembershipModel).filter(MembershipModel.pro_id == body.pro_id ).first()
    
    if not is_user:
        raise HTTPException(401,detail = "you enter wrong username")
        
    exp_time = datetime.now(timezone.utc) + timedelta(minutes=settings.MEMBERSHIP_EXP_TIME)
    pro_token = jwt.encode({"_id":is_user.pro_id,"exp":exp_time},settings.MEMBERSHIP_KEY,settings.ALGORITHM)
    
    return {"token": pro_token}

def Master_token(request:Request ,db: Session):
    
    try:
        token = request.headers.get("Authorization")
        
        if not token:
            raise HTTPException(401,detail = "you are unauthorise")
        token = token.split(" ")[-1]
        
        data = jwt.decode(token,settings.MEMBERSHIP_KEY,algorithms=[settings.ALGORITHM])
        
        user_id = data.get("_id")
        
        is_user = db.query(MembershipModel).filter(MembershipModel.pro_id == user_id).first()
        
        if not is_user:
            raise HTTPException(401,detail = "you are unauthorise")
         
        return is_user
    except InvalidTokenError:
        raise HTTPException(401,detail = "you are unauthorise")

def is_authenticated(request:Request ,db: Session):
    try:
        token = request.headers.get("Authorization")
        
        if not token:
            raise HTTPException(401,detail = "you are unauthorise")
        token = token.split(" ")[-1]
        
        data = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        
        user_id = data.get("_id")
        
        is_user = db.query(UserModel).filter(UserModel.id == user_id).first()
        
        if not is_user:
            raise HTTPException(401,detail = "you are unauthorise")
         
        return is_user
    except InvalidTokenError:
        raise HTTPException(401,detail = "you are unauthorise")
