from sqlmodel import select
from models.classes import *
from database import get_session

def addClassTeacher(teacher_id, class_id):
    with get_session() as session:
        obj = TeacherClass(teacher_id=teacher_id, class_id=class_id)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getTeacherClass(id):
    with get_session() as session:
        obj = session.exec(select(TeacherClass).where(TeacherClass.id == id)).one_or_none()
        print(obj)

def updateTeacherClass(id, updates: dict):
    with get_session() as session:
        obj = session.exec(select(TeacherClass).where(TeacherClass.id == id)).one_or_none()
        if not obj:
            print("teacher class not found to update..")
            return
        for key, value in updates.items():
            setattr(obj, key, value)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def deleteClassTeacher(id):
    with get_session() as session:
        obj = session.exec(select(TeacherClass).where(TeacherClass.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f"{obj} : Teacher class deleted")
        else:
            print("teacher class not found to delete")
