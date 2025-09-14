from sqlmodel import select
from models.classes import *
from database import get_session

def addStudent(name, age, phone_number, class_id):
    with get_session() as session:
        obj = Student(name=name, age=age, phone_number=phone_number, class_id=class_id)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getStudent(id):
    with get_session() as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        print(obj)

def getAllStudents():
    with get_session() as session:
        obj = session.exec(select(Student)).all()
        print(obj)

def updateStudent(id, updates: dict):
    with get_session() as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        if not obj:
            print("student not found to update..")
            return
        for key, value in updates.items():
            setattr(obj, key, value)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def deleteStudent(id):
    with get_session() as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f"{obj} : student deleted.")
        else:
            print("Student not found to delete")
