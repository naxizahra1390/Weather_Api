from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, declarative_base


Base = declarative_base()

SQLALCHEMY_DATABASE_URL = "sqlite:///./store.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL,
                       connect_args={"check_same_thread":False})#only for sqlite3

SessionLocal = sessionmaker(bind=engine,autoflush=False,autocommit=False)

def get_db():
    db:Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()