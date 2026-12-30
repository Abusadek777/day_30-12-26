from schema import StudentCreate, StudentResponse, StudentUpdate
from model.student_model import Student
from repository.repository import StudentRepository


class StudentService:
    def __init__(self):
        self.studentRepository = StudentRepository()

    def save_student(self,student_payload: StudentCreate):
        model = Student(**student_payload.model_dump())
        db_response = self.studentRepository.add_student(model)
        return StudentResponse.model_validate(db_response)

    def get_all_students(self):
        student_list = self.studentRepository.get_all_students()
        response_list = []
        for student in student_list:
            response_list.append(StudentResponse.model_validate(student))
        return response_list
    def delete_student(self,student_id: int):
        return self.studentRepository.delete_student(student_id)
    def delete_all_students(self):
        return self.studentRepository.delete_all_students()

    def update_student(self, roll: str, student_payload: StudentUpdate):
        payload =  student_payload.model_dump(exclude_unset= True, exclude_none= True)
        db_object = self.studentRepository.update_student(roll, payload)
        if not db_object:
            return "Student not found"
        return StudentResponse.model_validate(db_object)




