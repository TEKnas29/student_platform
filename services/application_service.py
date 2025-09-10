from services.base_service import BaseService
from models import Application, Student
from db import db
from constants import STATUS_WEIGHT
from utils import parse_intake_to_date
from datetime import date

class ApplicationService(BaseService):
    model = Application

    def create(self, obj):
        try:
            db.session.add(obj)
            db.session.commit()
            self._recalc_student_highest(obj.student_id)
            return obj
        except Exception:
            db.session.rollback()
            raise ValueError("Something went wrong")

    def update(self, id, data):
        obj = super().update(id, data)
        self._recalc_student_highest(obj.student_id)
        return obj

    def delete(self, id):
        obj = self.get(id)
        sid = obj.student_id
        db.session.delete(obj)
        db.session.commit()
        self._recalc_student_highest(sid)
        return obj

    def _recalc_student_highest(self, student_id):
        student = Student.query.get(student_id)
        if not student:
            return
        apps = Application.query.filter_by(student_id=student_id).all()
        if not apps:
            student.highest_status = None
            student.highest_intake = None
            db.session.commit()
            return

        max_weight = max(STATUS_WEIGHT.get(a.status, 0) for a in apps)
        top_apps = [a for a in apps if STATUS_WEIGHT.get(a.status, 0) == max_weight]

        def intake_date(a):
            return parse_intake_to_date(a.intake) or date.max

        chosen = sorted(top_apps, key=lambda a: intake_date(a))[0]
        student.highest_status = chosen.status
        student.highest_intake = chosen.intake
        db.session.commit()
