from sqlmodel import create_engine, SQLModel, Session
from models import *

engine = create_engine('sqlite:///database.db')

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    return Session(engine)
