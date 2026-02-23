from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):

    __tablename__="users"

    id=Column(Integer,primary_key=True)
    username=Column(String)
    password=Column(String)
    email=Column(String)
    phone=Column(String)
    balance=Column(Integer,default=100000)