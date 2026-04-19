from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

# echo=True позволит видеть SQL-запросы в консоли (Bonus)
engine = create_engine('sqlite:///platform.db', echo=True)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)