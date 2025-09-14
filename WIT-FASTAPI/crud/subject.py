from sqlmodel import select
from models.classes import *
from database import get_session

def addSubject(name):
    with get_session() as session:
        obj = Subject(name=name)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getSubject(id):
    with get_session() as session:
        obj = session.exec(select(Subject).where(Subject.id == id)).one_or_none()
        print(obj)

def getAllSubjects():
    with get_session() as session:
        obj = session.exec(select(Subject)).all()
        print(obj)

def updateSubject(id, updates: dict):
    with get_session() as session:
        obj = session.exec(select(Subject).where(Subject.id == id)).one_or_none()
        if not obj:
            print("subject not found to update..")
            return
        for key, value in updates.items():
            setattr(obj, key, value)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def deleteSubject(id):
    with get_session() as session:
        obj = session.exec(select(Subject).where(Subject.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f"{obj} : deleted subject.")
        else:
            print("Subject not found to delete")
