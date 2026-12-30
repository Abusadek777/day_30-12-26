
from database import SessionLocal
from model.student_model import Student


class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()


    def add_student(self,student:Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.commit()
        self.connection. refresh(student)
        return student

    def get_all_students(self):
        return self.connection.query(Student).all()

    def delete_student(self,student_id):
        student = self.connection.query(Student).filter(Student.id == student_id).first()
        if student:
            self.connection.delete(student)
            self.connection.commit()
            return "Deleted Successfully"
        return "Student not found"

    def delete_all_students(self):
        deleted_count = self.connection.query(Student).delete()
        self.connection.commit()
        return {"message":"All Students Deleted Successfully", "deleted_count":deleted_count}

    def update_student(self,roll: str, student_payload:dict):
        student = self.connection.query(Student).filter(Student.roll_number == roll).first()
        if not student:
            return None
        for key, value in student_payload.items():
            setattr(student, key, value)
        self.connection.commit()
        self.connection.refresh(student)
        return student
