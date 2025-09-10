from db import ma
from models import Student, Application

class StudentSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Student
        include_fk = True
        load_instance = True

class ApplicationSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Application
        include_fk = True
        load_instance = True

student_schema = StudentSchema()
students_schema = StudentSchema(many=True)
application_schema = ApplicationSchema()
applications_schema = ApplicationSchema(many=True)
