from controllers.base_controller import BaseController
from services.student_service import StudentService
from schemas import student_schema, students_schema
from flask import jsonify

class StudentController(BaseController):
    def __init__(self, app):
        super().__init__(app, StudentService(), student_schema, students_schema, "/students")

        # Extra route for highest
        app.add_url_rule("/students/<int:id>/highest", "highest_student", self.get_highest, methods=["GET"])

    def get_highest(self, id):
        st = self.service.get(id)
        return jsonify({"highest_status": st.highest_status, "highest_intake": st.highest_intake})
