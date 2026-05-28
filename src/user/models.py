from sqlalchemy import Column,Integer,String
from src.utils.db import Base

class UserModel(Base):
    __tablename__ = 'user_tabel'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    username = Column(String, nullable=False, unique=True, index=True)
    hash_password = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)

class MembershipModel(Base):
    
    __tablename__ = 'pro_user_tabel'
    
    pro_id = Column(Integer, primary_key=True) 
