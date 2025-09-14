from sqlmodel import select
from models.classes import *
from database import get_session

def addClass(name):
    with get_session() as session:
        obj = Classroom(name=name)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getClass(id):
    with get_session() as session:
        obj = session.exec(select(Classroom).where(Classroom.id == id)).one_or_none()
        print(obj)

def getAllClasses():
    with get_session() as session:
        obj = session.exec(select(Classroom)).all()
        print(obj)

def updateClass(id, updates: dict):
    with get_session() as session:
        obj = session.exec(select(Classroom).where(Classroom.id == id)).one_or_none()
        if not obj:
            print("class not found to update..")
            return
        for key, value in updates.items():
            setattr(obj, key, value)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def deleteClass(id):
    with get_session() as session:
        obj = session.exec(select(Classroom).where(Classroom.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f"{obj} : class deleted.")
        else:
            print("class not found to delete")
