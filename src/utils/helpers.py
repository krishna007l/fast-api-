from sqlalchemy.orm import Session
from src.user.models import UserModel,MembershipModel
from fastapi import HTTPException,Request,Depends
import jwt
from src.utils.settings import settings
from jwt.exceptions import InvalidTokenError
from src.utils.db import get_db 


def is_authenticated_username(request:Request ,db: Session = Depends(get_db)):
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
    
def Master_token(request:Request ,db: Session = Depends(get_db)):
    
    try:
        token = request.headers.get("Authorization")
        
        if not token:
            raise HTTPException(401,detail = "you are token")
        token = token.split(" ")[-1]
        
        data = jwt.decode(token,settings.MEMBERSHIP_KEY,algorithms=[settings.ALGORITHM])
        
        user_id = data.get("_id")
        
        is_user = db.query(MembershipModel).filter(MembershipModel.pro_id == user_id).first()
        
        if not is_user:
            raise HTTPException(401,detail = "you are user")
         
        return is_user
    
    except InvalidTokenError:
        
        raise HTTPException(401,detail = "you are exit")
