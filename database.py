from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://root:Cuong2007@@localhost:3306/learning_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker (
    bind= False,
    autoflush= False,
    autocommit = False,
    expire_on_commit= False
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()