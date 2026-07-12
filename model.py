from database import Base
from sqlalchemy import Column, String, Integer

class Teams(Base):
    __tablename__ = 'team'
    id =            Column(Integer,primary_key= True, index= True)
    country_name =  Column(String(100), nullable= False)
    coach_name =    Column(String(100), nullable= False)
    group_name =    Column(String(100), nullable= False)
    