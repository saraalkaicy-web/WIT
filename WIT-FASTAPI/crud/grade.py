from sqlmodel import select
from models.classes import *
from database import get_session

def addGrade(student_id, subject_id, grade):
    with get_session() as session:
        obj = Grade(student_id=student_id, subject_id=subject_id, grade=grade)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getGrade(id):
    with get_session() as session:
        obj = session.exec(select(Grade).where(Grade.id == id)).one_or_none()
        print(obj)

def getAllGrades():
    with get_session() as session:
        obj = session.exec(select(Grade)).all()
        print(obj)

def updateGrade(id, updates: dict):
    with get_session() as session:
        obj = session.exec(select(Grade).where(Grade.id == id)).one_or_none()
        if not obj:
            print("Grade not found to update..")
            return
        for key, value in updates.items():
            setattr(obj, key, value)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def deleteGrade(id):
    with get_session() as session:
        obj = session.exec(select(Grade).where(Grade.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f"{obj} : Grade deleted")
        else:
            print("Grade not found to delete.")
