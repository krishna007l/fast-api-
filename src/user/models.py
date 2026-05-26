from sqlalchemy import Column,Integer,String
from src.utils.db import Base

class UserModel(Base):
    __tablename__ = 'user_tabel'
    
    id =Column(Integer,primary_key = True)
    name = Column(String)
    username = Column(String,nullable = False)
    hash_password = Column(String,nullable = False)
    email = Column(String)

class MembershipModel(Base):
    
    __tablename__ = 'pro_user_tabel'
    
    pro_id =Column(Integer,primary_key = True)