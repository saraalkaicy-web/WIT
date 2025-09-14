from models.classes import *
from database import get_session
from sqlmodel import select
import json

def getStudentWithClass(id):
    with get_session() as session:
        obj = session.exec(select(Student, Classroom).join(Classroom, Student.class_id == Classroom.id).where(Student.id == id)).first()
        if obj:
            student, classroom = obj
            data = { **student.model_dump(exclude={"class_id"}), "classroom": classroom.model_dump() }
            print(json.dumps(data, indent=4))
        else:
            print("student not found")

def getTeacherWithSubject(id):
    with get_session() as session:
        obj = session.exec(select(Teacher, Subject).join(Subject, Teacher.subject_id == Subject.id).where(Teacher.id == id)).first()
        if obj:
            teacher, subject = obj
            data = { **teacher.model_dump(exclude={"subject_id"}), "subject": subject.model_dump() }
            print(json.dumps(data, indent=4))
        else:
            print("teacher not found")

def getGradesWithStudents(id):
    with get_session() as session:
        obj = session.exec(select(Grade, Student).join(Student, Grade.student_id == Student.id).where(Grade.id == id)).first()
        if obj:
            grade, student = obj
            data = { **grade.model_dump(exclude={"student_id"}), "student": student.model_dump() }
            print(json.dumps(data, indent=4))
        else:
            print("grade not found")

def getGradeWithSubject(id):
    with get_session() as session:
        obj = session.exec(select(Grade, Subject).join(Subject, Grade.subject_id == Subject.id).where(Grade.id == id)).first()
        if obj:
            grade, subject = obj
            data = { **grade.model_dump(exclude={"subject_id"}), "subject": subject.model_dump() }
            print(json.dumps(data, indent=4))
        else:
            print("grade not found")

def getClassTeacherWithTeacher(id):
    with get_session() as session:
        obj = session.exec(select(TeacherClass, Teacher).join(Teacher, TeacherClass.teacher_id == Teacher.id).where(Teacher.id == id)).all()
        if obj:
            _, teacher = obj[0]
            classes = [tc.model_dump(exclude={"teacher_id"}) for tc, _ in obj]
            data = { **teacher.model_dump(), "classes": classes }
            print(json.dumps(data, indent=4))
        else:
            print("teacher not found or not assigned to any classes")

def getStudentFullReport(id):
    with get_session() as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        if not obj:
            print("student not found")
            return
        class_ = session.exec(select(Classroom).where(Classroom.id == obj.class_id)).one_or_none()
        grades = session.exec(select(Grade, Subject).join(Subject, Grade.subject_id == Subject.id).where(Grade.student_id == id)).all()
        grade_list = [{ **g.model_dump(exclude={"student_id"}), "subject": s.model_dump()} for g, s in grades]
        data = {
            **obj.model_dump(exclude={"class_id"}),
            "classroom": class_.model_dump() if class_ else None,
            "grades": grade_list
        }
        print(json.dumps(data, indent=4))
